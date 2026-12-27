#!/usr/bin/env node
// @ts-check
// Windows-first Local GPU streaming recorder for Miya's Exit Interview (Plan B — Pixelcore).
// Launches an ephemeral HTTP server rooted at mystery/, opens Chrome with hardware WebGL2
// (D3D11 ANGLE on Windows, Metal on macOS, GL/Vulkan on Linux), steps at exact 24fps cadence,
// and pipes 480x270 PNG frames directly into ffmpeg's stdin (4x nearest-neighbor -> 1920x1080)
// with zero temporary PNG files on disk.
//
// Usage:
//   node tools/build/capture_pixelcore.mjs <page-rel-to-mystery> --out <out.mp4> --seconds <S>
//     [--fps 24] [--width 1920] [--height 1080] [--quality high|med|low]
//     [--gpu hardware|d3d11|vulkan|gl|metal|swiftshader] [--allow-software]
//     [--check-gpu] [--from 0] [--extra "k=v&..."]

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { launch, captureExpr, findChrome } from '../../pixelcore/scripts/harness.mjs';
import { gotoPx } from '../../pixelcore/scripts/lib/px.mjs';
import { ffmpegBin } from '../../pixelcore/scripts/lib/ffmpeg.mjs';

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
  '.wav':  'audio/wav',
  '.mp4':  'video/mp4',
};

function parseArgs(argv) {
  const out = {
    page: '',
    out: '',
    seconds: 0,
    from: 0,
    fps: 24,
    width: 1920,
    height: 1080,
    quality: '',
    gpu: process.platform === 'win32' ? 'd3d11' : 'hardware',
    allowSoftware: false,
    checkGpu: false,
    extra: '',
    crf: 20,
    preset: 'fast',
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--out') out.out = argv[++i];
    else if (a === '--seconds') out.seconds = Number(argv[++i]);
    else if (a === '--from') out.from = Number(argv[++i]);
    else if (a === '--fps') out.fps = Number(argv[++i]);
    else if (a === '--width') out.width = Number(argv[++i]);
    else if (a === '--height') out.height = Number(argv[++i]);
    else if (a === '--quality' || a === '-q') out.quality = argv[++i];
    else if (a === '--gpu') out.gpu = argv[++i];
    else if (a === '--crf') out.crf = Number(argv[++i]);
    else if (a === '--preset') out.preset = argv[++i];
    else if (a === '--extra') out.extra = argv[++i];
    else if (a === '--allow-software') out.allowSoftware = true;
    else if (a === '--check-gpu') out.checkGpu = true;
    else if (!a.startsWith('-')) out.page = a;
    else throw new Error(`Unknown flag: ${a}`);
  }
  return out;
}

/** Start a minimal static server rooted at mystery/ on an ephemeral local port. */
function startServer(rootDir) {
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => {
      try {
        const cleanPath = decodeURIComponent((req.url || '/').split('?')[0]);
        const rel = cleanPath.replace(/^\/+/, '');
        const full = path.resolve(rootDir, rel);
        if (!full.startsWith(rootDir)) {
          res.writeHead(403); res.end('Forbidden'); return;
        }
        let target = full;
        if (fs.existsSync(target) && fs.statSync(target).isDirectory()) {
          target = path.join(target, 'index.html');
        }
        if (!fs.existsSync(target)) {
          res.writeHead(404); res.end('Not found'); return;
        }
        const ext = path.extname(target).toLowerCase();
        res.writeHead(200, {
          'Content-Type': MIME[ext] || 'application/octet-stream',
          'Cache-Control': 'no-store',
        });
        fs.createReadStream(target).pipe(res);
      } catch (err) {
        res.writeHead(500); res.end(String(err));
      }
    });
    server.on('error', reject);
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address();
      resolve({ server, port: typeof addr === 'object' && addr ? addr.port : 0 });
    });
  });
}

function isSoftwareRenderer(renderer) {
  return /swiftshader|llvmpipe|softpipe|software|microsoft basic render/i.test(renderer || '');
}

async function probeWebGL(page) {
  return page.eval(`(() => {
    const c = document.createElement('canvas');
    const gl = c.getContext('webgl2');
    if (!gl) return { ok: false, renderer: 'none' };
    const ext = gl.getExtension('WEBGL_debug_renderer_info');
    const renderer = ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER);
    const vendor = ext ? gl.getParameter(ext.UNMASKED_VENDOR_WEBGL) : gl.getParameter(gl.VENDOR);
    return { ok: true, renderer: String(renderer || ''), vendor: String(vendor || '') };
  })()`);
}

