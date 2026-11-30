# usage: python3 tools/fix/armfix.py <slug>... [--report]        (no slug = every videos/<slug>)
# (2026-11-01 miya) A person's arm raised above the shoulder must curve like the frog's: the ELBOW bulges OUTWARD (away from the body), the forearm folds up and in, so two raised arms
# make a "(O)" / "ヽOﾉ" shape, never an inward ")O(" (miya 2026-11-01 correction). Needs the -l/-r pair of the figure to know which way is outward. Frog arms already do this (frog_rig.arm_bend_pass); this is the same rule for the
# people drawn with tools/body.py (mv-limb-<name>-1 / -2 groups).
# One-shape arm (mv-limb-<n>-1 only): when the wrist is above the shoulder and the arm bulges to the wrong side of the shoulder->wrist line, the whole arm (sleeve, cuff, hand) is
# mirrored across that line (the bulge flips, the hand follows the mirrored tangent). Two-link arm (mv-limb-<n>-1 with mv-limb-<n>-2 inside): the forearm link (content only, it keeps its
# pivot) is mirrored across the upper-arm line through the elbow, so the forearm folds to the other side. Idempotent: after the fix the test passes and nothing more happens.
# --report prints the arms that would change and writes nothing. Exit code 1 in --check mode when any arm is still wrong (used by final_check).
import os as _o, sys as _s; _T = _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); _s.path[:0] = [_T] + [_T + '/' + _d for _d in ('build', 'check', 'fix', 'preview', 'writing')]   # tools root (libraries) + sibling folders, 2026-11-14 layout
import os, re, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import REPO, chrome
from playwright.sync_api import sync_playwright

JS = r'''
() => {
 const svg = document.querySelector('svg'); const out = [];
 const num = s => (s || '').trim().split(/[ ,]+/).map(Number);
 const toFrame = (g, el, x, y) => { const M = g.parentNode.getCTM().inverse().multiply(el.getCTM()); const q = new DOMPoint(x, y).matrixTransform(M); return [q.x, q.y]; };
 const idOf = g => g.id || [...g.classList].find(c => /^mv-limb-/.test(c)) || '';
 svg.querySelectorAll('g[id^="mv-limb-"], g[class*="mv-limb-"]').forEach(g => {
   const gid = idOf(g); if (!/^mv-limb-.*-1$/.test(gid)) return;
   const S = num(g.getAttribute('data-pivot')); if (S.length !== 2 || S.some(isNaN)) return;
   const g2 = [...g.children].find(c => c.tagName === 'g' && /^mv-limb-/.test(idOf(c)));
   let W = null, E = null, mean = null, two = false;
   const lastCircle = el => { const c = [...el.querySelectorAll('circle')]; return c.length ? c[c.length - 1] : null; };
   if (g2) { const e = num(g2.getAttribute('data-pivot')); if (e.length !== 2 || e.some(isNaN)) return; E = e; two = true;
     const c = lastCircle(g2); if (!c) return; W = toFrame(g, c, +c.getAttribute('cx'), +c.getAttribute('cy'));
     mean = E; }
   else { const c = lastCircle(g); W = c ? toFrame(g, c, +c.getAttribute('cx'), +c.getAttribute('cy')) : null;
     const p = g.querySelector('path'); if (!p) return;
     // the true wrist = middle of the round end cap of the silhouette (the hand circle sits a little beyond it along the tangent)
     const m = (p.getAttribute('d') || '').match(/L\s*(-?[\d.]+),(-?[\d.]+)\s+A\s*[\d.]+,[\d.]+\s+0\s+0\s+0\s+(-?[\d.]+),(-?[\d.]+)/);
     if (m) W = toFrame(g, p, (+m[1] + +m[3]) / 2, (+m[2] + +m[4]) / 2); if (!W) return; const L = p.getTotalLength(); let sx = 0, sy = 0, n = 0;
     const ch = [W[0] - S[0], W[1] - S[1]], cl = Math.hypot(ch[0], ch[1]) || 1; let best = null, bd = -1;
     for (let i = 0; i <= 80; i++) { const q = p.getPointAtLength(L * i / 80), f = toFrame(g, p, q.x, q.y); sx += f[0]; sy += f[1]; n++;
       const dv = Math.abs(((f[0] - S[0]) * ch[1] - (f[1] - S[1]) * ch[0]) / cl); if (dv > bd) { bd = dv; best = f; } }
     mean = best || [sx / n, sy / n]; }
   // local sharpness of the outline in the middle of the arm (the round caps at the shoulder and the hand are skipped): the largest direction change over a window of ~5 % of the outline
   let kinkA = 0, elbow = null; if (!two) { const p2 = g.querySelector('path'); if (p2) { const Lp = p2.getTotalLength(), N = 160, Q = [];
     for (let i = 0; i < N; i++) { const q = p2.getPointAtLength(Lp * i / N); Q.push(toFrame(g, p2, q.x, q.y)); }
     const ch2 = [W[0] - S[0], W[1] - S[1]], cl2 = Math.hypot(ch2[0], ch2[1]) || 1, k = 4; let bp = 0, ip = null, bn = 0, inn = null;
     for (let i = 0; i < N; i++) { const a = Q[(i - k + N) % N], b = Q[i], c = Q[(i + k) % N]; const pr = ((b[0] - S[0]) * ch2[0] + (b[1] - S[1]) * ch2[1]) / (cl2 * cl2);
       if (pr < 0.15 || pr > 0.85) continue; const v1 = [b[0] - a[0], b[1] - a[1]], v2 = [c[0] - b[0], c[1] - b[1]];
       const an = Math.atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1]) * 180 / Math.PI;
       if (an > bp) { bp = an; ip = i; } if (-an > bn) { bn = -an; inn = i; } }
     kinkA = Math.max(bp, bn);
     if (ip !== null && inn !== null) elbow = [(Q[ip][0] + Q[inn][0]) / 2, (Q[ip][1] + Q[inn][1]) / 2]; else if (ip !== null) elbow = Q[ip]; else if (inn !== null) elbow = Q[inn]; } }
   // body centre of a lone arm: the nearest ancestor that holds drawn shapes which are not arms (torso, head ...), centre x of their union box, in the arm's parent frame
   let fx = null; for (let A = g.parentNode; A && A !== svg && fx === null; A = A.parentNode) {
     const ks = [...A.children].filter(k => k !== g && !k.matches('defs,style,title,desc') && !(k.matches('[class*="mv-limb-"],[id^="mv-limb-"]') || k.querySelector('[class*="mv-limb-"],[id^="mv-limb-"]')));
     let x0 = 1e9, x1 = -1e9; ks.forEach(k => { try { const b = k.getBBox(); if (!(b.width + b.height)) return; const M = g.parentNode.getCTM().inverse().multiply(k.getCTM());
       [[b.x, b.y], [b.x + b.width, b.y + b.height]].forEach(([x, y]) => { const q = new DOMPoint(x, y).matrixTransform(M); x0 = Math.min(x0, q.x); x1 = Math.max(x1, q.x); }); } catch (e) {} });
     if (x1 > x0) fx = (x0 + x1) / 2; }
   out.push({id: gid, S, W, E, mean, two, fx, kinkA, elbow, done: g.getAttribute('data-armfixed') === '1'});
 });
 return out;
}
'''


