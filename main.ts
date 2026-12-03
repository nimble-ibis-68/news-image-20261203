// News-image entry for 3 December 2026 (Node 22, standard library only).
// The program copies the front-page image beside this file to /output/entry.png.
// Run it with: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The copy is byte-identical every run, so the two grader runs agree.

import { copyFileSync, fstatSync, mkdirSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(SRC, join(outDir, 'entry.png'));

// Local gate-limit report: the gate refuses a picture past 1 MiB or 1024x1024,
// so print a warning to stderr here instead of failing silently.
const fd = openSync(SRC, 'r');
try {
  const size = fstatSync(fd).size;
  const head = Buffer.alloc(Math.min(size, 24));
  readSync(fd, head, 0, head.length, 0);
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = pngSig.every((v, i) => head[i] === v);
  const width = isPng ? head.readUInt32BE(16) : 0;
  const height = isPng ? head.readUInt32BE(20) : 0;
  if (!isPng) console.error('entry.png is not a PNG');
  if (size > 1048576) console.error(`entry.png is ${size} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) console.error(`entry.png is ${width}x${height} (max 1024x1024)`);
  if (isPng && size <= 1048576 && width <= 1024 && height <= 1024) {
    console.error(`entry.png OK: ${size} bytes, ${width}x${height}`);
  }
} finally {
  closeSync(fd);
}
