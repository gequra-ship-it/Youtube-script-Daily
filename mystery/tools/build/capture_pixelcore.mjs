#!/usr/bin/env node
// @ts-check
// Records pages of mystery/ to H.264 on the local GPU.
// Chrome (hardware WebGL2) steps the page frame by frame and posts the raw 480x270 RGBA frame with its shot zoom;
// zoom.mjs expands it straight to the output size (even pixels at every quarter zoom) and ffmpeg encodes it, BT.709.
// A frame is answered only when ffmpeg has taken it, so a slow encoder slows the page instead of filling the memory.
// The file appears under its name only when it is complete (<out>.part.mp4 until then).
//
// Usage:
//   node tools/build/capture_pixelcore.mjs <page> --out <out.mp4> --seconds <S>
//     [--fps 24] [--width 1920] [--height 1080] [--quality high|med|low] [--from 0] [--extra "k=v&..."]
//   node tools/build/capture_pixelcore.mjs --jobs <jobs.json>      [{ "page", "out", "seconds", "extra"? }, ...] one after another
//     in ONE browser: compiling the shaders costs about a minute, and only the first page pays it
//     [--crf 14] [--maxrate 20000k] [--gpu hardware|d3d11|vulkan|gl|metal|swiftshader] [--allow-software] [--check-gpu]
// env: PX_YIELD_MS (pause per frame, 4 on Windows; 0 for an unattended queue), PX_ENCODER, PX_FFMPEG_THREADS

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { once } from 'node:events';
import { launch, findChrome } from '../../pixelcore/scripts/harness.mjs';
import { gotoPx } from '../../pixelcore/scripts/lib/px.mjs';
import { ffmpegBin } from '../../pixelcore/scripts/lib/ffmpeg.mjs';
import { MYSTERY_ROOT, FRAME_SENDER, pageUrl, startPageServer } from './page_server.mjs';
import { expandFrame } from './zoom.mjs';

