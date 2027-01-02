// @ts-check
// Where the large files go (the same rule as tools/store.py, which also knows where films go): the work drive when it can be written, else the repo folder.
import fs from 'node:fs';
import path from 'node:path';
import { MYSTERY_ROOT } from './page_server.mjs';

const WORK = 'D:\\Mystery-Work';

function base(/** @type {string} */ env, /** @type {string} */ name) {
  const given = (process.env[env] ?? '').trim(), folder = path.join(WORK, name);
  if (given) return given;
  if (process.platform !== 'win32' || !fs.existsSync('D:\\')) return '';
  try { fs.mkdirSync(folder, { recursive: true }); return folder; } catch { return ''; }
}

/** @param {string} slug */
export function cacheDir(slug) { const b = base('MYSTERY_CACHE', 'cache'); return b ? path.join(b, slug) : path.join(MYSTERY_ROOT, 'videos', slug, '.cache'); }

/** Browser profiles and other scratch go beside the caches, not to the system's temp folder on C:. */
export function useTmp() {
  const b = base('MYSTERY_CACHE', 'cache');
  if (!b) return;
  const dir = path.resolve(b, '_tmp');
  fs.mkdirSync(dir, { recursive: true });
  for (const k of ['TEMP', 'TMP', 'TMPDIR']) process.env[k] = dir;
}
