"""Shared drawing kit for the stills: palette, stone/metal textures, light, people. Each video's art.py imports it.
Only shapes and light; motion is marked with mv() (see motion.py)."""
import math
import os
import random

DARK = ["#07090d", "#0d1118", "#141a24", "#1c2431", "#2b3040", "#3d4456"]
BRASS = ["#4a3a22", "#8a6a3b", "#c9a46a", "#e3b566", "#e8d9b8"]
RED = "#a5322a"

DEFS = """
<radialGradient id="warm"><stop offset="0" stop-color="#ffdc9a" stop-opacity=".9"/><stop offset=".25" stop-color="#e3b566" stop-opacity=".5"/><stop offset="1" stop-color="#e3b566" stop-opacity="0"/></radialGradient>
<radialGradient id="cold"><stop offset="0" stop-color="#a9bcd6" stop-opacity=".7"/><stop offset="1" stop-color="#5a6f90" stop-opacity="0"/></radialGradient>
<radialGradient id="red"><stop offset="0" stop-color="#c8402f" stop-opacity=".85"/><stop offset="1" stop-color="#a5322a" stop-opacity="0"/></radialGradient>
<radialGradient id="dark"><stop offset="0" stop-color="#000"/><stop offset=".7" stop-color="#000" stop-opacity=".9"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx="50%" cy="48%" r="74%"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></radialGradient>
<linearGradient id="down" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdc9a" stop-opacity=".42"/><stop offset="1" stop-color="#e3b566" stop-opacity="0"/></linearGradient>
<linearGradient id="bronze" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9a46a"/><stop offset=".35" stop-color="#8a6a3b"/><stop offset=".7" stop-color="#4a3a22"/><stop offset="1" stop-color="#8a6a3b"/></linearGradient>
<linearGradient id="bronzev" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b77a"/><stop offset=".12" stop-color="#8a6a3b"/><stop offset=".8" stop-color="#3a2d1a"/><stop offset="1" stop-color="#1d170e"/></linearGradient>
<linearGradient id="ceram" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4c4a44"/><stop offset=".3" stop-color="#d9d3c0"/><stop offset=".5" stop-color="#a49f90"/><stop offset="1" stop-color="#26262a"/></linearGradient>
<linearGradient id="wax" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d5d6cb"/><stop offset=".5" stop-color="#8f978f"/><stop offset="1" stop-color="#3f4a4c"/></linearGradient>
<linearGradient id="amber" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a1e"/><stop offset=".6" stop-color="#d3922f"/><stop offset="1" stop-color="#ffd58a"/></linearGradient>
<radialGradient id="brine"><stop offset="0" stop-color="#d6ecf5" stop-opacity=".9"/><stop offset=".3" stop-color="#7fb0c8" stop-opacity=".45"/><stop offset="1" stop-color="#3f6d86" stop-opacity="0"/></radialGradient>
<linearGradient id="ice" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f8fb"/><stop offset=".4" stop-color="#b9cbd8"/><stop offset=".75" stop-color="#6f879a"/><stop offset="1" stop-color="#33475a"/></linearGradient>
<radialGradient id="white"><stop offset="0" stop-color="#f2f8fc" stop-opacity=".95"/><stop offset=".3" stop-color="#b9d4e4" stop-opacity=".45"/><stop offset="1" stop-color="#6f98b4" stop-opacity="0"/></radialGradient>
<radialGradient id="violet"><stop offset="0" stop-color="#efe2ff" stop-opacity=".95"/><stop offset=".3" stop-color="#9f7fd0" stop-opacity=".5"/><stop offset="1" stop-color="#4b3478" stop-opacity="0"/></radialGradient>
<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#090c13"/><stop offset=".6" stop-color="#1b2534"/><stop offset="1" stop-color="#34445a"/></linearGradient>
<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d8a9c"/><stop offset=".15" stop-color="#4a5463"/><stop offset=".8" stop-color="#232a36"/><stop offset="1" stop-color="#10141b"/></linearGradient>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6dcc0"/><stop offset=".6" stop-color="#c4b792"/><stop offset="1" stop-color="#857a5f"/></linearGradient>
<filter id="stone" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".011 .017" numOctaves="6" seed="4" result="n"/>
<feDiffuseLighting in="n" surfaceScale="7" diffuseConstant="1.15" lighting-color="#dfe6f2" result="l"><feDistantLight azimuth="235" elevation="52"/></feDiffuseLighting>
<feBlend in="SourceGraphic" in2="l" mode="multiply" result="m"/><feComposite in="m" in2="SourceGraphic" operator="in"/></filter>
<filter id="rough" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".05 .06" numOctaves="4" seed="9" result="n"/>
<feDiffuseLighting in="n" surfaceScale="3.2" diffuseConstant="1.15" lighting-color="#e9edf5" result="l"><feDistantLight azimuth="240" elevation="55"/></feDiffuseLighting>
<feBlend in="SourceGraphic" in2="l" mode="multiply" result="m"/><feComposite in="m" in2="SourceGraphic" operator="in"/></filter>
<filter id="wood" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".09 .004" numOctaves="4" seed="3" result="n"/>
<feDiffuseLighting in="n" surfaceScale="3" diffuseConstant="1.1" lighting-color="#e9edf5" result="l"><feDistantLight azimuth="200" elevation="58"/></feDiffuseLighting>
<feBlend in="SourceGraphic" in2="l" mode="multiply" result="m"/><feComposite in="m" in2="SourceGraphic" operator="in"/></filter>
<filter id="wet" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".006 .09" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="70" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="16 5"/></filter>
<filter id="torn" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="4" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="26" xChannelSelector="R" yChannelSelector="G"/></filter>
""" + "".join(f'<filter id="b{n}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{n}"/></filter>' for n in (2, 4, 8, 16, 30))


