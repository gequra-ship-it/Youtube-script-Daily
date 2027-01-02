#!/usr/bin/env node
// @ts-check
// Frames of a film on one picture, taken where they say something: in the middle of shots, at the real chapter length,
// with the zoom the capture applies. Uses the GPU: one run at a time.
//
//   node tools/check/contact_sheet.mjs videos/<slug> --out qa.jpg [--frames 12]             the whole film, shots spread over all chapters
//   node tools/check/contact_sheet.mjs videos/<slug> --out qa.jpg --chapter 3 [--frames 24]  one chapter (1 = the first): every shot in turn
//   node tools/check/contact_sheet.mjs videos/<slug> --out qa.jpg --chapter all              one sheet per chapter (qa_ch01.jpg ...), one browser
//   node tools/check/contact_sheet.mjs --qa <film.mp4> [--out qa.jpg]                        a finished film: streams, loudness, black or frozen stretches, frames
//   [--at 2,14.5] seconds inside the chapter instead of shots · [--cols 4] · [--cell 480] · [--seconds S] chapter length
//   [--gpu auto|vulkan|d3d11] [--allow-software]
//
// Chapter seconds and paragraph times come from timing.json of the last narration (render.py --voice-only makes it in minutes);
// without it they are estimated from the words of the script (129 a minute). The film is drawn by the page itself, never by a copy.

import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { execFileSync, spawnSync } from 'node:child_process';
import { gotoPx } from '../../pixelcore/scripts/lib/px.mjs';
import { ffmpegBin, ffprobeBin } from '../../pixelcore/scripts/lib/ffmpeg.mjs';
import { createImage, drawText } from '../../pixelcore/scripts/lib/image.mjs';
import { FRAME_SENDER, MYSTERY_ROOT, pageUrl, startPageServer } from '../build/page_server.mjs';
import { openBrowser } from '../build/browser.mjs';
import { cacheDir } from '../build/store.mjs';
import { saysOfFilm } from '../build/word_clock.mjs';
import { expandFrame } from '../build/zoom.mjs';

const WPM = 129, PAD = 4, LABEL = 11;

function parseArgs(/** @type {string[]} */ argv) {
  const out = {
    target: '', out: '', qa: '', chapter: '', frames: 0, at: /** @type {number[]} */ ([]), cols: 0, cell: 480, seconds: 0,
    allowSoftware: false, gpu: 'auto',
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--out') out.out = argv[++i];
    else if (a === '--qa') out.qa = argv[++i];
    else if (a === '--chapter') out.chapter = argv[++i];
    else if (a === '--frames') out.frames = Number(argv[++i]);
    else if (a === '--at') out.at = argv[++i].split(',').map(Number);
    else if (a === '--cols') out.cols = Number(argv[++i]);
    else if (a === '--cell') out.cell = Number(argv[++i]);
    else if (a === '--seconds') out.seconds = Number(argv[++i]);
    else if (a === '--gpu') out.gpu = argv[++i];
    else if (a === '--allow-software') out.allowSoftware = true;
    else if (!a.startsWith('-')) out.target = a;
    else throw new Error(`Unknown flag: ${a}`);
  }
  return out;
}

/** Narration paragraphs of a video (part 1 of its script), or null: a lab folder has none. @param {string} dir */
function paragraphs(dir) {
  const cfg = path.join(dir, 'video.json'), used = path.join(MYSTERY_ROOT, 'scripts', 'daily', 'used');
  const own = fs.existsSync(cfg) ? JSON.parse(fs.readFileSync(cfg, 'utf8')).script : null;
  const name = own ? path.join(dir, own) : fs.existsSync(used) && fs.readdirSync(used).filter((f) => f.startsWith(`${path.basename(dir)}__`)).map((f) => path.join(used, f))[0];
  if (!name) return null;
  const text = fs.readFileSync(name, 'utf8').replace(/\r\n/g, '\n'), from = text.indexOf('=== 1부: TTS 입력용 전문 ===');
  if (from < 0) return null;
  const body = text.slice(text.indexOf('\n', from) + 1).split(/^=== .* ===$/m)[0];
  return body.split(/\n\s*\n/).map((p) => p.trim().replace(/\n/g, ' ')).filter(Boolean);
}