function parseArgs(argv) {
  const defaultThreads = Math.max(2, Math.min(4, Math.floor((os.cpus().length || 4) / 2)));
  const out = {
    page: '',
    jobs: '',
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
    crf: 14,
    maxrate: '20000k',
    preset: 'fast',
    encoder: process.env.PX_ENCODER || 'auto',
    threads: Number(process.env.PX_FFMPEG_THREADS || defaultThreads),
    yieldMs: Number(process.env.PX_YIELD_MS ?? (process.platform === 'win32' ? 4 : 0)),
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--out') out.out = argv[++i];
    else if (a === '--jobs') out.jobs = argv[++i];
    else if (a === '--seconds') out.seconds = Number(argv[++i]);
    else if (a === '--from') out.from = Number(argv[++i]);
    else if (a === '--fps') out.fps = Number(argv[++i]);
    else if (a === '--width') out.width = Number(argv[++i]);
    else if (a === '--height') out.height = Number(argv[++i]);
    else if (a === '--quality' || a === '-q') out.quality = argv[++i];
    else if (a === '--gpu') out.gpu = argv[++i];
    else if (a === '--crf') out.crf = Number(argv[++i]);
    else if (a === '--maxrate') out.maxrate = argv[++i];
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

  /** @type {{ page: string, out: string, seconds: number, extra?: string }[]} */
  const jobs = opt.jobs ? JSON.parse(fs.readFileSync(opt.jobs, 'utf8')) : [opt];
  if (!opt.checkGpu && !jobs.every((q) => q.page && q.out && q.seconds > 0)) {
    throw new Error('usage: capture_pixelcore.mjs <page> --out <out.mp4> --seconds <S> [--fps 24] | --jobs <jobs.json>');
  }

  /** who takes the frames now @type {(raw: Buffer, zoom: any) => Promise<void>} */
  let take = async () => { throw new Error('no capture is running'); };
  const server = await startPageServer((raw, zoom) => take(raw, zoom));
  /** @type {any} */ let page;
  try {
    page = await launch({ chrome, gpu: opt.allowSoftware ? 'auto' : opt.gpu, uncapped: true, watchBusy: false });
    await page.goto('about:blank');
    const glInfo = await probeWebGL(page);
    const sw = isSoftwareRenderer(glInfo.renderer);

    if (opt.checkGpu) {
      console.log(`Chrome:   ${chrome}`);
      console.log(`ffmpeg:   ${ff || '(NOT FOUND)'}`);
      console.log(`WebGL2:   ${glInfo.ok ? 'OK' : 'MISSING'}`);
      console.log(`GPU:      ${glInfo.renderer} (${sw ? 'SOFTWARE - SLOW' : 'HARDWARE ACCELERATED'})`);
      process.exitCode = glInfo.ok && !sw ? 0 : 2;
      return; // (through finally, so that Chrome is closed)
    }
    console.log(`pixelcore-capture: GPU = ${glInfo.renderer} [${sw ? 'SOFTWARE' : 'HARDWARE'}]`);
    if (sw && !opt.allowSoftware) {
      throw new Error(
        `Chrome fell back to software WebGL2 (${glInfo.renderer}). ` +
        `Check GPU drivers or try --gpu vulkan / --gpu gl, or pass --allow-software for slow CPU testing.`
      );
    }

    // NVIDIA h264_nvenc when it works here, else libx264
    const useNvenc = opt.encoder === 'h264_nvenc' || (opt.encoder === 'auto' && detectNvenc(ff));
    const encArgs = useNvenc
      ? ['-c:v', 'h264_nvenc', '-preset', 'p4', '-rc', 'vbr', '-cq', String(opt.crf), '-b:v', '0']
      : ['-c:v', 'libx264', '-preset', opt.preset, '-crf', String(opt.crf), '-threads', String(opt.threads)];
    console.log(`pixelcore-capture: encoder = ${useNvenc ? 'h264_nvenc [NVIDIA GPU]' : `libx264 [CPU, ${opt.threads} threads]`}`);

    for (const job of jobs) await capture(page, server.base, { ...opt, ...job }, ff, encArgs, (f) => { take = f; });
  } finally {
    if (page) await page.close().catch(() => {});
    server.close();
  }
}

/**
 * One page to one file.
 * @param {any} page @param {string} base @param {any} opt @param {string} ff @param {string[]} encArgs
 * @param {(take: (raw: Buffer, zoom: any) => Promise<void>) => void} listen
 */
async function capture(page, base, opt, ff, encArgs, listen) {
  const t0 = Date.now(), outPath = path.resolve(opt.out), partPath = outPath.replace(/(\.\w+)?$/, '.part$1');
  const total = Math.max(1, Math.round(opt.seconds * opt.fps));
  let got = 0, tFirst = 0;
  /** @type {any} */ let pipeError = null;

  await gotoPx(page, pageUrl(base, opt.page, {
    paused: 1, duration: opt.seconds + opt.from, ...(opt.quality ? { q: opt.quality } : {}),
  }, opt.extra), { timeout: 180000 });
  const dims = await page.eval(`(() => {
    const r = window.__px.app.renderer;
    r.captureShake = true;
    return { w: r.width, h: r.height };
  })()`);
  const big = new Uint32Array(opt.width * opt.height), out = Buffer.from(big.buffer);

  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  const ffProc = spawn(ff, [
    '-loglevel', 'error', '-y',
    '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${opt.width}x${opt.height}`, '-r', String(opt.fps), '-i', 'pipe:0',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv',
    ...encArgs,
    '-maxrate', opt.maxrate, '-bufsize', `${parseInt(opt.maxrate, 10) * 2}k`,
    '-pix_fmt', 'yuv420p',
    '-color_primaries', 'bt709', '-colorspace', 'bt709', '-color_trc', 'bt709',
    '-movflags', '+faststart', '-an', partPath,
  ], { stdio: ['pipe', 'inherit', 'inherit'] });
  ffProc.on('error', (e) => { pipeError ??= e; });
  ffProc.stdin.on('error', (e) => { pipeError ??= e; });
  const ffDone = once(ffProc, 'close');

  // One raw frame: expand, hand to ffmpeg, and answer when the pipe has taken it all (then `big` is free again)
  listen(async (raw, zoom) => {
    if (pipeError) throw pipeError;
    if (raw.length !== dims.w * dims.h * 4) throw (pipeError = new Error(`frame of ${raw.length} bytes, expected ${dims.w * dims.h * 4}`));
    expandFrame(new Uint32Array(raw.buffer, raw.byteOffset, dims.w * dims.h), dims.w, dims.h, zoom, big, opt.width, opt.height);
    await new Promise((ok, no) => ffProc.stdin.write(out, (e) => (e ? no(pipeError ??= e) : ok(null))));
    if (!got++) tFirst = Date.now();
    const step = Math.max(1, Math.round(opt.fps * (process.stdout.isTTY ? 1 : 15)));
    if (got % step === 0 || got === total) {
      const rate = Math.max(1, got - 1) / Math.max(0.001, (Date.now() - tFirst) / 1000);
      const msg = `  rendered ${got}/${total} frames (${rate.toFixed(1)} fps, ETA ${((total - got) / rate).toFixed(0)}s)`;
      process.stdout.write(process.stdout.isTTY ? `\r${msg}   ` : `${msg}\n`);
    }
  });

  try {
    // In the page: step, capture, post. One post is in flight while the next frame is drawn.
    await page.eval(`(async () => {
      const px = window.__px, r = px.app.renderer, { grab, post } = ${FRAME_SENDER};
      const from = ${opt.from}, total = ${total}, fps = ${opt.fps}, yieldMs = ${Math.max(0, opt.yieldMs)};
      if (from > 0) await px.time(from);
      else px.pause(true);
      r.captureShake = true;
      r.settle();
      let tick = 0, pending = Promise.resolve();
      for (let f = 0; f < total; f++) {
        const to = Math.round((f * 60) / fps);
        if (to > tick) px.step(to - tick);
        tick = to;
        const shot = grab(r);
        await pending;          // one post at a time: the order of the frames is the order of the film
        pending = post(shot);
        pending.catch(() => {});
        if (yieldMs > 0) await new Promise((res) => setTimeout(res, yieldMs));
      }
      await pending;
    })()`, { timeout: Math.max(120000, total * 8000) }).catch((/** @type {any} */ e) => { throw pipeError ?? e; });

    if (process.stdout.isTTY) process.stdout.write('\n');
    ffProc.stdin.end();
    const [code] = await ffDone;
    if (pipeError) throw pipeError;
    if (code !== 0) throw new Error(`ffmpeg exited with code ${code}`);
    if (got !== total) throw new Error(`Frame count mismatch: ${got}/${total}`);
    fs.renameSync(partPath, outPath);
  } finally {
    if (ffProc.exitCode === null && ffProc.signalCode === null) { ffProc.kill(); await ffDone.catch(() => {}); }
    fs.rmSync(partPath, { force: true });
  }

  const mb = (fs.statSync(outPath).size / (1024 * 1024)).toFixed(2);
  console.log(`pixelcore-capture: OK ${outPath} (${total} frames @ ${opt.fps}fps, ${mb} MB in ${((Date.now() - t0) / 1000).toFixed(1)}s, of which ${((tFirst - t0) / 1000).toFixed(1)}s start)`);
}

main().catch((err) => {
  console.error(`\npixelcore-capture: ERROR ${err.stack || err.message || err}`);
  process.exitCode = 1;
  setTimeout(() => process.exit(1), 3000).unref();
});