def wrong_side(S, W, B, ox):
    """True when the bulge point B (the elbow side of the arm) lies on the INNER side of the shoulder->wrist line for an arm whose wrist is above the shoulder.
    ox = +1 / -1: the outward direction on screen (away from the body centre line). Frog rule: raised arms bend OUTWARD ("(O)"), never inward ")O(" (screen y grows downward)."""
    cx, cy = W[0] - S[0], W[1] - S[1]; L = math.hypot(cx, cy)
    if L < 1 or (S[1] - W[1]) < 0.2 * L: return False           # not raised above the shoulder
    nx, ny = -cy / L, cx / L                                      # unit normal
    if nx * ox < 0: nx, ny = -nx, -ny                             # make it point OUTWARD (away from the body)
    if nx * ox < 0.35: return False                               # chord nearly horizontal: out/in is ambiguous, leave it
    mx, my = (S[0] + W[0]) / 2, (S[1] + W[1]) / 2
    side = (B[0] - mx) * nx + (B[1] - my) * ny                    # > 0 = bulge outward, < 0 = inward (wrong)
    return side < -4


def centres(arms):
    """body centre x for every arm id: the mean shoulder x of the -l / -r pair of one figure (None when the figure has only one arm)"""
    g = {}
    for a in arms:
        m = re.match(r'^(mv-limb-.*)-(l|r)-1$', a['id'])
        if m: g.setdefault(m.group(1), {})[m.group(2)] = a['S'][0]
    out = {}
    for a in arms:
        m = re.match(r'^(mv-limb-.*)-(l|r)-1$', a['id'])
        d = g.get(m.group(1)) if m else None
        if d and len(d) == 2 and abs(d['l'] - d['r']) > 4: out[a['id']] = (d['l'] + d['r']) / 2
        else: out[a['id']] = a.get('fx') if a.get('fx') is not None and abs(a['S'][0] - a['fx']) > 4 else None
    return out



TOK = re.compile(r'([MLAZCQmlazcqHVhvSsTt])|(-?\d*\.?\d+(?:e-?\d+)?)')


