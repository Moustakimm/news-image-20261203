// news-image-20261203 entry (Node 22, standard library only).
// The entry image is entry.png beside this file; this program copies it to
// /output/entry.png, deterministically (a plain file copy, so both runs are
// byte-identical). Outside the grader's container, MAKEFUN_OUTPUT_DIR
// stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));

// Gate limits (reference/gate.json): at most 1 MiB and 1024x1024 pixels.
// The gate refuses a picture past them, not this program, which copies it
// either way; this names on stderr each limit entry.png is past, so a local
// run shows it before you submit.
const bytes = statSync(src).size;
const head = readFileSync(src).subarray(0, 24);
const isPng =
  head.length >= 24 &&
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47 &&
  head[12] === 0x49 && head[13] === 0x48 && head[14] === 0x44 && head[15] === 0x52;
if (!isPng) {
  console.error('main.ts: entry.png is not a PNG (checked its first bytes)');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  const over = [];
  if (bytes > 1048576) over.push(`entry.png is ${bytes.toLocaleString('en-US')} bytes (max 1,048,576)`);
  if (width > 1024 || height > 1024) over.push(`entry.png is ${width}x${height} pixels (max 1024x1024)`);
  for (const line of over) console.error(`picture cap: ${line}`);
  if (over.length === 0) {
    console.error(`main.ts: copied entry.png (${bytes.toLocaleString('en-US')} bytes, ${width}x${height} pixels), within the gate limits`);
  }
}
