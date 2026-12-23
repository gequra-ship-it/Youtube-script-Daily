"""Shared cast and props on top of scenekit: people built from a few choices, paper, books, the host's hand.
Each video's art.py: `from castkit import *` (it brings scenekit and artkit along)."""
import random

import scenekit
from scenekit import *  # noqa: F401,F403

GOLD, ICE, WARM, PAPER = "#ffd08a", "#b9cfe0", "#ffe3ae", "#f4efdd"
HOST_SKIN, HOST_SLEEVE = "#a98a75", "#59616c"
_clips = [0]


def cut(x, y, s, d, c, e=""):
    return at(x, y, s, path(d, c, e))


def clip(shape, body):
    """body shown only inside shape (an SVG element)."""
    _clips[0] += 1
    return f'<clipPath id="k{_clips[0]}">{shape}</clipPath>' + g(body, f'clip-path="url(#k{_clips[0]})"')


def bust(x, y, s=1, rim=GOLD, side=1, coat="#11161f", hair=None, **k):
    """scenekit's bust with the coat going on below the frame; hair = colour of the hair line."""
    b = scenekit.bust(x, y, s, rim, side, coat=coat, **k) + at(x, y, s, rect(-226, -5, 452, 260, coat))
    return b + (cut(x, y, s, "M-78 -346 C-93 -472 93 -472 78 -346 C70 -398 40 -406 0 -402 C-40 -406 -70 -398 -78 -346z", hair) if hair else "")


HAIR = {
    "short": "M-82 -334 Q-92 -476 0 -480 Q92 -476 82 -334 L72 -390 Q0 -424 -72 -390z",
    "part": "M-82 -340 Q-96 -470 -30 -488 Q90 -506 86 -340 Q80 -410 30 -424 Q-30 -390 -74 -400 Q-80 -370 -82 -340z",
    "long": "M-88 -224 Q-112 -478 0 -484 Q112 -478 88 -224 Q70 -220 68 -290 Q74 -376 40 -404 Q-40 -404 -66 -370 Q-70 -300 -68 -260 Q-74 -220 -88 -224z",
    "bob": "M-84 -290 Q-102 -478 0 -484 Q102 -478 84 -290 Q72 -290 70 -340 Q50 -410 -20 -406 Q-66 -396 -70 -340 Q-74 -290 -84 -290z",
    "curly": "M-84 -320 q-26 -22 -10 -52 q-22 -34 14 -54 q-2 -40 40 -38 q18 -34 50 -14 q38 -14 48 20 q38 6 30 42 q28 24 4 50 q12 28 -8 46 L76 -372 Q0 -424 -74 -372z",
}


