#!/usr/bin/env node
// @ts-check
// Windows-first Local GPU Raw-RGBA Streaming Recorder for Miya's Exit Interview (Plan B — Pixelcore).
// Inspired by NVlabs/nanolize (nano-code2video) capture.cjs:
//   - Launches ephemeral HTTP server rooted at mystery/ accepting POST /_px_frame
//   - Opens Chrome with hardware WebGL2 (D3D11 ANGLE on Windows, Metal on macOS, GL/Vulkan on Linux)
//   - Settles GI once at start, then runs an in-page tight step loop reading raw RGBA bytes
//     directly from app.renderer.capture('final').data and pipelining binary POSTs into ffmpeg stdin
//     (zero PNG encode, zero base64, zero CDP string transfer, zero temp files on disk)
//   - Outputs 1920x1080 exact integer nearest-neighbor H.264 with explicit BT.709 color tags.
//
// Usage:
//   node tools/build/capture_pixelcore.mjs <page-rel-to-mystery> --out <out.mp4> --seconds <S>
//     [--fps 24] [--width 1920] [--height 1080] [--quality high|med|low]
//     [--gpu hardware|d3d11|vulkan|gl|metal|swiftshader] [--allow-software]
//     [--check-gpu] [--from 0] [--extra "k=v&..."]

import fs from 'node:fs';
import http from 'node:http';
import os from 'node:os';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { once } from 'node:events';
import { fileURLToPath } from 'node:url';
import { launch, findChrome } from '../../pixelcore/scripts/harness.mjs';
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
  const defaultThreads = Math.max(2, Math.min(4, Math.floor((os.cpus().length || 4) / 2)));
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
    crf: 19,
    preset: 'fast',
    encoder: process.env.PX_ENCODER || 'auto',
    threads: Number(process.env.PX_FFMPEG_THREADS || defaultThreads),
    yieldMs: Number(process.env.PX_YIELD_MS ?? (process.platform === 'win32' ? 4 : 0)),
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
    else if (a === '--encoder') out.encoder = argv[++i];
    else if (a === '--threads') out.threads = Number(argv[++i]);
    else if (a === '--yield-ms') out.yieldMs = Number(argv[++i]);
    else if (a === '--extra') out.extra = argv[++i];
    else if (a === '--allow-software') out.allowSoftware = true;
    else if (a === '--check-gpu') out.checkGpu = true;
    else if (!a.startsWith('-')) out.page = a;
    else throw new Error(`Unknown flag: ${a}`);
  }
  return out;
}