def abs_path(d):
    """rewrite relative m / l / h / v (and H / V) of a path as absolute M / L; None for other relative commands"""
    if not re.search(r'[mlhvHV]', d): return d
    if re.search(r'[czsqtaCZSQTA]', d): return None
    toks = re.findall(r'[MLHVZmlhvz]|-?\d*\.?\d+(?:e-?\d+)?', d); out = []; i = 0; cur = (0.0, 0.0); start = cur; c = None
    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]):
            c = toks[i]; i += 1
            if c in 'Zz': out.append('Z'); cur = start
            continue
        if c in ('M', 'L', 'm', 'l'):
            x, y = float(toks[i]), float(toks[i + 1]); i += 2
            if c in 'ml': x, y = cur[0] + x, cur[1] + y
            out.append(('M' if c in 'Mm' else 'L') + f'{x:.3f},{y:.3f}'); cur = (x, y)
            if c in 'Mm': start = cur; c = 'L'
        elif c in ('H', 'h'):
            x = float(toks[i]); i += 1; x = cur[0] + x if c == 'h' else x; out.append(f'L{x:.3f},{cur[1]:.3f}'); cur = (x, cur[1])
        elif c in ('V', 'v'):
            y = float(toks[i]); i += 1; y = cur[1] + y if c == 'v' else y; out.append(f'L{cur[0]:.3f},{y:.3f}'); cur = (cur[0], y)
        else: return None
    return ' '.join(out)


def map_path(d, f):
    """apply the point map f to an absolute M/L/A/C/Q path (A: only the end point); None when the path uses commands this cannot map"""
    d = abs_path(d)
    if d is None: return None
    out = []; cmd = None; buf = []
    need = {'M': 2, 'L': 2, 'A': 7, 'C': 6, 'Q': 4, 'Z': 0}
    def flush():
        nonlocal buf
        if cmd is None or (not buf and cmd != 'Z'): return
        if cmd == 'A': x, y = f(buf[5], buf[6]); out.append(f'A{buf[0]:.2f},{buf[1]:.2f} {buf[2]:g} {int(buf[3])} {int(buf[4])} {x:.2f},{y:.2f}')
        elif cmd in 'MLCQ':
            pts = [f(buf[i], buf[i + 1]) for i in range(0, len(buf), 2)]
            out.append(cmd + ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts))
        elif cmd == 'Z': out.append('Z')
        buf = []
    for m in TOK.finditer(d):
        if m.group(1):
            c = m.group(1)
            if c not in need: return None
            flush(); cmd = c; buf = []
            if c == 'Z': flush(); cmd = None
        else:
            if cmd is None: return None
            buf.append(float(m.group(2)))
            if len(buf) == need[cmd]: flush(); cmd = cmd if cmd != 'M' else 'L'; buf = []
    flush(); return ' '.join(out)


class _Held:   # a held group: .group(n) like a regex match, whole text in group(0)
    def __init__(self, m, txt): self.m, self.txt = m, txt
    def group(self, n): return self.txt if n == 0 else self.m.group(n)