/** Chapters with their seconds and the page parameters of the real film. @param {string} dir @param {number} fixed */
function chaptersOf(dir, fixed) {
  const film = JSON.parse(fs.readFileSync(path.join(dir, 'film.json'), 'utf8')), paras = paragraphs(dir);
  const file = path.join(cacheDir(path.basename(dir)), 'timing.json');
  const timing = fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : null;
  const same = timing && paras && timing.script === createHash('sha1').update(paras.join('\n')).digest('hex') && timing.chapters.length === film.chapters.length
    && film.chapters.every((/** @type {any} */ c, /** @type {number} */ i) => String(c.paras) === String(timing.chapters[i].paras));
  const from = same ? 'timing.json' : paras ? `words at ${WPM} a minute` : 'no script: 24 s';
  const says = /** @type {any} */ (same && !fixed ? saysOfFilm(path.join(dir, 'scene.js'), timing) : {});
  const list = film.chapters.map((/** @type {any} */ c, /** @type {number} */ i) => {
    const ch = { n: i + 1, id: c.id ?? `ch${i + 1}`, page: path.join(dir, c.page ?? 'index.html'), seconds: fixed || 24, extra: c.extra ?? '', t: /** @type {number[]} */ ([]), p0: c.paras?.[0] ?? 1 };
    if (!paras || !c.paras) return ch;
    let pt = /** @type {number[]} */ ([]), seconds = 0;
    if (same) {
      seconds = timing.chapters[i].seconds;
      pt = (new URLSearchParams(timing.chapters[i].extra).get('pt') ?? '').split(',').map(Number);
    } else {
      for (let p = c.paras[0]; p <= c.paras[1]; p++) { pt.push(seconds); seconds += ((paras[p - 1] ?? '').split(/\s+/).length / WPM) * 60; }
    }
    const k = fixed ? fixed / seconds : 1, hits = same && !fixed ? new URLSearchParams(timing.chapters[i].extra).get('hits') : '';
    ch.seconds = seconds * k;
    ch.t = pt.map((v) => v * k);
    ch.extra = [c.extra, `p0=${c.paras[0]}`, `pt=${ch.t.map((v) => +v.toFixed(2)).join(',')}`, hits && `hits=${hits}`, says[i + 1]?.says && `says=${says[i + 1].says}`].filter(Boolean).join('&');
    return ch;
  });
  return { list, from };
}

/** `n` moments well inside shots: the middle of evenly chosen shots, and more of the longest ones when there are fewer shots. */
function moments(/** @type {any[]} */ shots, /** @type {number} */ duration, /** @type {number} */ n) {
  const S = (shots?.length ? shots : [{ u0: 0, u1: 1 }]).map((s) => ({ a: s.t0 ?? s.u0 * duration, b: s.t1 ?? s.u1 * duration, k: 0 }));
  if (n <= S.length) for (let i = 0; i < n; i++) S[Math.floor(((i + 0.5) * S.length) / n)].k = 1;
  else {
    for (const s of S) s.k = 1;
    for (let left = n - S.length; left > 0; left--) S.reduce((x, y) => ((y.b - y.a) / (y.k + 1) > (x.b - x.a) / (x.k + 1) ? y : x)).k++;
  }
  return S.flatMap((s, i) => Array.from({ length: s.k }, (_, j) => ({ shot: i + 1, t: s.a + ((j + 0.5) / s.k) * (s.b - s.a) })));
}

/** One sheet. @param {{ img: Uint8Array, label: string }[]} cells @param {number} cw @param {number} cols @param {string} out */
function writeSheet(cells, cw, cols, out) {
  const chh = Math.round((cw * 9) / 16), n = cells.length, perRow = Math.min(n, cols || (cw >= 480 ? 4 : 6)), rows = Math.ceil(n / perRow);
  const W = perRow * (cw + PAD) + PAD, H = rows * (chh + LABEL + PAD) + PAD, sheet = createImage(W + (W & 1), H + (H & 1), [11, 15, 23, 255]);
  cells.forEach((c, i) => {
    const x = PAD + (i % perRow) * (cw + PAD), y = PAD + Math.floor(i / perRow) * (chh + LABEL + PAD);
    drawText(sheet, x, y + 1, c.label, [170, 176, 190, 255]);
    for (let r = 0; r < chh; r++) sheet.data.set(c.img.subarray(r * cw * 4, (r + 1) * cw * 4), ((y + LABEL + r) * sheet.width + x) * 4);
  });
  fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
  execFileSync(needFfmpeg(), ['-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${sheet.width}x${sheet.height}`, '-i', 'pipe:0',
    '-frames:v', '1', '-q:v', '2', out], { input: Buffer.from(sheet.data.buffer, sheet.data.byteOffset, sheet.data.byteLength), maxBuffer: 1 << 28 });
  console.log(`contact-sheet: OK ${out} (${n} frames)`);
}

function needFfmpeg() { const f = ffmpegBin(); if (!f) throw new Error('ffmpeg not found'); return f; }

