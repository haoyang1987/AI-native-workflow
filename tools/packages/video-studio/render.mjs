import { createHash } from 'node:crypto';
import { inflateRaw } from 'node:zlib';
import { promisify } from 'node:util';
import { trimEncoderPadding } from './edit-duration.mjs';
const inflate = promisify(inflateRaw);
import { readFile, writeFile, mkdtemp, rm, rename } from 'node:fs/promises';
import path from 'node:path';
import { openPage } from './browser.mjs';
import { decodeFrame, installCapture } from './capture.mjs';
import { cutAudio, encodeAudio, mux } from './audio.mjs';
import { run, ffmpeg } from './process.mjs';

function editedEvents(events, segments) {
  const summary = {};
  for (const { tick, kind } of events) {
    const group = (summary[kind] ??= {
      source_count: 0,
      retained_count: 0,
      first_output_frame: null,
      last_output_frame: null,
    });
    group.source_count++;
    let offset = 0;
    for (const [start, end] of segments) {
      if (tick > start && tick <= end) {
        const frame = offset + tick - start - 1;
        group.retained_count++;
        group.first_output_frame ??= frame;
        group.last_output_frame = frame;
        break;
      }
      offset += end - start;
    }
  }
  return summary;
}

function digestEvents(events) {
  return createHash('sha256').update(JSON.stringify(events)).digest('hex');
}
async function audioPass(pagePath, wav, track, segments, seed) {
  const start = performance.now(),
    last = segments.at(-1)[1];
  // A second instance runs the same fixed-step rules. The transport checks
  // both its full event log and final state against the full-resolution pass.
  const page = await openPage(pagePath, { width: 32, height: 48, seed });
  let events, stateSha;
  try {
    for (let i = 0; i < last; i += 360) {
      await page.evaluate(
        `(()=>{for(let j=0;j<${Math.min(360, last - i)};j++)__STUDIO__.stepFixed(1/60)})()`,
      );
    }
    const raw = await page.evaluate('window.__STUDIO_AUDIO__.renderWav(' + last + '/60)');
    events = await page.evaluate('__STUDIO__.exportAudioEvents()');
    stateSha = await page.evaluate('__STUDIO__.getStateSha()');
    await cutAudio(wav, raw, segments);
  } finally {
    await page.close();
  }
  const levels = await encodeAudio(wav, track);
  return { levels, eventsSha: digestEvents(events), stateSha, ms: performance.now() - start };
}
export async function render(htmlBytes, out, { width, height, rig, seed, segments }) {
  const start = performance.now(),
    dir = await mkdtemp(path.join(path.dirname(out), '.studio-'));
  const track = path.join(dir, 'sound.m4a');
  const video = path.join(dir, 'picture.mp4'),
    pcm = path.join(dir, 'mix.wav'),
    result = path.join(dir, 'result.mp4');
  const last = segments.at(-1)[1];
  const profile = {
    gpuReadMs: 0,
    packMs: 0,
    cdpBatchLatencySumMs: 0,
    decodeMs: 0,
    ffmpegPipeMs: 0,
    simMs: 0,
    transportBytes: 0,
  };
  const pixels = Buffer.alloc(width * height * 1.5);
  let audioJob,
    page,
    encoder,
    source = 0,
    count = 0;

  try {
    const localPage = path.join(dir, 'scene.html');
    await writeFile(localPage, htmlBytes);
    audioJob = audioPass(localPage, pcm, track, segments, seed);
    audioJob.catch(() => {});
    page = await openPage(localPage, { width, height, seed });
    await page.evaluate(
      'window.__STUDIO__.setViewport(' + [width, height, JSON.stringify(rig)].join(',') + ')',
    );
    await page.evaluate('(' + installCapture.toString() + ')()');
    const device = await page.evaluate(`(()=>{
      const gl=document.querySelector('canvas').getContext('webgl2');
      const ext=gl.getExtension('WEBGL_debug_renderer_info');
      return {browser:navigator.userAgent,renderer:ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER),
        width:gl.drawingBufferWidth,height:gl.drawingBufferHeight};
    })()`);
    if (device.width !== width || device.height !== height)
      throw new Error('Canvas backing size does not match requested camera rig');
    profile.startupMs = performance.now() - start;
    encoder = run(
      ffmpeg,
      [
        '-nostdin',
        '-v',
        'error',
        '-f',
        'rawvideo',
        '-pixel_format',
        'nv12',
        '-video_size',
        width + 'x' + height,
        '-framerate',
        '60',
        '-i',
        'pipe:0',
        '-an',
        '-vf',
        'setsar=1',
        '-c:v',
        'h264_videotoolbox',
        '-allow_sw',
        '0',
        '-constant_bit_rate',
        '1',
        '-b:v',
        '11M',
        '-profile:v',
        'high',
        '-bf',
        '0',
        '-g',
        '60',
        '-realtime',
        '0',
        '-prio_speed',
        '1',
        '-colorspace',
        'bt709',
        '-color_primaries',
        'bt709',
        '-color_trc',
        'iec61966-2-1',
        '-color_range',
        'tv',
        '-y',
        video,
      ],
      { stdin: 'pipe' },
    );
    encoder.proc.stdin.on('error', () => {});
    const pump = performance.now();
    for (const [a, b] of segments) {
      if (a > source) {
        await page.evaluate(`(()=>{for(let i=0;i<${a - source};i++)__STUDIO__.stepFixed(1/60);})()`);
        source = a;
      }
      function captureBatch(n) {
        const started = performance.now();
        return page.evaluate('__captureBatch(' + n + ')').then((frames) => {
          profile.cdpBatchLatencySumMs += performance.now() - started;
          return frames;
        });
      }
      const pending = [];
      let requested = source;
      function prefetch() {
        // Keep bounded capture batches in flight while workers compress the
        // previous batch. Consume them in tick order despite independent replies.
        while (pending.length < 3 && requested < b) {
          const n = Math.min(4, b - requested),
            job = captureBatch(n);
          job.catch(() => {});
          pending.push(job);
          requested += n;
        }
      }
      prefetch();
      while (pending.length) {
        const batch = await pending.shift();
        prefetch();
        await Promise.all(
          batch.map(async (frame) => {
            const bytes = Buffer.from(frame.bytes, 'base64');
            frame.payload = frame.compressed ? await inflate(bytes) : bytes;
          }),
        );
        for (const frame of batch) {
          profile.gpuReadMs += frame.gpuReadMs;
          profile.packMs += frame.packMs;
          profile.simMs += frame.simMs;
          profile.transportBytes += frame.bytes.length;
          const d = performance.now();
          decodeFrame(frame, pixels);
          profile.decodeMs += performance.now() - d;
          const w = performance.now();
          await new Promise((resolve, reject) =>
            encoder.proc.stdin.write(pixels, (err) => (err ? reject(err) : resolve())),
          );
          profile.ffmpegPipeMs += performance.now() - w;
          source++;
          count++;
        }
      }
    }
    encoder.proc.stdin.end();
    await encoder.result;
    profile.pictureMs = performance.now() - pump;
    const audioT = performance.now();
    const [audioResult, stateSha, events, metrics] = await Promise.all([
      audioJob,
      page.evaluate('__STUDIO__.getStateSha()'),
      page.evaluate('__STUDIO__.exportAudioEvents()'),
      page.evaluate('__STUDIO__.getMetrics()'),
    ]);
    const eventsSha = digestEvents(events);
    if (audioResult.stateSha !== stateSha || audioResult.eventsSha !== eventsSha) {
      throw new Error('Audio replay and picture diverged');
    }
    profile.offlineAudioLaneMs = audioResult.ms;
    await mux(video, track, result);
    await trimEncoderPadding(result, count);
    profile.finalMuxAndJoinMs = performance.now() - audioT;
    await rename(result, out);
    await page.close();
    page = null;
    return {
      seed,
      width,
      height,
      rig,
      frames: count,
      device,
      source_tick: last,
      segments,
      html_sha256: createHash('sha256').update(htmlBytes).digest('hex'),
      state_sha256: stateSha,
      audio_events: events.length,
      event_summary: editedEvents(events, segments),
      pcm_sha256: createHash('sha256')
        .update(await readFile(pcm))
        .digest('hex'),
      metrics,
      input_lufs: audioResult.levels.input_i,
      audio_replay_state_sha256: audioResult.stateSha,
      audio_replay_events_sha256: eventsSha,
      profile: Object.fromEntries(Object.entries(profile).map(([k, v]) => [k, Math.round(v)])),
    };
  } finally {
    if (encoder?.proc.exitCode === null && encoder.proc.signalCode === null) encoder.proc.kill('SIGTERM');
    if (page) await page.close();
    if (audioJob) await audioJob.catch(() => {});
    await rm(dir, { recursive: true, force: true });
  }
}