def who(x, y, s=1, face="#c79a80", hair="#4a3322", style="short", coat="#4a5564", rim=GOLD, side=1, beard=None, glasses=None, hat=None, smile=False, shut=False, over="", old=False):
    """A person facing us. style: a key of HAIR, 'bun' or 'bald'; beard: 'full', 'moustache', 'stubble'; hat: 'cap', 'beanie', 'cook', 'helmet', 'scarf' or (kind, colour); over = extra drawing in the bust's own units."""
    b = bust(x, y, s, rim, side, coat=coat, face=face, glasses=glasses, hair=None if style == "bald" else hair)
    d = ""
    if style == "bald":
        d += path("M-78 -338 Q-88 -462 0 -466 Q88 -462 78 -338 L62 -376 Q0 -384 -62 -376z", face) + path("M{0} -338 Q{1} -462 0 -466 V-380 L{2} -376z".format(*((78, 88, 62) if side < 0 else (-78, -88, -62))), "#000", 'opacity=".42"') + path("M-79 -330 q-9 -44 3 -72 l10 30 v44z M79 -330 q9 -44 -3 -72 l-10 30 v44z", hair) + line("M20 -440 q24 6 34 24", "#fff", 7, 'opacity=".28"')
    if style in HAIR or style == "bun":
        d += (circ(0, -494, 40, hair) if style == "bun" else "") + path(HAIR.get(style, HAIR["short"]), hair)
    if old:
        d += line("M-46 -384 q18 -8 34 0 M12 -384 q18 -8 34 0 M-52 -300 q10 14 8 30 M52 -300 q-10 14 -8 30", "#000", 3, 'opacity=".35"')
    if shut:
        d += rect(-46, -349, 92, 26, face) + rect(0 if side < 0 else -46, -349, 46, 26, "#000", 'opacity=".42"') + line("M-42 -336 q14 9 28 0 M14 -336 q14 9 28 0", "#2a1a14", 6)
    if beard == "full":
        d += path("M-68 -316 Q-66 -206 0 -194 Q66 -206 68 -316 Q48 -276 28 -294 Q0 -306 -28 -294 Q-48 -276 -68 -316z", hair) + line("M-20 -268 Q0 -260 20 -268", "#1d120c", 6)
    elif beard == "moustache":
        d += path("M-36 -286 Q-18 -304 0 -292 Q18 -304 36 -286 Q18 -276 0 -282 Q-18 -276 -36 -286z", hair)
    elif beard == "stubble":
        d += path("M-70 -310 Q-62 -226 0 -224 Q62 -226 70 -310 Q40 -290 0 -294 Q-40 -290 -70 -310z", hair, 'opacity=".28"')
    if smile and beard != "full":
        d += path("M-30 -280 Q0 -290 30 -280 Q0 -246 -30 -280z", "#5b1f1c") + rect(-22, -281, 44, 10, "#fffdf2", 'rx="4"')
    if hat:
        kind, c = hat if isinstance(hat, tuple) else (hat, {"cap": "#26324a", "beanie": "#3a4a5a", "cook": "#f4f2ea", "helmet": "#d9a93a", "scarf": "#a5322a"}[hat])
        e = 'stroke="#15110c" stroke-width="5" stroke-linejoin="round"'
        d += {"cap": path("M-90 -384 Q-90 -474 0 -478 Q90 -474 90 -384 Q0 -410 -90 -384z", c, e) + path("M-84 -384 Q0 -424 84 -384 Q40 -362 0 -362 Q-40 -362 -84 -384z", c, e),
              "beanie": path("M-86 -366 Q-90 -486 0 -490 Q90 -486 86 -366 Q0 -398 -86 -366z", c, e) + line("M-82 -374 Q0 -406 82 -374", "#fff", 18, 'opacity=".18"'),
              "cook": path("M-80 -384 L-84 -450 Q-130 -500 -70 -526 Q-20 -566 24 -532 Q110 -540 104 -484 Q100 -456 84 -448 L80 -384 Q0 -410 -80 -384z", c, e),
              "helmet": path("M-104 -380 Q-96 -492 0 -496 Q96 -492 104 -380 Q0 -406 -104 -380z", c, e) + line("M0 -494 V-402", "#15110c", 5, 'opacity=".5"'),
              "scarf": path("M-90 -330 Q-100 -486 0 -492 Q100 -486 90 -330 L74 -372 Q0 -416 -74 -372z", c, e) + path("M-20 -214 L-50 -150 L0 -180 L50 -150 L20 -214z", c, e)}[kind]
    return b + at(x, y, s, d + over)


def headset(c="#1c2026"):
    """over= for who(): headphones."""
    return line("M-84 -350 Q-90 -496 0 -500 Q90 -496 84 -350", c, 14) + "".join(rect(q * 88 - 17, -376, 34, 72, c, 'rx="13" stroke="#59626b" stroke-width="5"') for q in (-1, 1))


def listener(x, y, s=1, rot=0, flip=False, pencil=True):
    """The host's hand (gray cardigan); the host is never shown otherwise."""
    return at(x, y, s, hand(0, 0, 1, 0, HOST_SKIN, HOST_SLEEVE, flip) + (line("M-10 -26 L46 128", "#d9b04a", 14) if pencil else ""), rot)