/** The frame as the film shows it: cropped by the shot's zoom at 1080p, then averaged down to the cell. */
function toCell(/** @type {Buffer} */ raw, /** @type {any} */ zoom, /** @type {number} */ cw) {
  const big = new Uint32Array(1920 * 1080), chh = Math.round((cw * 9) / 16), out = new Uint8Array(cw * chh * 4);
  expandFrame(new Uint32Array(raw.buffer, raw.byteOffset, raw.length / 4), 480, 270, zoom, big, 1920, 1080);
  const b = new Uint8Array(big.buffer), k = 1920 / cw;
  for (let y = 0; y < chh; y++) for (let x = 0; x < cw; x++) {
    const x0 = Math.floor(x * k), x1 = Math.max(x0 + 1, Math.floor((x + 1) * k)), y0 = Math.floor(y * k), y1 = Math.max(y0 + 1, Math.min(1080, Math.floor((y + 1) * k)));
    let r = 0, g = 0, l = 0, n = 0;
    for (let Y = y0; Y < y1; Y++) for (let X = x0; X < x1; X++) { const q = (Y * 1920 + X) * 4; r += b[q]; g += b[q + 1]; l += b[q + 2]; n++; }
    out.set([r / n, g / n, l / n, 255], (y * cw + x) * 4);
  }
  return out;
}

function qaVideo(/** @type {string} */ mp4, /** @type {string} */ outJpg) {
  const ff = needFfmpeg(), fp = ffprobeBin();
  if (!fp) throw new Error('ffprobe not found');
  const probe = JSON.parse(execFileSync(fp, ['-v', 'error', '-show_format', '-show_streams', '-of', 'json', mp4], { encoding: 'utf8' }));
  const v = probe.streams.find((/** @type {any} */ s) => s.codec_type === 'video'), a = probe.streams.find((/** @type {any} */ s) => s.codec_type === 'audio');
  const vd = Number(v?.duration || probe.format?.duration || 0), ad = Number(a?.duration || 0), bad = [];
  console.log(`QA ${mp4}:`);
  console.log(`  video:  ${v?.width}x${v?.height} @ ${v?.r_frame_rate} (${v?.codec_name}, ${v?.pix_fmt}, color=${v?.color_space || 'unspecified'}) dur=${vd.toFixed(2)}s`);
  if (v?.color_space !== 'bt709') bad.push('colour space is not BT.709');
  if (a) {
    console.log(`  audio:  ${a.codec_name} ${a.sample_rate}Hz ${a.channels}ch dur=${ad.toFixed(2)}s (A/V drift=${Math.abs(vd - ad).toFixed(3)}s)`);
    if (Math.abs(vd - ad) > 0.1) bad.push('picture and sound differ in length');
  } else bad.push('no sound');
  // The whole film once, small: loudness, long black, a picture that stands still to the px
  const r = spawnSync(ff, ['-hide_banner', '-nostats', '-i', mp4, '-vf', 'scale=480:270:flags=neighbor,blackdetect=d=2.5:pic_th=0.995:pix_th=0.03,freezedetect=n=-70dB:d=8',
    ...(a ? ['-af', 'ebur128=peak=true'] : []), '-f', 'null', '-'], { encoding: 'utf8', maxBuffer: 1 << 28 }), log = r.stderr;
  const all = (/** @type {RegExp} */ re) => [...log.matchAll(re)].map((m) => m.slice(1).map(Number)), sum = log.slice(log.lastIndexOf('Summary:'));
  const at = (/** @type {number} */ t) => `${Math.floor(t / 60)}:${(t % 60).toFixed(1).padStart(4, '0')}`;
  if (a) {
    const [lufs, range, peak] = [/I:\s+(-?[\d.]+) LUFS/, /LRA:\s+(-?[\d.]+) LU/, /Peak:\s+(-?[\d.]+) dBFS/].map((re) => Number(sum.match(re)?.[1] ?? NaN));
    console.log(`  sound:  ${lufs} LUFS, range ${range} LU, true peak ${peak} dBFS`);
    if (!(Math.abs(lufs + 18) <= 1.5)) bad.push(`loudness ${lufs} LUFS, expected -18`);
    if (!(peak <= -1)) bad.push(`true peak ${peak} dBFS, at most -1`);
  }
  const black = all(/black_start:([\d.]+) black_end:[\d.]+ black_duration:([\d.]+)/g), still = all(/freeze_start: ([\d.]+)[\s\S]*?freeze_duration: ([\d.]+)/g);
  for (const [t, d] of black) console.log(`  black:  ${at(t)} for ${d.toFixed(1)} s`);
  for (const [t, d] of still) console.log(`  still:  ${at(t)} for ${d.toFixed(1)} s`);
  if (black.length) bad.push(`${black.length} black stretch(es) over 2.5 s`);
  if (still.length) bad.push(`${still.length} stretch(es) over 8 s in which nothing moves`);
  if (outJpg) {
    fs.mkdirSync(path.dirname(path.resolve(outJpg)), { recursive: true });
    const n = 16, seek = Array.from({ length: n }, (_, i) => ['-ss', (((i + 0.5) / n) * vd).toFixed(2), '-i', mp4]).flat();
    const tiles = Array.from({ length: n }, (_, i) => `[${i}:v]trim=end_frame=1,setpts=PTS-STARTPTS,scale=480:270:flags=area[t${i}]`).join(';');
    execFileSync(ff, ['-loglevel', 'error', '-y', ...seek, '-filter_complex',
      `${tiles};${Array.from({ length: n }, (_, i) => `[t${i}]`).join('')}concat=n=${n}:v=1:a=0,tile=4x4:padding=4:margin=4:color=0x0b0f17[o]`,
      '-map', '[o]', '-frames:v', '1', '-q:v', '2', outJpg], { stdio: 'inherit' });
    console.log(`  sheet:  ${outJpg}`);
  }
  if (bad.length) throw new Error(bad.join('; '));
}