def map_elements(inner, f):
    """apply f to every drawn element inside an arm group's inner text; None when something cannot be mapped"""
    bad = []
    def num(s, k):
        m = re.search(r'\b%s="(-?[\d.]+)"' % k, s); return float(m.group(1)) if m else None
    def rep_attr(s, k, v): return re.sub(r'\b%s="[^"]*"' % k, f'{k}="{v:.2f}"', s, count=1)
    def one(m):
        s = m.group(0); tag = m.group(1)
        if tag == 'path':
            d = re.search(r'\bd="([^"]*)"', s)
            nd = map_path(d.group(1), f) if d else None
            if nd is None: bad.append(1); return s
            return s[:d.start(1)] + nd + s[d.end(1):]
        if tag in ('circle', 'ellipse'):
            x, y = num(s, 'cx'), num(s, 'cy')
            if x is None or y is None: bad.append(1); return s
            x, y = f(x, y); return rep_attr(rep_attr(s, 'cx', x), 'cy', y)
        if tag == 'line':
            v = [num(s, k) for k in ('x1', 'y1', 'x2', 'y2')]
            if None in v: bad.append(1); return s
            (a, b), (c, d2) = f(v[0], v[1]), f(v[2], v[3])
            for k, val in zip(('x1', 'y1', 'x2', 'y2'), (a, b, c, d2)): s = rep_attr(s, k, val)
            return s
        if tag == 'rect':
            v = [num(s, k) for k in ('x', 'y', 'width', 'height')]
            if None in v: bad.append(1); return s
            x, y, w_, h_ = v; pts = [f(x, y), f(x + w_, y), f(x + w_, y + h_), f(x, y + h_)]
            rest = re.sub(r'\s(?:x|y|width|height|rx|ry)="[^"]*"', '', s[len('<rect'):]).rstrip('/>').rstrip()
            return '<path d="M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + 'Z"' + rest + '/>'
        if tag in ('polygon', 'polyline'):
            m2 = re.search(r'\bpoints="([^"]*)"', s)
            if not m2: bad.append(1); return s
            nums = [float(z) for z in re.findall(r'-?\d*\.?\d+', m2.group(1))]
            if len(nums) % 2: bad.append(1); return s
            pts = [f(nums[i], nums[i + 1]) for i in range(0, len(nums), 2)]
            return s[:m2.start(1)] + ' '.join(f'{a:.2f},{b:.2f}' for a, b in pts) + s[m2.end(1):]
        bad.append(1); return s
    # held items / hand parts drawn in a <g transform="translate(x y) rotate(a)"> (flag, pencil, tool): rigid, moved with f and turned with the local tangent
    held = []; plain = []
    def balanced(txt, start_rx, store, tag):
        res = []; pos = 0
        while True:
            m = start_rx.search(txt, pos)
            if not m: break
            depth = 1; k = None
            for mm in re.finditer(r'<g\b[^>]*>|</g>', txt[m.end():]):
                tok = mm.group(0)
                if tok == '</g>': depth -= 1
                elif not tok.rstrip().endswith('/>'): depth += 1
                if depth == 0: k = m.end() + mm.end(); break
            if k is None: break
            store.append(_Held(m, txt[m.start():k])); res.append(txt[pos:m.start()] + f'@@{tag}{len(store) - 1}@@'); pos = k
        return ''.join(res) + txt[pos:]
    held_rx = re.compile(r'<g((?: id="[^"]*")?) transform="translate\((-?[\d.]+)[ ,](-?[\d.]+)\)(?: rotate\((-?[\d.]+)\))?(?: scale\(([-\d.]+)\))?( translate\(-?[\d.]+[ ,]-?[\d.]+\))?">')
    plain_rx = re.compile(r'<g(?: id="[^"]*")?>')
    inner2 = balanced(inner, held_rx, held, 'H')
    inner2 = balanced(inner2, plain_rx, plain, 'P')   # a plain group (glove, mitten, pencil): moved rigidly about its first round shape
    out = re.sub(r'<(path|circle|ellipse|line|rect|polygon|polyline)\b[^>]*?/?>', one, inner2)
    if '<g' in re.sub(r'^\s*<g transform="matrix\([^"]*\)">', '', inner2): bad.append(1)   # other nested groups
    for i, m in enumerate(held):
        x0, y0 = float(m.group(2)), float(m.group(3)); x, y = f(x0, y0); r = float(m.group(4) or 0) + (f.rot(x0, y0) if hasattr(f, 'rot') else 0)
        sc = (f' scale({m.group(5)})' if m.group(5) else '') + (m.group(6) or '')
        body = m.group(0); body = re.sub(r'^<g((?: id="[^"]*")?) transform="[^"]*">', lambda mm: f'<g{mm.group(1)} transform="translate({x:.2f} {y:.2f}) rotate({r:.2f}){sc}">', body)
        out = out.replace(f'@@H{i}@@', body)
    for i, m in enumerate(plain):
        c = re.search(r'<(?:circle|ellipse)\b[^>]*?\bcx="(-?[\d.]+)"[^>]*?\bcy="(-?[\d.]+)"', m.group(0))
        if not c: c = re.search(r'\bd="M\s*(-?[\d.]+)[ ,]\s*(-?[\d.]+)', m.group(0))
        if not c: bad.append(1); continue
        ax, ay = float(c.group(1)), float(c.group(2)); x, y = f(ax, ay); r = f.rot(ax, ay) if hasattr(f, 'rot') else 0
        out = out.replace(f'@@P{i}@@', re.sub(r'^<g((?: id="[^"]*")?)>', lambda mm: f'<g{mm.group(1)} transform="translate({x:.2f} {y:.2f}) rotate({r:.2f}) translate({-ax:.2f} {-ay:.2f})">', m.group(0)))
    return None if bad else out


def bake_mirror(inner):
    """an arm mirrored by an earlier armfix run keeps <g transform="matrix(..)">..</g> as its whole content: bake the matrix into the coordinates"""
    m = re.match(r'^(\s*)<g transform="matrix\(([-\d. ]+)\)">(.*)</g>(\s*)$', inner, re.S)
    if not m: return inner
    a, b, c, d, e, f0 = map(float, m.group(2).split())
    r = map_elements(m.group(3), lambda x, y: (a * x + c * y + e, b * x + d * y + f0))
    return inner if r is None else r


