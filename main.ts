// makefun-news-image-20261204 — entry program (Node 22, standard library only).
//
// The image was drawn at build time by draw_entry.py (PIL, from the verified
// headlines in that script) and is shipped in this repo as entry.png.
// At run time this program does no network and no drawing: it copies those
// exact bytes to /output/entry.png, so two runs are byte-identical.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

// Gate limits for a news-image entry: PNG or JPEG, <= 1 MiB, <= 1024x1024.
const buf = readFileSync(dst);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(pngMagic)) {
  throw new Error("entry.png is not a PNG");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
const bytes = statSync(dst).size;
if (bytes > 1048576) throw new Error(`entry.png is ${bytes} bytes (max 1048576)`);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height} (max 1024x1024)`);
}
console.log(`wrote ${dst} (${bytes} bytes, ${width}x${height})`);