async function main() {
  const opt = parseArgs(process.argv.slice(2));
  if (opt.qa) { qaVideo(opt.qa, opt.out); return; }
  if (!opt.target || !opt.out) throw new Error('usage: contact_sheet.mjs videos/<slug> --out sheet.jpg [--chapter N|all] [--frames N] (see the head of this file)');
  const dir = path.resolve(MYSTERY_ROOT, opt.target), { list, from } = chaptersOf(dir, opt.seconds), each = opt.chapter === 'all';
  const picked = !opt.chapter || each ? list : list.filter((/** @type {any} */ c) => c.n === Number(opt.chapter));
  if (!picked.length) throw new Error(`no chapter ${opt.chapter}: film.json has 1 to ${list.length}`);
  const single = each || picked.length === 1, total = Math.max(picked.length, opt.frames || 12);
  console.log(`contact-sheet: chapter lengths from ${from}`);

  /** @type {{ raw: Buffer, zoom: any } | null} */ let got = null;
  const server = await startPageServer((raw, zoom) => { got = { raw, zoom }; });
  /** @type {any} */ let page;
  /** @type {{ img: Uint8Array, label: string }[]} */ let cells = [];
  try {
    ({ page } = await openBrowser(opt));
    for (const [i, ch] of picked.entries()) {
      await gotoPx(page, pageUrl(server.base, ch.page, { paused: 1, duration: +ch.seconds.toFixed(3) }, ch.extra), { timeout: 600000 });
      const shots = await page.eval('(window.__demo?.shots ?? []).map(({ t0, t1, u0, u1 }) => ({ t0, t1, u0, u1 }))', { timeout: 600000 });
      const n = opt.frames && single ? opt.frames : single ? Math.max(12, shots.length) : Math.floor(((i + 1) * total) / picked.length) - Math.floor((i * total) / picked.length);
      const at = opt.at.length ? opt.at.map((t) => ({ shot: 0, t })) : moments(shots, ch.seconds, n);
      await page.eval('window.__px.app.renderer.captureShake = true, 0');
      let tick = 0;
      for (const { shot, t } of [...at].sort((a, b) => a.t - b.t)) {
        const to = Math.round(Math.min(t, ch.seconds) * 60);
        got = null;
        await page.eval(`(async () => {
          const px = window.__px, s = (window.__sender ??= ${FRAME_SENDER}), n = ${to - tick};
          ${tick ? 'if (n > 0) px.step(n);' : `await px.time(${to / 60});`}
          await s.post(s.grab(px.app.renderer));
        })()`, { timeout: 600000 });
        tick = Math.max(to, 1);
        const shown = /** @type {any} */ (got), p = ch.t.length ? ch.p0 + ch.t.filter((/** @type {number} */ v) => v <= t).length - 1 : 0;
        const z = shown.zoom?.zoom > 1 ? ` z${shown.zoom.zoom}` : '';
        cells.push({ img: toCell(shown.raw, shown.zoom, opt.cell), label: `${ch.id}${shot ? ` shot ${shot}/${shots.length || 1}` : ''} ${t.toFixed(1)}s${p ? ` p${p}` : ''}${z}` });
      }
      console.log(`  ${ch.id}: ${ch.seconds.toFixed(0)} s, ${shots.length} shots, ${at.length} frames`);
      if (each) { writeSheet(cells, opt.cell, opt.cols, opt.out.replace(/(\.\w+)?$/, `_ch${String(ch.n).padStart(2, '0')}$1`)); cells = []; }
    }
    if (!each) writeSheet(cells, opt.cell, opt.cols, opt.out);
  } finally {
    if (page) await page.close().catch(() => {});
    server.close();
  }
}

main().catch((err) => {
  console.error(`contact-sheet: ERROR ${err.message || err}`);
  process.exitCode = 1;
  setTimeout(() => process.exit(1), 3000).unref();
});