def make_map(S, Wr, ox, side, L, mirror, target=0.08):
    """point map for one raised arm: optional reflection across S->W, then a smooth outward bump (peak A) so the mean bulge reaches target*L; rotate the part beyond the wrist with the end tangent"""
    cx, cy = Wr[0] - S[0], Wr[1] - S[1]; ux, uy = cx / L, cy / L; nx, ny = -uy, ux
    if nx * ox < 0: nx, ny = -nx, -ny
    s0 = -side if mirror else side
    A = max(0.0, (target * L - s0 * L) / 0.64) if s0 < 0.05 else 0.0
    phi = math.atan2(-(A * math.pi / L), 1.0) if A else 0.0         # end tangent turns toward -n
    # rotation (about W) taking u to the turned tangent, expressed in screen coordinates
    v = (ux - nx * A * math.pi / L, uy - ny * A * math.pi / L); vl = math.hypot(*v); v = (v[0] / vl, v[1] / vl)
    ang = math.atan2(ux * v[1] - uy * v[0], ux * v[0] + uy * v[1]); ca, sa = math.cos(ang), math.sin(ang)
    def f(x, y):
        if mirror:
            dx, dy = x - S[0], y - S[1]; pr = dx * ux + dy * uy; pn = dx * nx + dy * ny
            x, y = S[0] + pr * ux - pn * nx, S[1] + pr * uy - pn * ny
        if not A: return x, y
        s = ((x - S[0]) * ux + (y - S[1]) * uy) / L
        if s <= 0: return x, y
        if s < 1:
            dl = A * math.sin(math.pi * s); return x + nx * dl, y + ny * dl
        dx, dy = x - Wr[0], y - Wr[1]; return Wr[0] + ca * dx - sa * dy, Wr[1] + sa * dx + ca * dy
    def rot(x, y):
        s = ((x - S[0]) * ux + (y - S[1]) * uy) / L
        if not A or s <= 0: return 0.0
        if s >= 1: return math.degrees(ang)
        v2 = (ux + nx * A * math.pi / L * math.cos(math.pi * s), uy + ny * A * math.pi / L * math.cos(math.pi * s))
        return math.degrees(math.atan2(ux * v2[1] - uy * v2[0], ux * v2[0] + uy * v2[1]))
    f.rot = rot
    return f, A


def kink(S, E, Wr):
    """turn angle (degrees) of the centre line S->E->W at the elbow estimate E; a smooth outward arc of 0.09 length is about 20, a sharp elbow 40 and more"""
    v1 = (E[0] - S[0], E[1] - S[1]); v2 = (Wr[0] - E[0], Wr[1] - E[1])
    return math.degrees(math.atan2(abs(v1[0] * v2[1] - v1[1] * v2[0]), v1[0] * v2[0] + v1[1] * v2[1]))


KINK = 14.0      # a one-shape arm whose outline turns more than this degrees within ~5 % of its length (a sharp elbow) is redrawn as a smooth arc (frog arm / miya's "1번")


