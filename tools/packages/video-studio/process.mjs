import { spawn } from 'node:child_process';
import path from 'node:path';
import { homedir } from 'node:os';

export const ffmpeg = path.join(homedir(), '.local/bin/ffmpeg'),
  ffprobe = path.join(homedir(), '.local/bin/ffprobe');
export function run(binary, args, { stdin = 'ignore', maxBytes = 16 * 1024 * 1024 } = {}) {
  const proc = spawn(binary, args, { stdio: [stdin, 'pipe', 'pipe'] });
  const result = new Promise((resolve, reject) => {
    let out = '',
      err = '';
    proc.stdout.on('data', (b) => {
      out += b.toString();
      if (out.length > maxBytes) proc.kill();
    });
    proc.stderr.on('data', (b) => {
      err = (err + b.toString()).slice(-maxBytes);
    });
    proc.once('error', reject);
    proc.once('close', (code) => {
      if (code === 0) resolve({ out, err });
      else reject(new Error(path.basename(binary) + ' exited ' + code + ': ' + err.slice(-2000)));
    });
  });
  // The caller may still be feeding frames when the encoder fails.
  result.catch(() => {});
  return { proc, result };
}
