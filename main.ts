// Friday 27 November 2026 — world-news broadsheet entry for make.fun's
// news-image daily contest. The 1024x1024 PNG is rendered ahead of time and
// shipped in the repository; this program checks it against the gate's caps
// and places it where the grader reads.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { closeSync, copyFileSync, fstatSync, mkdirSync, openSync, readSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1_048_576; // the gate's 1 MiB picture cap
const MAX_EDGE = 1024;       // the gate's pixel cap per side

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });

const here = new URL("./entry.png", import.meta.url);
const dest = join(outDir, "entry.png");

const fail = (reason: string): never => {
  console.error(`entry.png refused: ${reason}`);
  process.exit(1);
};

// Read the file head and check the gate's caps before copying anything.
const fd = openSync(here, "r");
let bytes: number;
let head: Buffer;
try {
  bytes = fstatSync(fd).size;
  head = Buffer.alloc(Math.min(bytes, 64));
  head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
} finally {
  closeSync(fd);
}

if (bytes > MAX_BYTES) fail(`${bytes} bytes, past the ${MAX_BYTES}-byte cap`);
if (head.length < 24) fail("file too short to hold a PNG header");

const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!head.subarray(0, 8).equals(PNG_SIGNATURE)) fail("first bytes are not a PNG signature");

const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
if (width < 1 || height < 1) fail(`${width}x${height} pixels is not a real picture`);
if (width > MAX_EDGE || height > MAX_EDGE) fail(`${width}x${height} pixels, past the ${MAX_EDGE}px cap`);

copyFileSync(here, dest);
console.log(`entry.png (${bytes} bytes, ${width}x${height}) -> ${dest}`);