def make_bend(S, E, Wr, ox, L, target=0.09, down=False, centred=False):
    """bend map for a one-shape arm with a sharp or inward elbow: the old centre line is the polyline S->E->W (E = the farthest outline point, pulled to the middle of the arm), the new one a smooth
    arc that bulges OUTWARD by target*L; every outline point keeps its arc position and its side offset, the part beyond the wrist turns with the end tangent."""
    cx, cy = Wr[0] - S[0], Wr[1] - S[1]; ux, uy = cx / L, cy / L; nx, ny = -uy, ux
    if down:
        if ny < 0: nx, ny = -nx, -ny                                   # a nearly horizontal arm: the elbow stays low
    elif nx * ox < 0: nx, ny = -nx, -ny
    mx, my = (S[0] + Wr[0]) / 2, (S[1] + Wr[1]) / 2
    dev = (E[0] - mx) * nx + (E[1] - my) * ny
    E2 = tuple(E) if centred else (E[0] - nx * math.copysign(0.04 * L, dev), E[1] - ny * math.copysign(0.04 * L, dev))   # outline -> centre line
    C0 = (2 * E2[0] - (S[0] + Wr[0]) / 2, 2 * E2[1] - (S[1] + Wr[1]) / 2)           # the old centre line: a smooth curve through S, E, W (a polyline would keep the sharp corner)
    pts = []
    for i in range(49):
        t = i / 48; a_, b_, c_ = (1 - t) ** 2, 2 * t * (1 - t), t * t
        pts.append((a_ * S[0] + b_ * C0[0] + c_ * Wr[0], a_ * S[1] + b_ * C0[1] + c_ * Wr[1]))
    seg = [(pts[i], pts[i + 1], max(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]), 1e-6)) for i in range(48)]
    T = sum(sg[2] for sg in seg)
    C = (mx + nx * 2 * target * L, my + ny * 2 * target * L)
    N = 80; bz = []
    for i in range(N + 1):
        t = i / N; a, b, c = (1 - t) ** 2, 2 * t * (1 - t), t * t
        bz.append((a * S[0] + b * C[0] + c * Wr[0], a * S[1] + b * C[1] + c * Wr[1]))
    cum = [0.0]
    for i in range(N): cum.append(cum[-1] + math.hypot(bz[i + 1][0] - bz[i][0], bz[i + 1][1] - bz[i][1]))
    BL = cum[-1]
    def on_new(sig):
        sig = min(max(sig, 0.0), 1.0); d = sig * BL; k = 1
        while k < N and cum[k] < d: k += 1
        k0 = k - 1; w = (d - cum[k0]) / max(cum[k] - cum[k0], 1e-9)
        q = (bz[k0][0] + (bz[k][0] - bz[k0][0]) * w, bz[k0][1] + (bz[k][1] - bz[k0][1]) * w)
        tx, ty = bz[k][0] - bz[k0][0], bz[k][1] - bz[k0][1]; tl = math.hypot(tx, ty) or 1
        return q, (tx / tl, ty / tl)
    def locate(x, y):
        best = None; acc = 0.0
        for (a, b, l) in seg:
            dx, dy = b[0] - a[0], b[1] - a[1]; u = ((x - a[0]) * dx + (y - a[1]) * dy) / (l * l) if l > 0 else 0.0
            raw = u; u = min(max(u, 0.0), 1.0); px, py = a[0] + dx * u, a[1] + dy * u; dist = math.hypot(x - px, y - py)
            sd = ((x - px) * (-dy / l) + (y - py) * (dx / l)) if l > 0 else 0.0
            if best is None or dist < best[0] - 1e-6: best = (dist, (acc + u * l) / T, sd, raw, (dx / l, dy / l) if l else (ux, uy))
            acc += l
        return best
    q_end, t_end = on_new(1.0); lastd = seg[-1]; od = ((lastd[1][0] - lastd[0][0]) / lastd[2], (lastd[1][1] - lastd[0][1]) / lastd[2])
    rot_end = math.atan2(od[0] * t_end[1] - od[1] * t_end[0], od[0] * t_end[0] + od[1] * t_end[1]); ca, sa = math.cos(rot_end), math.sin(rot_end)
    def f(x, y):
        dist, sig, sd, raw, dirv = locate(x, y)
        if (x - S[0]) * ux + (y - S[1]) * uy <= 0 and sig <= 0.0001: return x, y
        if sig >= 0.9999 and raw > 1.0:                           # beyond the wrist: rigid turn about W
            dx, dy = x - Wr[0], y - Wr[1]; return Wr[0] + ca * dx - sa * dy, Wr[1] + sa * dx + ca * dy
        q, t = on_new(sig); return q[0] + sd * (-t[1]), q[1] + sd * t[0]
    def rot(x, y):
        dist, sig, sd, raw, dirv = locate(x, y)
        if sig >= 0.9999 and raw > 1.0: return math.degrees(rot_end)
        q, t = on_new(sig); return math.degrees(math.atan2(dirv[0] * t[1] - dirv[1] * t[0], dirv[0] * t[0] + dirv[1] * t[1]))
    f.rot = rot; f.on_new = on_new
    return f, 1.0