# ---------------------------------------------------------------- paper
def typed(x, y, w, h, n=14, seed=1, c="#3a3426", gap=(), hot=()):
    """Typewritten lines; gap = lines blacked out, hot = lines in a warm highlight."""
    r, b = random.Random(seed), ""
    for i in range(n):
        yy, xx = y + i * h / n, x
        if i in gap:
            b += rect(x, round(yy - 6), round(w * r.uniform(.6, .95)), round(h / n * .62), "#111")
            continue
        end = x + w * (r.uniform(.4, .7) if i % 5 == 4 else r.uniform(.88, 1))
        if i in hot:
            b += rect(x - 14, round(yy - h / n * .3), w + 24, round(h / n * .86), "#e3b566", 'opacity=".38"')
        while xx < end - 20:
            k = r.choice((28, 44, 60, 82))
            b += rect(round(xx), round(yy), min(k, round(end - xx)), round(h / n * .26), c, 'opacity=".8"')
            xx += k + 14
    return b


def page(x, y, w, h, body="", rot=0, c=PAPER, s=1):
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, w, h, c, 'stroke="#8f866c" stroke-width="5"') + body, rot)


def note(x, y, lines_, s=1, rot=-3, size=48, w=700, c="#f6edd2", ink="#6b3f1c", font='font-style="italic"'):
    """A handwritten slip with real words."""
    h = 90 + len(lines_) * 78
    return page(x, y, w, h, "".join(text(56, 100 + i * 76, t, size, ink, font) for i, t in enumerate(lines_)), rot, c, s)


def notebook(x, y, s=1, rot=0, n=7):
    r = random.Random(4)
    return at(x, y, s, rect(8, 12, 460, 330, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 460, 330, PAPER, 'stroke="#59503f" stroke-width="6"') + line("M230 0 V330", "#c9bfa0", 7) + "".join(line(f"M{24 + (i // 5) * 230} {46 + (i % 5) * 54} h{r.randint(110, 180)}", "#3b4a6b", 7) for i in range(n)), rot)


def cup(x, y, s=1, c="#f7f8f4", tea="#8a5a2c"):
    return at(x, y, s, ell(0, 40, 100, 22, "#e8ecea", 'stroke="#59646a" stroke-width="6"') + path("M-60 -40 H60 Q56 40 0 40 Q-56 40 -60 -40z M58 -24 q42 0 34 34 t-46 16", c, 'stroke="#59646a" stroke-width="6" fill-rule="evenodd"') + ell(0, -40, 60, 13, tea))


# ---------------------------------------------------------------- places and weather
def wall(c, d=.06, f="rough"):
    return rect(0, 0, 1920, 1080, c, f'filter="url(#{f})"') + dim(d)


def table(y=820, c="#a9875a"):
    return path(f"M0 {y + 60} L160 {y} H1760 L1920 {y + 60} V1080 H0z", c, 'filter="url(#wood)"') + line(f"M162 {y + 2} H1758", "#e0bd86", 6, 'opacity=".6"')


def tabletop(c="#8a6236", x=900, y=300, o=.75):
    """A wooden surface seen from above."""
    return rect(0, 0, 1920, 1080, c, 'filter="url(#wood)"') + glow(x, y, 1150, 680, o)


def shelves(d=.12, c=("#7b8794", "#8b7a5c", "#6b7480", "#93826a", "#59646f"), back="#4f5a66"):
    """Archive shelves full of files."""
    b = rect(0, 0, 1920, 1080, back, 'filter="url(#rough)"')
    for j in range(4):
        b += rect(0, 220 + j * 230, 1920, 18, "#262d36") + "".join(rect(20 + i * 62 + (j * 17) % 40, 60 + j * 230 + (i * 29 + j * 13) % 40, 48, 160 - (i * 29 + j * 13) % 40, c[(i * 3 + j) % len(c)], 'stroke="#262d36" stroke-width="5"') for i in range(31))
    return b + dim(d)


