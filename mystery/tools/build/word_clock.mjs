// @ts-check
// When the words of every `says` of a chapter are spoken: the value of &says=<n>:<from>:<to>,... (pixelcore/sets/says.js), from the words in timing.json.
// And when the narrator names something that stands there, for the pictures no row speaks of: &names=<second>:<word>,...
// usage: node tools/build/word_clock.mjs <scene.js> <timing.json>     prints {"1": { says, names, lost: [what is not in the script] }, ...}
// timing.json (render.py): chapters[i].words = [[[word, from, to], ...] for each paragraph of the chapter], seconds of the chapter

import fs from 'node:fs';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { namesOf } from '../../pixelcore/sets/says.js';

/** as says.js compares words @param {string} w */
const norm = (w) => w.toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/[^a-z0-9']/g, '').replace(/^'+|'+$/g, '');

/** @param {any[]} facts the list `says` as the chapter has it @param {[string, number, number][][]} words of the chapter's paragraphs @param {number} first its first paragraph */
export function saysOf(facts, words, first) {
  const out = /** @type {string[]} */ ([]), lost = /** @type {string[]} */ ([]);
  facts.forEach((q, n) => {
    if (!q.words) return;
    const p = Math.floor(q.p), all = words[p - first] ?? [], key = all.map(([w]) => norm(w)), want = String(q.words).split(/\s+/).map(norm).filter(Boolean);
    const i = want.length ? key.findIndex((_, k) => want.every((w, j) => key[k + j] === w)) : -1;
    if (i < 0) lost.push(`says p${q.p} "${q.words}": these words are not in paragraph ${p}`);
    else out.push(`${n}:${all[i][1]}:${all[i + want.length - 1][2]}`);
  });
  return { says: out.join(','), lost };
}

/** the same for a whole film, from its files @param {string} scene @param {any} timing */
export function saysOfFilm(scene, timing) {
  const r = spawnSync(process.execPath, [fileURLToPath(new URL('./chapter_keys.mjs', import.meta.url)), '--about', scene], { encoding: 'utf8' }), about = JSON.parse(r.stdout || '{}');
  return Object.fromEntries(timing.chapters.map((/** @type {any} */ c, /** @type {number} */ i) => [i + 1, c.words ? { ...saysOf(about[i + 1]?.says ?? [], c.words, c.paras[0]), names: namesOf(about[i + 1]?.cast ?? {}, c.words) } : { says: '', names: '', lost: [] }]));
}

if (process.argv[1] && fileURLToPath(import.meta.url) === fs.realpathSync(process.argv[1])) console.log(JSON.stringify(saysOfFilm(process.argv[2], JSON.parse(fs.readFileSync(process.argv[3], 'utf8')))));
