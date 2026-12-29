#!/usr/bin/env node
// @ts-check
// Single-image Contact-Sheet QA & ffprobe A/V verifier for Miya's Exit Interview (inspired by NVlabs/nanolize).
// Captures 6-8 keyframes across a pixelcore chapter or entire film.json into ONE tiled JPEG (tile=4x2, ~1440px)
// so visual QA takes 1 image-view turn instead of 8+ solo frames.
//
// Usage:
//   node tools/check/contact_sheet.mjs videos/<slug> --out /tmp/qa.jpg [--chapter 0] [--frames 8] [--allow-software]
//   node tools/check/contact_sheet.mjs --qa out/<slug>.mp4 --out /tmp/final_qa.jpg

import fs from 'node:fs';
import http from 'node:http';
import os from 'node:os';
import path from 'node:path';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { launch, findChrome } from '../../pixelcore/scripts/harness.mjs';
import { gotoPx } from '../../pixelcore/scripts/lib/px.mjs';
import { ffmpegBin, ffprobeBin } from '../../pixelcore/scripts/lib/ffmpeg.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const MYSTERY_ROOT = path.resolve(HERE, '..', '..');

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js':   'text/javascript; charset=utf-8',
  '.mjs':  'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.css':  'text/css; charset=utf-8',
  '.png':  'image/png',
  '.svg':  'image/svg+xml',
};

function parseArgs(argv) {
  const out = { target: '', out: '', qa: '', chapter: null, frames: 8, allowSoftware: false, gpu: process.platform === 'win32' ? 'd3d11' : 'hardware' };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--out') out.out = argv[++i];
    else if (a === '--qa') out.qa = argv[++i];
    else if (a === '--chapter') out.chapter = Number(argv[++i]);
    else if (a === '--frames') out.frames = Number(argv[++i]);
    else if (a === '--gpu') out.gpu = argv[++i];
    else if (a === '--allow-software') out.allowSoftware = true;
    else if (!a.startsWith('-')) out.target = a;
    else throw new Error(`Unknown flag: ${a}`);
  }
  return out;
}

function startServer(rootDir) {
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => {
      const cleanPath = decodeURIComponent((req.url || '/').split('?')[0]);
      const full = path.resolve(rootDir, cleanPath.replace(/^\/+/, ''));
      if (!full.startsWith(rootDir) || !fs.existsSync(full)) { res.writeHead(404); res.end(); return; }
      const target = fs.statSync(full).isDirectory() ? path.join(full, 'index.html') : full;
      res.writeHead(200, { 'Content-Type': MIME[path.extname(target)] || 'application/octet-stream', 'Cache-Control': 'no-store' });
      fs.createReadStream(target).pipe(res);
    });
    server.on('error', reject);
    server.listen(0, '127.0.0.1', () => {
      const a = server.address();
      resolve({ server, port: typeof a === 'object' && a ? a.port : 0 });
    });
  });
}

function tileImages(tmpDir, count, outJpg) {
  const ff = ffmpegBin();
  if (!ff) throw new Error('ffmpeg not found');
  const cols = count <= 4 ? 2 : count <= 6 ? 3 : 4;
  const rows = Math.ceil(count / cols);
  fs.mkdirSync(path.dirname(path.resolve(outJpg)), { recursive: true });
  execFileSync(ff, [
    '-loglevel', 'error', '-y',
    '-i', path.join(tmpDir, 'f%02d.png'),
    '-vf', `scale=360:202:flags=neighbor,tile=${cols}x${rows}:padding=4:margin=4:color=0x0b0f17`,
    '-frames:v', '1', '-q:v', '2', outJpg,
  ], { stdio: 'inherit' });
}

