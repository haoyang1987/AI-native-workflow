import { open } from 'node:fs/promises';

/** Use an ISO BMFF edit to hide AudioToolbox's final partial AAC packet.
 * The full AAC access units, encoder-delay edit offset, and source samples stay intact.
 */
export async function trimEncoderPadding(file, frames) {
  const fd = await open(file, 'r+');
  try {
    const header = Buffer.alloc(8);
    let pos = 0,
      moov;
    while ((await fd.read(header, 0, 8, pos)).bytesRead === 8) {
      const size = header.readUInt32BE(0);
      if (size < 8) throw new Error('Unexpected MP4 box size');
      if (header.toString('ascii', 4, 8) === 'moov') {
        moov = Buffer.alloc(size);
        if ((await fd.read(moov, 0, size, pos)).bytesRead !== size) throw new Error('Truncated moov');
        break;
      }
      pos += size;
    }
    if (!moov) throw new Error('Missing MP4 metadata');
    function children(start, end, type) {
      const found = [];
      for (let i = start; i < end; ) {
        const size = moov.readUInt32BE(i);
        if (size < 8 || i + size > end) throw new Error('Invalid child box');
        if (moov.toString('ascii', i + 4, i + 8) === type) found.push([i + 8, i + size]);
        i += size;
      }
      return found;
    }
    const one = (box, type) => {
      const matches = children(...box, type);
      if (matches.length !== 1) throw new Error('Expected one ' + type + ' box');
      return matches[0];
    };
    const root = [8, moov.length],
      [mvhd] = one(root, 'mvhd');
    const timescale = moov.readUInt32BE(mvhd + 12),
      target = (timescale * frames) / 60;
    if (moov[mvhd] !== 0 || !Number.isSafeInteger(target)) throw new Error('Unsupported movie timebase');
    const tracks = children(...root, 'trak');
    const getTrack = (type) =>
      tracks.find((t) => {
        const [hdlr] = one(one(t, 'mdia'), 'hdlr');
        return moov.toString('ascii', hdlr + 8, hdlr + 12) === type;
      });
    const audio = getTrack('soun'),
      video = getTrack('vide');
    const [vh] = one(video, 'tkhd'),
      [ah] = one(audio, 'tkhd'),
      [edit] = one(one(audio, 'edts'), 'elst');
    if (
      moov[vh] ||
      moov[ah] ||
      moov[edit] ||
      moov.readUInt32BE(edit + 4) !== 1 ||
      moov.readUInt32BE(vh + 20) !== target
    )
      throw new Error('Unexpected FFmpeg track layout');
    const audioDuration = moov.readUInt32BE(edit + 8);
    if (audioDuration < target || audioDuration - target > Math.ceil((timescale * 1024) / 48000))
      throw new Error('Audio mismatch exceeds one AAC packet');
    const word = Buffer.alloc(4);
    word.writeUInt32BE(target);
    for (const offset of [mvhd + 16, ah + 20, edit + 8]) await fd.write(word, 0, 4, pos + offset);
  } finally {
    await fd.close();
  }
}
