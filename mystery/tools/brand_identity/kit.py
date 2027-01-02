"""What logo and covers share: points moved and scaled, and the one way a picture is saved."""
import os

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def moved_by(p, dx, dy, k=1.0, side=1):
    """"x,y x,y …" or a list -> points moved by dx, dy after scaling by k; side -1 mirrors"""
    if isinstance(p, str):
        p = [tuple(float(v) for v in q.split(",")) for q in p.split()]
    return [(dx + q[0] * k * side, dy + q[1] * k, *q[2:]) for q in p]


def colours(o):
    return len(np.unique(np.asarray(o).reshape(-1, 3), axis=0))


def save(a, path, k, limit=64):
    """enlarged by a whole number, nearest neighbour, as PNG with a palette (smaller, same dots)"""
    o = getattr(a, "o", a)
    n = colours(o)
    if n > limit:
        raise SystemExit(f"{path}: {n} colours, at most {limit}")
    Image.fromarray(np.asarray(o).astype("uint8")).resize((o.shape[1] * k, o.shape[0] * k), 0).save(path, optimize=True)
    print(f"{path}  {o.shape[1]} x {o.shape[0]} dots x {k}, {n} colours, {os.path.getsize(path) // 1000} kB")