async function main() {
  const opt = parseArgs(process.argv.slice(2));
  const chrome = findChrome();
  if (!chrome) {
    console.error('ERROR: Chrome/Edge not found. Install Google Chrome or set CHROME=C:\\Path\\to\\chrome.exe');
    process.exit(1);
  }

  const ff = ffmpegBin();
  if (!opt.checkGpu && !ff) {
    console.error('ERROR: ffmpeg not found on PATH. On Windows: winget install Gyan.FFmpeg');
    process.exit(1);
  }

  const { server, port } = await startServer(MYSTERY_ROOT);
  const gpuMode = opt.allowSoftware ? 'auto' : opt.gpu;
  let page;

  try {
    page = await launch({ chrome, gpu: gpuMode, uncapped: true });

    if (opt.checkGpu) {
      await page.goto('about:blank');
      const info = await probeWebGL(page);
      const sw = isSoftwareRenderer(info.renderer);
      console.log(`Chrome:   ${chrome}`);
      console.log(`ffmpeg:   ${ff || '(NOT FOUND)'}`);
      console.log(`WebGL2:   ${info.ok ? 'OK' : 'MISSING'}`);
      console.log(`GPU:      ${info.renderer} (${sw ? 'SOFTWARE - SLOW' : 'HARDWARE ACCELERATED'})`);
      process.exit(info.ok && !sw ? 0 : 2);
    }

    if (!opt.page || !opt.out || !(opt.seconds > 0)) {
      console.error('Usage: capture_pixelcore.mjs <page> --out <out.mp4> --seconds <S> [--fps 24] [--allow-software]');
      process.exit(1);
    }

    // Build URL relative to mystery/
    const absPage = path.resolve(MYSTERY_ROOT, opt.page);
    const relUrl = path.relative(MYSTERY_ROOT, absPage).split(path.sep).join('/');
    const qs = new URLSearchParams();
    qs.set('paused', '1');
    qs.set('duration', String(opt.seconds + opt.from));
    if (opt.quality) qs.set('q', opt.quality);
    if (opt.extra) {
      for (const [k, v] of new URLSearchParams(opt.extra)) qs.set(k, v);
    }
    const url = `http://127.0.0.1:${port}/${relUrl}?${qs.toString()}`;

    await gotoPx(page, url, { timeout: 60000 });
    const glInfo = await probeWebGL(page);
    const sw = isSoftwareRenderer(glInfo.renderer);
    console.log(`pixelcore-capture: GPU = ${glInfo.renderer} [${sw ? 'SOFTWARE' : 'HARDWARE'}]`);
    if (sw && !opt.allowSoftware) {
      throw new Error(
        `Chrome fell back to software WebGL2 (${glInfo.renderer}). ` +
        `Check GPU drivers or try --gpu vulkan / --gpu gl, or pass --allow-software for slow CPU testing.`
      );
    }

    // Seek to starting timestamp if --from > 0
    if (opt.from > 0) {
      await page.eval(`window.__px.time(${opt.from})`);
    } else {
      await page.eval(`window.__px.pause(true)`);
    }

    const totalFrames = Math.max(1, Math.round(opt.seconds * opt.fps));
    const outPath = path.resolve(opt.out);
    fs.mkdirSync(path.dirname(outPath), { recursive: true });

    // Pipe 480x270 PNG frames directly to ffmpeg stdin -> exact integer nearest-neighbor 1080p MP4
    const ffArgs = [
      '-loglevel', 'error', '-y',
      '-f', 'image2pipe', '-vcodec', 'png', '-r', String(opt.fps), '-i', '-',
      '-vf', `scale=${opt.width}:${opt.height}:flags=neighbor`,
      '-c:v', 'libx264', '-preset', opt.preset, '-crf', String(opt.crf),
      '-maxrate', '6000k', '-bufsize', '12000k',
      '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
      '-an', outPath,
    ];
    const ffProc = spawn(ff, ffArgs, { stdio: ['pipe', 'inherit', 'inherit'] });
    let ffError = null;
    ffProc.on('error', (e) => { ffError = e; });

    const capExpr = captureExpr('final', '__px', 1);
    const t0 = Date.now();
    let prevTick = 0;

    for (let f = 0; f < totalFrames; f++) {
      if (ffError) throw ffError;
      const targetTick = Math.round((f * 60) / opt.fps);
      const stepTicks = targetTick - prevTick;
      if (stepTicks > 0) {
        await page.eval(`window.__px.step(${stepTicks})`);
        prevTick = targetTick;
      }
      const dataUrl = await page.eval(capExpr);
      const comma = dataUrl.indexOf(',');
      if (comma < 0) throw new Error('Unexpected capture payload (missing data URL comma)');
      const pngBuf = Buffer.from(dataUrl.slice(comma + 1), 'base64');
      if (!ffProc.stdin.write(pngBuf)) {
        await new Promise((r) => ffProc.stdin.once('drain', r));
      }

      if ((f + 1) % Math.max(1, Math.round(opt.fps)) === 0 || f + 1 === totalFrames) {
        const elapsed = (Date.now() - t0) / 1000;
        const rate = (f + 1) / Math.max(0.001, elapsed);
        const eta = (totalFrames - (f + 1)) / Math.max(0.001, rate);
        process.stdout.write(
          `\r  rendered ${f + 1}/${totalFrames} frames (${rate.toFixed(1)} fps, ETA ${eta.toFixed(0)}s)   `
        );
      }
    }
    process.stdout.write('\n');
    ffProc.stdin.end();
    const code = await new Promise((resolve) => ffProc.on('close', resolve));
    if (code !== 0) throw new Error(`ffmpeg exited with code ${code}`);

    const elapsed = (Date.now() - t0) / 1000;
    const mb = (fs.statSync(outPath).size / (1024 * 1024)).toFixed(2);
    console.log(`pixelcore-capture: OK ${outPath} (${totalFrames} frames @ ${opt.fps}fps, ${mb} MB in ${elapsed.toFixed(1)}s)`);
  } finally {
    if (page) await page.close().catch(() => {});
    server.close();
  }
}

main().catch((err) => {
  console.error(`\npixelcore-capture: ERROR ${err.stack || err.message || err}`);
  process.exit(1);
});
