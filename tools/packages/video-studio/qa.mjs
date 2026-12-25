import { createHash } from 'node:crypto';
import { ffmpeg, ffprobe, run } from './process.mjs';

export async function inspect(file, { width, height, frames, fps = 60 }) {
  const [meta, scan, md5] = await Promise.all([
    run(ffprobe, ['-v', 'error', '-show_format', '-show_streams', '-of', 'json', file]).result,
    run(ffmpeg, [
      '-nostdin',
      '-hide_banner',
      '-i',
      file,
      '-vf',
      'blackdetect=d=0:pix_th=0.10:pic_th=0.98,freezedetect=n=-60dB:d=0.5',
      '-af',
      'loudnorm=I=-16:print_format=json',
      '-f',
      'null',
      '-',
    ]).result,
    run(ffmpeg, [
      '-nostdin',
      '-v',
      'error',
      '-i',
      file,
      '-map',
      '0:v:0',
      '-pix_fmt',
      'yuv420p',
      '-fps_mode',
      'passthrough',
      '-f',
      'framemd5',
      '-',
    ]).result,
  ]);
  const metaInfo = JSON.parse(meta.out),
    streams = metaInfo.streams;
  const video = streams.find((s) => s.codec_type === 'video'),
    audio = streams.find((s) => s.codec_type === 'audio');
  const rotation =
    video?.side_data_list?.find((s) => s.rotation)?.rotation || Number(video?.tags?.rotate || 0);
  const black = [
    ...scan.err.matchAll(/black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)/g),
  ].map((m) => m.slice(1).map(Number));
  const freezes = [...scan.err.matchAll(/lavfi\.freezedetect\.freeze_(start|end): ([\d.]+)/g)].map((m) => [
    m[1],
    Number(m[2]),
  ]);
  const loudness = Number(JSON.parse(scan.err.match(/\{\s*"input_i"[\s\S]+?\}/)?.[0] || '{}').input_i);
  const lines = md5.out
    .split('\n')
    .filter((s) => s.startsWith('0,'))
    .map((line) => line.split(',').map((x) => x.trim()));
  const cadence = lines.every((l, i) => Number(l[1]) === i && Number(l[2]) === i && Number(l[3]) === 1);
  const hashes = lines.map((l) => l.at(-1));
  const checks = {
    format: {
      pass:
        metaInfo.format.format_name.includes('mp4') &&
        video?.codec_name === 'h264' &&
        video.width === width &&
        video.height === height &&
        video.sample_aspect_ratio === '1:1' &&
        !rotation,
      codec: video?.codec_name,
      width: video?.width,
      height: video?.height,
      sar: video?.sample_aspect_ratio,
      rotation,
    },
    cadence: {
      pass:
        video?.r_frame_rate === `${fps}/1` &&
        video?.avg_frame_rate === `${fps}/1` &&
        Math.abs(Number(video.duration) - frames / fps) < 0.001 &&
        Math.abs(Number(metaInfo.format.duration) - frames / fps) < 0.001 &&
        lines.length === frames &&
        cadence &&
        new RegExp(`^#tb 0: 1/${fps}$`, 'm').test(md5.out),
      rate: video?.avg_frame_rate,
      duration_s: Number(video?.duration),
      decoded: lines.length,
      consecutive_pts: cadence,
    },
    bitrate: { pass: Number(video?.bit_rate) >= 8000000, video_bps: Number(video?.bit_rate) },
    picture: {
      pass: black.length === 0 && freezes.length === 0,
      black_intervals: black,
      freeze_events: freezes,
      black_min_frames: 1,
      freeze_min_s: 0.5,
    },
    audio: {
      pass:
        audio?.codec_name === 'aac' &&
        Number(audio?.sample_rate) === 48000 &&
        audio.channels === 2 &&
        Math.abs(Number(audio.duration) - frames / fps) <= 1 / 48000 &&
        Math.abs(loudness + 16) <= 1,
      codec: audio?.codec_name,
      rate: Number(audio?.sample_rate),
      channels: audio?.channels,
      lufs: loudness,
      duration_s: Number(audio?.duration),
    },
  };
  return {
    checks,
    hashes,
    frames_sha256: createHash('sha256')
      .update(hashes.join('\n') + '\n')
      .digest('hex'),
  };
}
export function compare(a, b) {
  const n = Math.max(a.hashes.length, b.hashes.length);
  let different = 0,
    first = null;
  for (let i = 0; i < n; i++)
    if (a.hashes[i] !== b.hashes[i]) {
      different++;
      first ??= i;
    }
  return {
    pass: n > 0 && different === 0,
    frames: n,
    equal: n - different,
    first_different_frame: first,
    frames_sha256: [a.frames_sha256, b.frames_sha256],
  };
}
