# usage: python3 tools/fix/fallwrap.py <art.svg> <first-needle> <last-needle> '<path d>' [dur] [delay] [name]
# Wraps the whole object (from the element containing <first-needle> to the end of the sibling element that contains <last-needle>, tail/joint groups included)
# in <g id="mv-path-<name>" data-path=... data-rot="0"> so a falling/sinking object really moves across the frame (path coordinates = picture coordinates, start = object's place).
import os as _o, sys as _s; _T = _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); _s.path[:0] = [_T] + [_T + '/' + _d for _d in ('build', 'check', 'fix', 'preview', 'writing')]   # tools root (libraries) + sibling folders, 2026-11-14 layout
import sys, re
f, a, b, d = sys.argv[1:5]; dur = sys.argv[5] if len(sys.argv) > 5 else '6.5'; dl = sys.argv[6] if len(sys.argv) > 6 else '.4'; nm = sys.argv[7] if len(sys.argv) > 7 else 'sink'
s = open(f, encoding='utf-8').read()
if re.search(r'\bid="mv-path-%s"' % re.escape(nm), s):
    print(f'already wrapped: mv-path-{nm} (no-op)'); sys.exit(0)
i = s.index(a); i = s.rfind('<', 0, i + 1) if s[i] != '<' else i
j = s.index(b, i)
# end of the element containing b: balance <tag>..</tag> if not self-closing, else the self-closed tag
k = s.rfind('<', 0, j + 1)
tm = re.match(r'<([A-Za-z_][\w:.-]*)\b[^>]*>', s[k:])
if not tm or tm.group(0).rstrip().endswith('/>'):
    pos = k + tm.end() if tm else s.index('>', k) + 1
else:
    tag = tm.group(1); depth = 1; pos = k + tm.end()
    rx = re.compile(r'<(/?)' + re.escape(tag) + r'\b[^>]*>')
    for mm in rx.finditer(s, pos):
        if mm.group(1): depth -= 1
        elif not mm.group(0).rstrip().endswith('/>'): depth += 1
        if depth == 0: pos = mm.end(); break
out = s[:i] + f'<g id="mv-path-{nm}" data-path="{d}" data-rot="0" data-delay="{dl}" data-dur="{dur}">' + s[i:pos] + '</g>' + s[pos:]
open(f, 'w', encoding='utf-8').write(out); print('wrapped', len(s[i:pos]), 'chars')