def snow(n=22, seed=4, dx=-60, o=.7, c="#f4f9fb"):
    r = random.Random(seed)
    return "".join(mv(f"pass:{dx},{r.randint(800, 1100)},{r.uniform(5, 9):.1f},{r.uniform(0, 8):.1f}", circ(r.randint(0, 1980), r.randint(-120, 260), r.choice((3, 4, 6)), c, f'opacity="{o}"')) for _ in range(n))


def hills(y, c, amp=120, seed=1, n=6):
    r = random.Random(seed)
    w = 1920 / n
    d = f"M-40 1080 V{y} " + " ".join(f"Q{w * i + w * .5:.0f} {y - r.randint(amp // 3, amp)} {w * (i + 1):.0f} {y - r.randint(0, amp // 3)}" for i in range(n)) + " L1960 1080z"
    return path(d, c, 'filter="url(#rough)"')


def phone(x, y, s=1, rot=0, c="#1c1f24"):
    """An old telephone receiver, held upright."""
    return at(x, y, s, path("M-26 -110 Q-60 -110 -60 -70 L-40 -56 Q-24 -60 -24 -40 V40 Q-24 60 -40 56 L-60 70 Q-60 110 -26 110 Q26 60 26 0 Q26 -60 -26 -110z", c, 'stroke="#59626b" stroke-width="5"'), rot)


def kid(x, y, s=1, pose="stand", shut=False, smile=False, hair="#7a4c28", top="#4f7fae", legs="#9a7240", skin="#e9c4aa", girl=False):
    """A child of about ten, feet at (x, y), 430 tall; pose 'stand', 'sit', 'up' (both arms) or 'reach' (right arm up)."""
    def lift(q):
        return pose == "up" or pose == "reach" and q > 0

    def arm(q):
        return f"M{q * 66} -306 Q{q * 124} -340 {q * 120} -426" if lift(q) else f"M{q * 70} -310 Q{q * 100} -240 {q * 84} -180"

    e = 'stroke="#1c1512" stroke-width="7" stroke-linejoin="round"'
    if pose == "sit":
        b = path("M-90 0 Q-100 -150 -10 -160 Q90 -150 100 0z", legs, e) + path("M-80 -100 Q-90 -230 0 -240 Q90 -230 80 -100 Q0 -150 -80 -100z", top, e) + "".join(ell(q * 48, -6, 40, 17, "#5a3a22", e) + ell(q * 66, -128, 18, 15, skin, e) for q in (-1, 1))
        hy = -300
    else:
        b = "".join(path(f"M{q * 6} -190 L{q * 14} -16 H{q * 62} L{q * 66} -190z", legs, e) + ell(q * 42, -10, 38, 16, "#5a3a22", e) for q in (-1, 1)) + path("M-74 -180 Q-84 -330 -30 -338 H30 Q84 -330 74 -180z", top, e) + "".join(line(arm(q), "#1c1512", 40) + line(arm(q), top, 28) + circ(q * (120 if lift(q) else 84), -442 if lift(q) else -168, 16, skin, e) for q in (-1, 1))
        hy = -400
    h = ("".join(path(f"M{q * 60} -10 Q{q * 118} 30 {q * 92} 84 Q{q * 64} 60 {q * 58} 20z", hair, e) for q in (-1, 1)) if girl else "") + circ(0, 0, 70, skin, e) + path("M-74 6 Q-96 -90 0 -92 Q98 -90 74 6 Q62 -34 24 -36 L10 -20 L-6 -38 Q-60 -36 -74 6z", hair, e)
    h += (line("M-38 10 q12 9 24 0 M14 10 q12 9 24 0", "#23150e", 6) if shut else circ(-26, 10, 8, "#23150e") + circ(26, 10, 8, "#23150e")) + (path("M-20 36 Q0 56 20 36", "none", 'stroke="#7a3a2a" stroke-width="6"') if smile else line("M-12 42 h24", "#7a3a2a", 6))
    return at(x, y, s, b + at(0, hy, 1, h))
