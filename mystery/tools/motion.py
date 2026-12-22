"""Calm horror motion for the stills. Everything heavy is drawn once; frames only move layers.

In the SVG:  <g data-anim="name:a,b,...; name2:..."> becomes a moving layer (drawn above the still parts),
             <svg data-fx="rain mist dust static:x,y,w,h"> adds atmosphere (coordinates on the 1920x1080 canvas).
Layer motions (u = 0..1 through the shot, t = seconds):
  sway:deg,period[,px,py]  swing around (px,py), default top centre   bob:px,period[,phase]  (same phase = parts move together)
  drift:dx,dy              slide over the whole shot                  grow:from      scale from..1 over the shot
  flicker:depth            uneven lamp light                          pulse:depth,period
  blink:period             on/off                                     appear:at[,len]   fade in from u=at
  fall:dist,period[,off]   a drop falling again and again             wipe:from,to   drawn left to right between u values
  jitter:px                a short twitch every few seconds
  slide:dx,dy,from,to      eased move between two u values            vanish:at[,len]  fade out from u=at
  ripple:period[,off]      grows from its centre and fades, again and again
  pass:dx,dy,period[,off]  goes by at a steady speed, again and again
  still                    does not move; use it for things that stand in front of a moving layer
"""
import math
import random

from PIL import Image, ImageChops, ImageDraw, ImageFilter


def parse(spec):
    out = []
    for item in filter(None, (s.strip() for s in spec.split(";"))):
        name, _, args = item.partition(":")
        out.append((name, [float(a) for a in args.split(",") if a]))
    return out


def rasterize(page, src, w, h):
    """Returns (still background, moving layers, fx list) for one SVG."""
    import io
    page.set_content(f'<body style="margin:0;background:transparent">{src}</body>')
    n = page.evaluate("document.querySelectorAll('[data-anim]').length")
    specs = page.evaluate("[...document.querySelectorAll('[data-anim]')].map(e=>e.getAttribute('data-anim'))")
    fx = page.evaluate("document.querySelector('svg').getAttribute('data-fx')||''")
    page.evaluate("document.querySelectorAll('[data-anim]').forEach(e=>e.style.visibility='hidden')")
    base = Image.open(io.BytesIO(page.screenshot())).convert("RGB")
    layers = []
    for i in range(n):
        page.evaluate("""i=>{const s=document.querySelector('svg'); s.style.visibility='hidden';
          document.querySelectorAll('[data-anim]').forEach((e,j)=>e.style.visibility=i===j?'visible':'hidden')}""", i)
        full = Image.open(io.BytesIO(page.screenshot(omit_background=True))).convert("RGBA")
        box = full.getchannel("A").getbbox()
        if box:
            layers.append((full.crop(box), box[:2], parse(specs[i])))
    return base, layers, [(s.partition(":")[0], [float(a) for a in s.partition(":")[2].split(",") if a]) for s in fx.split()]


def noise(t, seed):
    return (math.sin(t * 7.3 + seed) + math.sin(t * 17.9 + seed * 2.3) + math.sin(t * 2.1 + seed * 5.1)) / 3


_tiles = {}


