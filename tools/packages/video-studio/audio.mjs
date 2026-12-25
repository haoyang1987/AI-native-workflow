import { writeFile } from 'node:fs/promises';
import { ffmpeg, run } from './process.mjs';

export async function cutAudio(path, raw, segments) {
  const wav = Buffer.from(raw, 'base64');
  const pcmBytes = 4,
    hz = 48000,
    samplesPerTick = hz / 60;
  if (wav.toString('ascii', 0, 4) !== 'RIFF' || wav.toString('ascii', 8, 12) !== 'WAVE')
    throw new Error('Expected PCM WAVE');
  let fmt, data;
  for (let i = 12; i + 8 <= wav.length; ) {
    const size = wav.readUInt32LE(i + 4),
      key = wav.toString('ascii', i, i + 4);
    if (i + 8 + size > wav.length) throw new Error('Truncated WAV');
    if (key === 'fmt ') fmt = wav.subarray(i + 8, i + 8 + size);
    if (key === 'data') data = wav.subarray(i + 8, i + 8 + size);
    i += 8 + size + (size % 2);
  }
  if (
    !fmt ||
    fmt.readUInt16LE(0) !== 1 ||
    fmt.readUInt16LE(2) !== 2 ||
    fmt.readUInt32LE(4) !== hz ||
    fmt.readUInt16LE(14) !== 16 ||
    !data
  )
    throw new Error('Expected 48 kHz 16-bit stereo PCM');
  const parts = segments.map(([a, b]) => {
    const end = b * samplesPerTick * pcmBytes;
    if (end > data.length) throw new Error('Audio ends before last selected tick');
    return data.subarray(a * samplesPerTick * pcmBytes, end);
  });
  // Fade four milliseconds at editorial cuts without adding or shifting samples.
  const ramp = 192;
  for (let i = 1; i < parts.length; i++) {
    const left = parts[i - 1],
      right = parts[i];
    const samples = Math.min(ramp, left.length / 4, right.length / 4);
    for (let k = 0; k < samples; k++) {
      const gain = k / samples;
      for (const channel of [0, 2]) {
        const before = left.length - (k + 1) * 4 + channel,
          after = k * 4 + channel;
        left.writeInt16LE(Math.round(left.readInt16LE(before) * gain), before);
        right.writeInt16LE(Math.round(right.readInt16LE(after) * gain), after);
      }
    }
  }
  const length = parts.reduce((n, p) => n + p.length, 0),
    head = Buffer.alloc(44);
  head.write('RIFF');
  head.writeUInt32LE(length + 36, 4);
  head.write('WAVEfmt ', 8);
  head.writeUInt32LE(16, 16);
  fmt.copy(head, 20, 0, 16);
  head.write('data', 36);
  head.writeUInt32LE(length, 40);
  await writeFile(path, Buffer.concat([head, ...parts]));
}
async function integrated(file) {
  const { err } = await run(ffmpeg, [
    '-nostdin',
    '-hide_banner',
    '-i',
    file,
    '-map',
    '0:a:0',
    '-vn',
    '-af',
    'loudnorm=I=-16:print_format=json',
    '-f',
    'null',
    '-',
  ]).result;
  const stats = JSON.parse(err.match(/\{\s*"input_i"[\s\S]+?\}/)?.[0] || '{}');
  const lufs = Number(stats.input_i);
  if (!Number.isFinite(lufs) || lufs <= -70) throw new Error('Offline audio contains no measurable signal');
  return lufs;
}

export async function encodeAudio(wav, output) {
  const input = await integrated(wav);
  let gain = -16 - input,
    measured;
  // A limiter caps transients while preserving the measured integrated level.
  // Verify the decoded AAC and compensate if limiting or codec delay changes it.
  for (let attempt = 0; attempt < 3; attempt++) {
    const filter = 'volume=' + gain.toFixed(3) + 'dB,alimiter=limit=0.84:level=0:latency=1';
    await run(ffmpeg, [
      '-nostdin',
      '-v',
      'error',
      '-i',
      wav,
      '-map',
      '0:a:0',
      '-af',
      filter,
      '-ar',
      '48000',
      '-ac',
      '2',
      '-c:a',
      'aac_at',
      '-b:a',
      '192k',
      '-movflags',
      '+faststart',
      '-y',
      output,
    ]).result;
    measured = await integrated(output);
    if (Math.abs(measured + 16) <= 0.25) break;
    if (attempt < 2) gain += -16 - measured;
  }
  return { input_i: input, decoded_i: measured, applied_gain_db: gain };
}

export async function mux(video, audio, output) {
  await run(ffmpeg, [
    '-nostdin',
    '-v',
    'error',
    '-i',
    video,
    '-i',
    audio,
    '-map',
    '0:v:0',
    '-map',
    '1:a:0',
    '-c',
    'copy',
    '-movflags',
    '+faststart',
    '-y',
    output,
  ]).result;
}