def new_silhouette(d0, S, Wr, f):
    """a smooth tapered silhouette along the new centre line (round caps like the old one): the outline of the old arm had its corner at the elbow, which no bend map removes.
    d0 = the old silhouette path (M, L..., A r r 0 f f, L..., A r r 0 f f, Z); None when it does not look like that"""
    caps = re.findall(r'A\s*([\d.]+)[ ,]([\d.]+)\s+(-?[\d.]+)\s+(\d)\s+(\d)\s+(-?[\d.]+)[ ,](-?[\d.]+)', d0)
    m0 = re.match(r'\s*M\s*(-?[\d.]+)[ ,]\s*(-?[\d.]+)', d0)
    if len(caps) != 2 or not m0 or not hasattr(f, 'on_new'): return None
    rw, rs = float(caps[0][0]), float(caps[1][0]); P0 = (float(m0.group(1)), float(m0.group(2)))
    ux, uy = Wr[0] - S[0], Wr[1] - S[1]; Lc = math.hypot(ux, uy) or 1.0; nl = (-uy / Lc, ux / Lc)
    dt = (P0[0] - S[0]) * nl[0] + (P0[1] - S[1]) * nl[1]
    if abs(dt) < 1e-6: return None
    s1 = 1.0 if dt > 0 else -1.0; N = 28; e1 = []; e2 = []
    for i in range(N + 1):
        sg = i / N; q, t = f.on_new(sg); n = (-t[1], t[0]); w = rs + (rw - rs) * sg
        e1.append((q[0] + s1 * w * n[0], q[1] + s1 * w * n[1])); e2.append((q[0] - s1 * w * n[0], q[1] - s1 * w * n[1]))
    # the left normal of the old chord and of the new curve point the same way (the arc is shallow), so edge 1 stays on its side
    fw, fs = caps[0][3:5], caps[1][3:5]
    out = f'M{e1[0][0]:.2f},{e1[0][1]:.2f} ' + ' '.join(f'L{x:.2f},{y:.2f}' for x, y in e1[1:])
    out += f' A{rw:.2f},{rw:.2f} 0 {fw[0]} {fw[1]} {e2[-1][0]:.2f},{e2[-1][1]:.2f} ' + ' '.join(f'L{x:.2f},{y:.2f}' for x, y in reversed(e2[:-1]))
    out += f' A{rs:.2f},{rs:.2f} 0 {fs[0]} {fs[1]} {e1[0][0]:.2f},{e1[0][1]:.2f}Z'
    return out


def refl(P, u):
    ux, uy = u; L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    a, b, c, d = 2 * ux * ux - 1, 2 * ux * uy, 2 * ux * uy, 2 * uy * uy - 1
    e = P[0] - a * P[0] - c * P[1]; f = P[1] - b * P[0] - d * P[1]
    return f'transform="matrix({a:.5f} {b:.5f} {c:.5f} {d:.5f} {e:.3f} {f:.3f})"'


def inner_span(t, gid):
    """(start, end) of the inner content of <g id=gid ...> ... </g> (balanced), or None"""
    m = re.search(r'<g\b[^>]*(?:\bid="%s"|\bclass="[^"]*\b%s\b[^"]*")[^>]*>' % (re.escape(gid), re.escape(gid)), t)
    if not m or m.group(0).rstrip().endswith('/>'): return None
    i = m.end(); depth = 1
    for mm in re.finditer(r'<g\b[^>]*>|</g>', t[i:]):
        tok = mm.group(0)
        if tok == '</g>': depth -= 1
        elif not tok.rstrip().endswith('/>'): depth += 1
        if depth == 0: return i, i + mm.start()
    return None


def arms_of(pg, svg_text, W, H):
    pg.set_viewport_size({'width': W, 'height': H}); pg.set_content('<body style="margin:0">' + svg_text + '</body>')
    return pg.evaluate(JS)


def bulge(S, Wr, B, ox):
    """outward bulge of an arm as a fraction of the shoulder->wrist length, and True when the arm hangs below the shoulder
    (None: the wrist is level with the shoulder, or the chord is nearly horizontal: out / in is ambiguous). Raised AND lowered arms bend outward like the frog's "(O)" (miya 2026-11-01)."""
    cx, cy = Wr[0] - S[0], Wr[1] - S[1]; L = math.hypot(cx, cy)
    if L < 1: return None, False
    hang = cy > 0
    if not hang and (S[1] - Wr[1]) < 0.2 * L: return None, False
    nx, ny = -cy / L, cx / L
    if nx * ox < 0: nx, ny = -nx, -ny
    if nx * ox < 0.35: return None, False
    return ((B[0] - (S[0] + Wr[0]) / 2) * nx + (B[1] - (S[1] + Wr[1]) / 2) * ny) / L, hang


MIN_OUT = 0.05      # a raised arm must bulge outward by at least this fraction of its length (frog arm: ~0.14)


def bake_all(t):
    """bake the mirror wrappers an earlier armfix run left in one-shape arms (nothing changes visually)"""
    pos = 0
    while True:
        m = re.compile(r'<g\b[^>]*\bclass="[^"]*\bmv-limb-[A-Za-z0-9_-]*-1\b[^"]*"[^>]*>|<g\b[^>]*\bid="mv-limb-[A-Za-z0-9_-]*-1"[^>]*>').search(t, pos)
        if not m: return t
        if m.group(0).rstrip().endswith('/>'): pos = m.end(); continue
        gid = re.search(r'mv-limb-[A-Za-z0-9_-]*-1\b', m.group(0)).group(0); i = m.end(); depth = 1; end = None
        for mm in re.finditer(r'<g\b[^>]*>|</g>', t[i:]):
            tok = mm.group(0)
            if tok == '</g>': depth -= 1
            elif not tok.rstrip().endswith('/>'): depth += 1
            if depth == 0: end = i + mm.start(); break
        pos = m.end()
        if end is None: continue
        inner = t[i:end]
        if 'mv-limb-' in inner: continue                      # two-link arm: the forearm group stays as it is
        nb = bake_mirror(inner)
        if nb != inner: t = t[:i] + nb + t[end:]; pos = i