function qaVideo(mp4Path, outJpg) {
  const ff = ffmpegBin(), fp = ffprobeBin();
  if (!ff || !fp) throw new Error('ffmpeg/ffprobe not found');
  const probe = JSON.parse(execFileSync(fp, [
    '-v', 'error', '-show_format', '-show_streams', '-of', 'json', mp4Path,
  ], { encoding: 'utf8' }));
  const v = probe.streams.find((s) => s.codec_type === 'video');
  const a = probe.streams.find((s) => s.codec_type === 'audio');
  const vd = Number(v?.duration || probe.format?.duration || 0);
  const ad = Number(a?.duration || 0);
  const drift = a ? Math.abs(vd - ad) : 0;

  // Measure audio loudness / non-silence
  let rms = 'n/a', peak = 'n/a';
  if (a) {
    const r = spawnSync(ff, ['-hide_banner', '-i', mp4Path, '-af', 'volumedetect', '-f', 'null', '-'], { encoding: 'utf8' });
    const mMean = r.stderr.match(/mean_volume:\s*(-?[\d.]+)\s*dB/);
    const mMax = r.stderr.match(/max_volume:\s*(-?[\d.]+)\s*dB/);
    if (mMean) rms = `${mMean[1]} dB`;
    if (mMax) peak = `${mMax[1]} dB`;
  }
  console.log(`QA ${mp4Path}:`);
  console.log(`  video:  ${v?.width}x${v?.height} @ ${v?.r_frame_rate} (${v?.codec_name}, ${v?.pix_fmt}, color=${v?.color_space || 'unspecified'}) dur=${vd.toFixed(2)}s`);
  if (a) console.log(`  audio:  ${a.codec_name} ${a.sample_rate}Hz ${a.channels}ch dur=${ad.toFixed(2)}s (A/V drift=${drift.toFixed(3)}s, mean=${rms}, peak=${peak})`);
  if (a && drift > 0.35) throw new Error(`A/V duration mismatch: ${drift.toFixed(3)}s`);

  if (outJpg) {
    fs.mkdirSync(path.dirname(path.resolve(outJpg)), { recursive: true });
    const step = Math.max(0.2, vd / 8);
    execFileSync(ff, [
      '-loglevel', 'error', '-y', '-i', mp4Path,
      '-vf', `fps=1/${step.toFixed(3)},scale=360:202,tile=4x2:padding=4:margin=4:color=0x0b0f17`,
      '-frames:v', '1', '-q:v', '2', outJpg,
    ], { stdio: 'inherit' });
    console.log(`  sheet:  ${outJpg}`);
  }
}

async function main() {
  const opt = parseArgs(process.argv.slice(2));
  if (opt.qa) {
    qaVideo(opt.qa, opt.out);
    return;
  }
  if (!opt.target || !opt.out) {
    console.error('Usage: contact_sheet.mjs videos/<slug> --out /tmp/sheet.jpg [--chapter N] [--frames 8] [--allow-software]');
    process.exit(1);
  }
  const absDir = path.resolve(MYSTERY_ROOT, opt.target);
  const film = JSON.parse(fs.readFileSync(path.join(absDir, 'film.json'), 'utf8'));
  const chapters = opt.chapter !== null ? [film.chapters[opt.chapter]] : film.chapters;
  if (!chapters.length || !chapters[0]) throw new Error('No matching chapter in film.json');

  // Distribute requested frames across selected chapters (at least 1 per chapter)
  const shots = [];
  if (chapters.length === 1) {
    const n = Math.max(2, opt.frames);
    for (let i = 0; i < n; i++) shots.push({ ch: chapters[0], u: (i + 0.5) / n });
  } else {
    for (const ch of chapters) shots.push({ ch, u: 0.48 });
    if (shots.length < opt.frames) {
      shots.push({ ch: chapters[chapters.length - 1], u: 0.88 });
    }
  }

  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'px-sheet-'));
  const { server, port } = await startServer(MYSTERY_ROOT);
  const chrome = findChrome();
  if (!chrome) throw new Error('Chrome not found');
  let page;

  try {
    page = await launch({ chrome, gpu: opt.allowSoftware ? 'auto' : opt.gpu, uncapped: true });
    let loadedUrl = '';
    for (let i = 0; i < shots.length; i++) {
      const { ch, u } = shots[i];
      const pagePath = path.join(absDir, ch.page || 'index.html');
      const relUrl = path.relative(MYSTERY_ROOT, pagePath).split(path.sep).join('/');
      const qs = new URLSearchParams({ paused: '1', duration: '24' });
      if (ch.extra) for (const [k, v] of new URLSearchParams(ch.extra)) qs.set(k, v);
      const url = `http://127.0.0.1:${port}/${relUrl}?${qs.toString()}`;
      if (url !== loadedUrl) {
        await gotoPx(page, url, { timeout: 60000 });
        loadedUrl = url;
      }
      const t = +(u * 24).toFixed(2);
      const dataUrl = await page.eval(`(async () => {
        await window.__px.time(${t});
        window.__px.app.renderer.captureShake = true;
        return window.__px.capture('final', 1);
      })()`, { timeout: 60000 });
      const buf = Buffer.from(dataUrl.slice(dataUrl.indexOf(',') + 1), 'base64');
      fs.writeFileSync(path.join(tmpDir, `f${String(i + 1).padStart(2, '0')}.png`), buf);
      console.log(`  [${i + 1}/${shots.length}] ${ch.id} @ u=${u.toFixed(2)}`);
    }
    tileImages(tmpDir, shots.length, opt.out);
    console.log(`contact-sheet: OK ${opt.out} (${shots.length} frames)`);
  } finally {
    if (page) await page.close().catch(() => {});
    server.close();
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

main().catch((err) => {
  console.error(`contact-sheet: ERROR ${err.stack || err.message || err}`);
  process.exit(1);
});
