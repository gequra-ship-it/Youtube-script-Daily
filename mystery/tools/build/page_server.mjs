// @ts-check
// Loopback server for the page tools: serves mystery/ and takes raw frames back (POST /_px_frame, RGBA bytes, the shot's
// zoom in the x-zoom header). Used by capture_pixelcore.mjs and contact_sheet.mjs.

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const MYSTERY_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');

const MIME = /** @type {Record<string, string>} */ ({
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.css': 'text/css; charset=utf-8', '.png': 'image/png', '.svg': 'image/svg+xml',
  '.wav': 'audio/wav', '.mp4': 'video/mp4',
});

/**
 * In the page: grab(renderer) copies the frame shown now with its zoom; post(it) resolves when the tool is done with it. A worker sends them,
 * one after another: a request takes 20 to 30 ms, in which the page draws the next frame.
 */
export const FRAME_SENDER = `(() => {
  const worker = new Worker(URL.createObjectURL(new Blob([\`
    let last = Promise.resolve();
    onmessage = ({ data: { n, body, zoom, url } }) => {
      last = last.then(async () => {
        const res = await fetch(url, { method: 'POST', body, headers: { 'x-zoom': zoom } });
        postMessage({ n, error: res.ok ? '' : 'frame refused: ' + await res.text() });
      }).catch((e) => postMessage({ n, error: 'frame not sent: ' + e.message }));
    };
  \`])));
  const waiting = new Map(), url = new URL('/_px_frame', location.href).href;
  let n = 0;
  worker.onmessage = ({ data }) => { const [ok, no] = waiting.get(data.n); waiting.delete(data.n); if (data.error) no(new Error(data.error)); else ok(); };
  return {
    grab: (r) => ({ body: new Uint8Array(r.capture('final').data), zoom: JSON.stringify(window.__shotZoom ?? null) }),
    post: ({ body, zoom }) => new Promise((ok, no) => { waiting.set(++n, [ok, no]); worker.postMessage({ n, body, zoom, url }, [body.buffer]); }),
  };
})()`;

/**
 * @param {(frame: Buffer, zoom: any) => Promise<void> | void} onFrame the page is answered when this resolves
 * @returns {Promise<{ base: string, close: () => void }>}
 */
export function startPageServer(onFrame) {
  const root = MYSTERY_ROOT + path.sep;
  const server = http.createServer(async (req, res) => {
    try {
      if (req.method === 'POST' && req.url === '/_px_frame') {
        /** @type {Buffer[]} */ const parts = [];
        for await (const c of req) parts.push(c);
        await onFrame(Buffer.concat(parts), JSON.parse(String(req.headers['x-zoom'] ?? 'null')));
        res.writeHead(200).end('ok');
        return;
      }
      let file = path.resolve(root, decodeURIComponent((req.url || '/').split('?')[0]).replace(/^\/+/, ''));
      if (!(file + path.sep).startsWith(root) || !fs.existsSync(file)) { res.writeHead(404).end(); return; }
      if (fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
      res.writeHead(200, { 'Content-Type': MIME[path.extname(file).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-store' });
      fs.createReadStream(file).on('error', () => res.destroy()).pipe(res);
    } catch (e) {
      if (!res.headersSent) res.writeHead(500);
      res.end(String(/** @type {any} */ (e)?.message ?? e));
    }
  });
  return new Promise((resolve, reject) => {
    server.on('error', reject);
    server.listen(0, '127.0.0.1', () => {
      const a = /** @type {import('node:net').AddressInfo} */ (server.address());
      resolve({ base: `http://127.0.0.1:${a.port}`, close: () => { server.close(); server.closeAllConnections?.(); } });
    });
  });
}

/** URL of a page of the repo with its parameters. @param {string} base @param {string} file @param {Record<string, string | number>} params @param {string} [extra] "k=v&…" */
export function pageUrl(base, file, params, extra = '') {
  const qs = new URLSearchParams(Object.entries(params).map(([k, v]) => [k, String(v)]));
  for (const [k, v] of new URLSearchParams(extra)) qs.set(k, v);
  return `${base}/${path.relative(MYSTERY_ROOT, path.resolve(MYSTERY_ROOT, file)).split(path.sep).join('/')}?${qs}`;
}