def fix_text(t, arms, report=False):
    """returns (new_text, [fixed arm ids]); the arm list comes from the page (one entry per arm, in document order)"""
    fixed = []; cen = centres(arms)
    # work from the last arm to the first so earlier spans stay valid
    for a in reversed(arms):
        if a.get('done'): continue
        S, Wr = a['S'], a['W']; cx0 = cen.get(a['id'])
        if cx0 is None: continue                                    # unpaired arm with no figure: the body centre is unknown, leave it
        ox = 1 if S[0] >= cx0 else -1; L = math.hypot(Wr[0] - S[0], Wr[1] - S[1])
        if a['two']:
            sd, hang = bulge(S, Wr, a['E'], ox)
            if sd is None or sd >= (-0.03 if hang else -4 / max(L, 1)): continue
            if report: fixed.append(a['id']); continue
            E = a['E']; g2id = re.sub(r'-1$', '-2', a['id']); sp = inner_span(t, g2id)
            if not sp: continue
            tr = refl(E, (E[0] - S[0], E[1] - S[1]))
            t = t[:sp[0]] + f'<g {tr}>' + t[sp[0]:sp[1]] + '</g>' + t[sp[1]:]
            fixed.append(a['id']); continue
        sd, hang = bulge(S, Wr, a['mean'], ox)
        kk = a.get('kinkA', 0.0) if L > 20 else 0.0
        if not ((sd is not None and sd < (-0.03 if hang else MIN_OUT)) or kk > KINK): continue
        if report: fixed.append(a['id']); continue
        sp = inner_span(t, a['id'])
        if not sp: continue
        f, A = make_bend(S, (a.get('elbow') if kk > KINK and a.get('elbow') else a['mean']), Wr, ox, L, target=(min(max(sd, 0.07), 0.12) if (sd is not None and sd > 0) else 0.09), down=sd is None, centred=bool(kk > KINK and a.get('elbow')))
        nt = map_elements(t[sp[0]:sp[1]], f)
        if nt is not None:
            md = re.search(r'<path\b[^>]*?\bd="([^"]*)"', t[sp[0]:sp[1]]); mn = re.search(r'<path\b[^>]*?\bd="([^"]*)"', nt)
            if md and mn:
                sil = new_silhouette(md.group(1), S, Wr, f)
                if sil: nt = nt[:mn.start(1)] + sil + nt[mn.end(1):]
        if nt is None: print(f'   armfix: {a["id"]} has content that cannot be re-bent (left alone)'); continue
        t = t[:sp[0] - 1] + ' data-armfixed="1"' + t[sp[0] - 1:sp[0]] + nt + t[sp[1]:]; fixed.append(a['id'])      # marked: a deliberate fold (hand to chin, held item) is not re-bent again and again
    fixed.reverse(); return t, fixed


def main(slugs, report=False, check=False):
    total = 0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome(), args=['--no-sandbox']); pg = b.new_page()
        for slug in slugs:
            vert = os.environ.get('VERT') == '1' or bool(re.search(r'-short\d+$', slug)); W, H = (1080, 1920) if vert else (1920, 1080)
            d = f'{REPO}/videos/{slug}/art3'
            if not os.path.isdir(d): continue
            for fn in sorted(os.listdir(d)):
                if not fn.endswith('.svg'): continue
                t = open(f'{d}/{fn}', encoding='utf-8').read()
                if 'mv-limb-' not in t: continue
                if not (report or check): t = bake_all(t)
                arms = arms_of(pg, t, W, H)
                # fix from the last arm to the first so earlier spans stay valid (each fix only grows the text after its own start)
                t2, fx = fix_text(t, arms, report=report or check)
                for a in fx: print(f'{slug} {fn[:-4]} {a}: arm does not bulge outward' + ('' if (report or check) else ' -> re-bent'))
                total += len(fx)
                if fx and not (report or check): open(f'{d}/{fn}', 'w', encoding='utf-8').write(t2)
        b.close()
    print(f'armfix: {total} arm(s) ' + ('wrong' if (report or check) else 'fixed'))
    return total


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if not a: a = sorted(os.listdir(f'{REPO}/videos'))
    n = main(a, report='--report' in sys.argv, check='--check' in sys.argv)
    sys.exit(1 if (n and '--check' in sys.argv) else 0)