def rect(x, y, w, h, f, e=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'


def path(d, f="none", e=""):
    return f'<path d="{d}" fill="{f}" {e}/>'


def line(d, c, w, e=""):
    return path(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}')


def circ(x, y, r, f, e=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'


def ell(x, y, rx, ry, f, e=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {e}/>'


def glow(x, y, rx, ry, o=1, g="warm"):
    return ell(x, y, rx, ry, f"url(#{g})", f'opacity="{o}"')


def text(x, y, s, size=28, f="#e8d9b8", e=""):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans Mono, monospace" font-size="{size}" fill="{f}" {e}>{s}</text>'


def g(body, e=""):
    return f"<g {e}>{body}</g>"


def mv(anim, body):
    return f'<g data-anim="{anim}">{body}</g>'


def person(x, y, s, rim=None, side=1, fill="#05070a", hat=True, arms="down"):
    """Standing figure from behind, feet at (x, y), 330 units tall. rim = colour of the light catching one side."""
    def body(f):
        out = ell(0, -291, 17, 21, f) + rect(-9, -276, 18, 18, f)
        if hat:
            out += path("M-24 -301 Q-23 -331 0 -332 Q23 -331 24 -301z", f) + ell(0, -300, 31, 6, f)
        out += path("M-13 -266 C-36 -262 -50 -252 -53 -228 L-58 -150 L-52 -78 Q0 -66 52 -78 L58 -150 L53 -228 C50 -252 36 -262 13 -266z", f)
        out += path("M-36 -84 L-33 -14 Q-46 -6 -44 0 H-10 L-7 -14 L-3 -80z M36 -84 L33 -14 Q46 -6 44 0 H10 L7 -14 L3 -80z", f)
        if arms == "down":
            out += path("M-50 -246 C-68 -226 -74 -170 -70 -122 Q-66 -108 -58 -112 L-50 -160z M50 -246 C68 -226 74 -170 70 -122 Q66 -108 58 -112 L50 -160z", f)
        else:  # holding something in front
            out += path("M-50 -246 C-72 -220 -74 -190 -60 -168 L-30 -160 L-36 -200z M50 -246 C72 -220 74 -190 60 -168 L30 -160 L36 -200z", f)
        return out
    back = g(body(rim), f'transform="translate({3.2 * side} -1.5)" opacity=".85"') if rim else ""
    return g(back + body(fill), f'transform="translate({x} {y}) scale({s})"')


def bricks(x, y, w, h, bw=92, bh=34, seed=1, colors=("#232935", "#1d232e", "#2a303d", "#262a33"), gap=5):
    rnd, out = random.Random(seed), [rect(x, y, w, h, "#0b0e14")]
    for r in range(int(h / bh) + 1):
        cx = x - (bw / 2 if r % 2 else 0)
        while cx < x + w:
            x0, x1 = max(cx, x), min(cx + bw - gap, x + w)
            y1 = min(y + r * bh + bh - gap, y + h)
            if x1 > x0 and y1 > y + r * bh:
                out.append(rect(round(x0, 1), round(y + r * bh, 1), round(x1 - x0, 1), round(y1 - y - r * bh, 1), rnd.choice(colors), 'rx="3"'))
            cx += bw
    return "".join(out)


def arc(cx, cy, r, a0, a1, ry=None):
    ry = ry or r
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f"M{x0:.1f} {y0:.1f} A{r} {ry} 0 {int(abs(a1 - a0) > 180)} {int(a1 > a0)} {x1:.1f} {y1:.1f}"


def save(folder, n, body, fx="", vignette=1.0):
    os.makedirs(folder, exist_ok=True)
    end = mv("still", rect(0, 0, 1920, 1080, "url(#vig)", f'opacity="{vignette}"'))
    with open(os.path.join(folder, f"{n:02d}.svg" if isinstance(n, int) else f"{n}.svg"), "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" data-fx="{fx}"><defs>{DEFS}</defs>'
                f'{rect(0, 0, 1920, 1080, "#07090d")}{body}{end}</svg>')