def tiles(w, h):
    if (w, h) not in _tiles:
        rnd, k = random.Random(7), w / 1920
        rain = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(rain)
        for _ in range(420):
            x, y = rnd.random() * w, rnd.random() * h
            d.line((x, y, x - 9 * k, y + 46 * k), fill=(150, 165, 190, rnd.randint(40, 110)), width=max(1, round(2 * k)))
        small = Image.new("L", (30, 6))
        small.putdata([rnd.randint(0, 255) for _ in range(30 * 6)])
        fog = small.resize((w, h // 3), Image.BICUBIC).filter(ImageFilter.GaussianBlur(14 * k))
        ramp = Image.linear_gradient("L").resize((w, h // 6))
        fade = Image.new("L", (w, h // 3), 0)
        fade.paste(ramp, (0, 0))
        fade.paste(ramp.transpose(Image.FLIP_TOP_BOTTOM), (0, h // 3 - h // 6))
        fog = ImageChops.multiply(fog, fade).point(lambda v: v * 0.45)
        wide = Image.new("L", (2 * w, h // 3))  # mirrored, so the scroll has no seam
        wide.paste(fog, (0, 0))
        wide.paste(fog.transpose(Image.FLIP_LEFT_RIGHT), (w, 0))
        fog = wide
        mist = Image.new("RGBA", fog.size, (120, 132, 155, 0))
        mist.putalpha(fog)
        snow = []
        for _ in range(6):
            s = Image.new("L", (480, 270))
            s.putdata([rnd.randint(0, 255) for _ in range(480 * 270)])
            snow.append(s)
        motes = [(rnd.random(), rnd.random(), rnd.uniform(1.2, 3.2) * k, rnd.random() * 9) for _ in range(70)]
        _tiles[w, h] = rain, mist, snow, motes
    return _tiles[w, h]


def layer(canvas, img, pos, anims, t, u, k, seed):
    x, y = pos
    alpha = 1.0
    for name, a in anims:
        if name == "sway":
            px, py = (a[2] * k - x, a[3] * k - y) if len(a) > 3 else (img.width / 2, 0)
            pad = int(max(img.size) * abs(math.sin(math.radians(a[0])))) + 4
            big = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad))
            big.paste(img, (pad, pad))
            img = big.rotate(a[0] * math.sin(t * math.tau / a[1] + seed), Image.BILINEAR, center=(px + pad, py + pad))
            x, y = x - pad, y - pad
        elif name == "bob":
            y += a[0] * k * math.sin(t * math.tau / a[1] + (a[2] if len(a) > 2 else seed))
        elif name == "drift":
            x += a[0] * k * u
            y += a[1] * k * u
        elif name == "grow":
            s = a[0] + (1 - a[0]) * u
            nw, nh = max(1, round(img.width * s)), max(1, round(img.height * s))
            x, y = x + (img.width - nw) / 2, y + (img.height - nh) / 2
            img = img.resize((nw, nh), Image.BILINEAR)
        elif name == "flicker":
            alpha *= 1 - a[0] * max(0, noise(t, seed)) - (a[0] if noise(t * 0.37, seed + 4) > 0.82 else 0)
        elif name == "pulse":
            alpha *= 1 - a[0] * (0.5 + 0.5 * math.sin(t * math.tau / a[1] + seed))
        elif name == "blink":
            alpha *= 1.0 if (t % a[0]) < a[0] * 0.55 else 0.0
        elif name == "appear":
            alpha *= min(1, max(0, (u - a[0]) / (a[1] if len(a) > 1 else 0.12)))
        elif name == "fall":
            f = ((t + (a[2] if len(a) > 2 else 0)) % a[1]) / a[1]
            y += a[0] * k * f * f
            alpha *= 1 if f < 0.92 else 0
        elif name == "pass":
            f = ((t + (a[3] if len(a) > 3 else 0)) % a[2]) / a[2]
            x, y = x + a[0] * k * f, y + a[1] * k * f
        elif name == "wipe":
            f = min(1, max(0, (u - a[0]) / (a[1] - a[0])))
            if f <= 0:
                return
            img = img.crop((0, 0, max(1, int(img.width * f)), img.height))
        elif name == "slide":
            f = min(1, max(0, (u - a[2]) / (a[3] - a[2])))
            f = f * f * (3 - 2 * f)
            x += a[0] * k * f
            y += a[1] * k * f
        elif name == "vanish":
            alpha *= 1 - min(1, max(0, (u - a[0]) / (a[1] if len(a) > 1 else 0.12)))
        elif name == "ripple":
            f = ((t + (a[1] if len(a) > 1 else 0)) % a[0]) / a[0]
            nw, nh = max(1, round(img.width * (0.15 + 0.85 * f))), max(1, round(img.height * (0.15 + 0.85 * f)))
            x, y = x + (img.width - nw) / 2, y + (img.height - nh) / 2
            img = img.resize((nw, nh), Image.BILINEAR)
            alpha *= (1 - f) * min(1, f * 6)
        elif name == "jitter":
            if (t + seed) % 4.7 < 0.25:
                x += a[0] * k * noise(t * 9, seed)
    alpha = min(1, max(0, alpha))
    if alpha <= 0:
        return
    mask = img.getchannel("A")
    if alpha < 1:
        mask = mask.point(lambda v: int(v * alpha))
    canvas.paste(img.convert("RGB"), (round(x), round(y)), mask)


def scene(still, t, u):
    base, layers, fx = still
    im = base.copy()
    w, h = im.size
    k = w / 1920
    for i, (img, pos, anims) in enumerate(layers):
        layer(im, img, pos, anims, t, u, k, i * 1.7)
    if not fx:
        return im
    rain, mist, snow, motes = tiles(w, h)
    for name, a in fx:
        if name == "rain":
            dy, dx = int(t * 1500 * k) % h, int(-t * 293 * k) % w
            for ox in (dx - w, dx):
                for oy in (dy - h, dy):
                    im.paste(rain, (ox, oy), rain)
        elif name == "mist":
            dx = int(t * 28 * k) % (2 * w)
            for ox in (dx - 2 * w, dx):
                im.paste(mist, (ox, int(h * 0.64)), mist)
        elif name == "dust":
            d = ImageDraw.Draw(im)
            for mx, my, r, p in motes:
                x = (mx * w + 24 * k * math.sin(t * 0.3 + p)) % w
                y = (my * h - t * (4 + p) * k) % h
                c = int(70 + 40 * math.sin(t * 0.8 + p))
                d.ellipse((x - r, y - r, x + r, y + r), fill=(c + 25, c + 10, c - 15))
        elif name == "static":
            x, y, sw, sh = (int(v * k) for v in a)
            n = snow[int(t * 12) % len(snow)].resize((sw, sh), Image.NEAREST)
            strength = 0.32 if t % 5.3 < 0.4 else 0.07
            box = (x, y, x + sw, y + sh)
            im.paste(Image.blend(im.crop(box), n.convert("RGB"), strength), box)
            bar = y + int((t * 90 * k) % sh)
            ImageDraw.Draw(im).rectangle((x, bar, x + sw, min(bar + int(5 * k), y + sh)), fill=(52, 58, 70))
    return im
