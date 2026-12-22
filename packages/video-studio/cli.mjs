#!/usr/bin/env node
import path from 'node:path';
import { createHash } from 'node:crypto';
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { parseArgs } from 'node:util';
import { render } from './render.mjs';
import { inspect, compare } from './qa.mjs';

const shapes = { '4:5': [1080, 1350], '9:16': [1080, 1920], '1:1': [1080, 1080], '16:9': [1920, 1080] };
const usage =
  'video-studio render GAME.html OUTPUT.mp4 --rig 4:5 --seed 7001 [--edl cut.json | --seconds 30] [--repeat]';
async function main() {
  const { values, positionals: args } = parseArgs({
    allowPositionals: true,
    options: {
      rig: { type: 'string', default: '4:5' },
      seed: { type: 'string', default: '1' },
      seconds: { type: 'string', default: '30' },
      edl: { type: 'string' },
      repeat: { type: 'boolean' },
      help: { type: 'boolean' },
    },
  });
  if (values.help) {
    console.log(usage);
    return;
  }
  if (args.length !== 3 || args[0] !== 'render' || !shapes[values.rig]) throw new Error(usage);
  const html = path.resolve(args[1]),
    out = path.resolve(args[2]);
  if (path.extname(out) !== '.mp4' || path.extname(html) !== '.html') throw new Error(usage);
  const htmlBytes = await readFile(html);
  await mkdir(path.dirname(out), { recursive: true });
  const seed = Number(values.seed),
    n = Number(values.seconds) * 60;
  if (!Number.isInteger(seed) || seed < 0 || seed > 4294967295 || !Number.isSafeInteger(n) || n < 1)
    throw new Error('Invalid seed/duration');
  const segments = values.edl ? JSON.parse(await readFile(values.edl, 'utf8')) : [[0, n]];
  let prev = 0;
  if (!Array.isArray(segments) || !segments.length) throw new Error('Empty edit');
  for (const s of segments) {
    if (!Array.isArray(s) || s.length !== 2 || !s.every(Number.isSafeInteger) || s[0] < prev || s[1] <= s[0])
      throw new Error('Invalid edit, expected ascending [start,end) tick intervals');
    prev = s[1];
  }
  const [width, height] = shapes[values.rig],
    frames = segments.reduce((n, [a, b]) => n + b - a, 0);
  const settings = { width, height, frames, rig: values.rig, seed, segments };
  const files = [out];
  if (values.repeat) files.push(out.slice(0, -4) + '.repeat.mp4');
  const runs = [],
    qa = [];
  for (const file of files) {
    const started = performance.now();
    const data = await render(htmlBytes, file, settings);
    const elapsed = (performance.now() - started) / 1000;
    data.render_seconds = +elapsed.toFixed(3);
    data.under_15s = elapsed < 15;
    runs.push({ file: path.basename(file), ...data });
    console.error(
      JSON.stringify({ file: path.basename(file), render_seconds: data.render_seconds, frames: data.frames }),
    );
  }
  const qaStart = performance.now();
  for (const file of files) {
    const result = await inspect(file, settings);
    runs[qa.length].mp4_sha256 = createHash('sha256')
      .update(await readFile(file))
      .digest('hex');
    qa.push(result);
    await writeFile(file + '.framemd5', result.hashes.join('\n') + '\n');
  }
  const replay =
    qa.length === 2 ? compare(...qa) : { pass: null, status: 'requires independent second render' };
  const checks = qa.map((q) => q.checks),
    pass = checks.every((c) => Object.values(c).every((x) => x.pass)) && replay.pass === true;
  const report = {
    av_pass: pass,
    runs,
    checks,
    decoded_replay: replay,
    pcm_replay_equal: runs.length === 2 ? runs[0].pcm_sha256 === runs[1].pcm_sha256 : null,
    qa_seconds: +((performance.now() - qaStart) / 1000).toFixed(3),
    command_seconds: +process.uptime().toFixed(3),
  };
  await writeFile(out + '.qa.json', JSON.stringify(report, null, 2) + '\n');
  console.log(
    JSON.stringify({
      output: out,
      av_pass: pass,
      render_seconds: runs.map((r) => r.render_seconds),
      decoded_replay: replay,
      checks,
    }),
  );
  if ((values.repeat && !pass) || checks.some((c) => Object.values(c).some((v) => !v.pass)))
    process.exitCode = 1;
}
main().catch((e) => {
  console.error(e.stack);
  process.exitCode = 1;
});