function detectNvenc(ff) {
  const res = spawnSync(ff, [
    '-hide_banner', '-loglevel', 'error',
    '-f', 'lavfi', '-i', 'color=c=black:s=256x144:d=0.04:r=24',
    '-c:v', 'h264_nvenc', '-preset', 'p4', '-f', 'null', '-',
  ], { timeout: 8000, stdio: 'ignore' });
  return res.status === 0;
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

function startServer(rootDir, frameHandler) {
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => {
      if (req.url === '/_px_frame' && req.method === 'POST') {
        frameHandler(req, res);
        return;
      }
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

  let ffProc = null;
  let expectedBytes = 0;
  let gotFrames = 0;
  let totalFrames = 0;
  let pipeError = null;
  const t0 = Date.now();

  const frameHandler = (req, res) => {
    if (!ffProc || pipeError) {
      res.writeHead(500); res.end('ffmpeg closed'); return;
    }
    let n = 0;
    req.on('data', (c) => { n += c.length; });
    req.pipe(ffProc.stdin, { end: false });
    req.on('end', () => {
      if (expectedBytes && n !== expectedBytes) {
        pipeError = new Error(`Frame byte mismatch: got ${n}, expected ${expectedBytes}`);
        res.writeHead(400); res.end('bad size');
        return;
      }
      gotFrames++;
      const step = process.stdout.isTTY ? Math.max(1, Math.round(opt.fps)) : Math.max(1, Math.round(opt.fps * 15));
      if (gotFrames % step === 0 || gotFrames === totalFrames) {
        const elapsed = (Date.now() - t0) / 1000;
        const rate = gotFrames / Math.max(0.001, elapsed);
        const eta = (totalFrames - gotFrames) / Math.max(0.001, rate);
        const msg = `  rendered ${gotFrames}/${totalFrames} frames (${rate.toFixed(1)} fps, ETA ${eta.toFixed(0)}s)`;
        process.stdout.write(process.stdout.isTTY ? `\r${msg}   ` : `${msg}\n`);
      }
      res.writeHead(200); res.end('ok');
    });
    req.on('error', (err) => {
      pipeError = err;
      res.writeHead(500); res.end(String(err));
    });
  };

  const { server, port } = await startServer(MYSTERY_ROOT, frameHandler);
  const gpuMode = opt.allowSoftware ? 'auto' : opt.gpu;
  let page;

  try {
    page = await launch({ chrome, gpu: gpuMode, uncapped: true, watchBusy: false });

    await page.goto('about:blank');
    const glInfo = await probeWebGL(page);
    const sw = isSoftwareRenderer(glInfo.renderer);

    if (opt.checkGpu) {
      console.log(`Chrome:   ${chrome}`);
      console.log(`ffmpeg:   ${ff || '(NOT FOUND)'}`);
      console.log(`WebGL2:   ${glInfo.ok ? 'OK' : 'MISSING'}`);
      console.log(`GPU:      ${glInfo.renderer} (${sw ? 'SOFTWARE - SLOW' : 'HARDWARE ACCELERATED'})`);
      process.exit(glInfo.ok && !sw ? 0 : 2);
    }

    if (!opt.page || !opt.out || !(opt.seconds > 0)) {
      console.error('Usage: capture_pixelcore.mjs <page> --out <out.mp4> --seconds <S> [--fps 24] [--allow-software]');
      process.exit(1);
    }

    console.log(`pixelcore-capture: GPU = ${glInfo.renderer} [${sw ? 'SOFTWARE' : 'HARDWARE'}] (Raw RGBA stream + BT.709)`);
    if (sw && !opt.allowSoftware) {
      throw new Error(
        `Chrome fell back to software WebGL2 (${glInfo.renderer}). ` +
        `Check GPU drivers or try --gpu vulkan / --gpu gl, or pass --allow-software for slow CPU testing.`
      );
    }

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

    await gotoPx(page, url, { timeout: 180000 });

    // Query exact internal resolution (e.g. 480x270) from renderer
    const dims = await page.eval(`(() => {
      const r = window.__px.app.renderer;
      r.captureShake = true;
      return { w: r.width, h: r.height };
    })()`);
    expectedBytes = dims.w * dims.h * 4;
    totalFrames = Math.max(1, Math.round(opt.seconds * opt.fps));

    const outPath = path.resolve(opt.out);
    fs.mkdirSync(path.dirname(outPath), { recursive: true });

    // Auto-select NVIDIA h264_nvenc when available, falling back cleanly to libx264
    const useNvenc = opt.encoder === 'h264_nvenc' || (opt.encoder === 'auto' && detectNvenc(ff));
    const encArgs = useNvenc
      ? ['-c:v', 'h264_nvenc', '-preset', 'p4', '-rc', 'vbr', '-cq', String(opt.crf), '-b:v', '0']
      : ['-c:v', 'libx264', '-preset', opt.preset, '-crf', String(opt.crf), '-threads', String(opt.threads)];
    console.log(`pixelcore-capture: encoder = ${useNvenc ? 'h264_nvenc [NVIDIA GPU]' : `libx264 [CPU, ${opt.threads} threads]`}`);

    // Pipe raw RGBA frames directly into ffmpeg stdin -> exact integer 1080p BT.709 H.264
    const ffArgs = [
      '-loglevel', 'error', '-y',
      '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${dims.w}x${dims.h}`, '-r', String(opt.fps), '-i', 'pipe:0',
      '-vf', `scale=${opt.width}:${opt.height}:flags=neighbor:out_color_matrix=bt709:out_range=tv`,
      ...encArgs,
      '-maxrate', '6000k', '-bufsize', '12000k',
      '-pix_fmt', 'yuv420p',
      '-color_primaries', 'bt709', '-colorspace', 'bt709', '-color_trc', 'bt709',
      '-movflags', '+faststart', '-an', outPath,
    ];
    ffProc = spawn(ff, ffArgs, { stdio: ['pipe', 'inherit', 'inherit'] });
    ffProc.on('error', (e) => { pipeError = e; });
    const ffDone = once(ffProc, 'close');

    // Run in-page step + raw RGBA double-buffered HTTP POST loop (with crisp integer shotZoom & gentle desktop yield)
    await page.eval(`(async () => {
      const px = window.__px;
      const r = px.app.renderer;
      const W = r.width, H = r.height;
      const from = ${opt.from};
      const total = ${totalFrames};
      const fps = ${opt.fps};
      const yieldMs = ${Math.max(0, opt.yieldMs)};
      const zoomBuf = new Uint8Array(W * H * 4);
      const zoomBuf32 = new Uint32Array(zoomBuf.buffer);
      function applyZoom(srcBytes, zInfo) {
        if (!zInfo || !(zInfo.zoom > 1.002)) return new Uint8Array(srcBytes);
        const z = Math.min(2.5, Math.max(1.0, zInfo.zoom));
        const cw = W / z;
        const ch = H / z;
        const fx = Math.max(0, Math.min(1, zInfo.focusX ?? 0.5));
        const fy = Math.max(0, Math.min(1, zInfo.focusY ?? 0.5));
        const x0 = Math.max(0, Math.min(W - cw, fx * W - cw * 0.5));
        const y0 = Math.max(0, Math.min(H - ch, fy * H - ch * 0.5));
        const src32 = new Uint32Array(srcBytes.buffer, srcBytes.byteOffset, W * H);
        const sxStep = cw / W;
        const syStep = ch / H;
        for (let y = 0; y < H; y++) {
          const sy = Math.min(H - 1, (y0 + (y + 0.5) * syStep) | 0);
          const sRow = sy * W;
          const dRow = y * W;
          for (let x = 0; x < W; x++) {
            const sx = Math.min(W - 1, (x0 + (x + 0.5) * sxStep) | 0);
            zoomBuf32[dRow + x] = src32[sRow + sx];
          }
        }
        return new Uint8Array(zoomBuf);
      }
      if (from > 0) await px.time(from);
      else px.pause(true);
      r.captureShake = true;
      r.settle();
      let prevTick = 0;
      let pending = Promise.resolve();
      for (let f = 0; f < total; f++) {
        const targetTick = Math.round((f * 60) / fps);
        const dtTicks = targetTick - prevTick;
        if (dtTicks > 0) {
          px.step(dtTicks);
          prevTick = targetTick;
        }
        const cap = r.capture('final');
        const copy = applyZoom(cap.data, window.__shotZoom);
        await pending;
        pending = fetch('/_px_frame', { method: 'POST', body: copy }).then((res) => {
          if (!res.ok) throw new Error('frame pipe failed: HTTP ' + res.status);
        });
        if (yieldMs > 0) await new Promise((res) => setTimeout(res, yieldMs));
      }
      await pending;
    })()`, { timeout: Math.max(120000, totalFrames * 8000) });

    process.stdout.write('\n');
    ffProc.stdin.end();
    const [code] = await ffDone;
    if (pipeError) throw pipeError;
    if (code !== 0) throw new Error(`ffmpeg exited with code ${code}`);
    if (gotFrames !== totalFrames) throw new Error(`Frame count mismatch: ${gotFrames}/${totalFrames}`);

    const elapsed = (Date.now() - t0) / 1000;
    const mb = (fs.statSync(outPath).size / (1024 * 1024)).toFixed(2);
    console.log(`pixelcore-capture: OK ${outPath} (${totalFrames} frames @ ${opt.fps}fps, ${mb} MB in ${elapsed.toFixed(1)}s)`);
  } finally {
    if (ffProc && !ffProc.killed) {
      try { ffProc.stdin.end(); } catch { /* ignore */ }
    }
    if (page) await page.close().catch(() => {});
    server.close();
  }
}

main().catch((err) => {
  console.error(`\npixelcore-capture: ERROR ${err.stack || err.message || err}`);
  process.exit(1);
});
