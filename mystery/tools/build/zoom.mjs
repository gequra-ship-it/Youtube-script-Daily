// @ts-check
// The one place where a shot's zoom becomes pixels (capture_pixelcore.mjs, contact_sheet.mjs).
// A page draws 480x270 and leaves the framing in window.__shotZoom = { zoom, focusX, focusY }. The crop is sampled from
// that raw frame STRAIGHT to the output size, so every art pixel is the same whole number of output pixels wide and high:
// at 1920x1080 zoom 1 = 4 px, 1.25 = 5, 1.5 = 6, 1.75 = 7, 2 = 8, 2.5 = 10. Zoom is a cut, never a glide.

export const MAX_ZOOM = 4;

/** Zoom in the quarter steps that keep pixels even. @param {number | undefined} z */
export function snapZoom(z) {
  const q = Math.round((Number(z) || 1) * 4) / 4;
  return Math.min(MAX_ZOOM, Math.max(1, q));
}

/**
 * Where the crop starts and how large one art pixel is.
 * @param {{ zoom?: number, focusX?: number, focusY?: number } | null | undefined} info focus: centre of the crop, 0..1 of the frame
 * @param {number} W @param {number} H @param {number} OW @param {number} OH
 */
export function cropOf(info, W, H, OW, OH) {
  const z = snapZoom(info?.zoom), px = (OW / W) * z, py = (OH / H) * z;
  const cw = OW / px, ch = OH / py;
  const at = (/** @type {number | undefined} */ f, /** @type {number} */ size, /** @type {number} */ crop) => {
    const c = Math.min(1, Math.max(0, f ?? 0.5)) * size - crop / 2;
    return Math.max(0, Math.min(Math.floor(size - crop + 1e-6), Math.round(c)));
  };
  return { zoom: z, px, py, x0: at(info?.focusX, W, cw), y0: at(info?.focusY, H, ch) };
}

let mapKey = '';
/** @type {Uint16Array} */ let mapX = new Uint16Array(0);

/**
 * Expand one raw RGBA frame to the output size.
 * @param {Uint32Array} src W*H @param {number} W @param {number} H @param {any} info window.__shotZoom
 * @param {Uint32Array} dst OW*OH @param {number} OW @param {number} OH
 */
export function expandFrame(src, W, H, info, dst, OW, OH) {
  const c = cropOf(info, W, H, OW, OH), key = `${W},${OW},${c.px},${c.x0}`;
  if (key !== mapKey) {
    mapX = new Uint16Array(OW);
    for (let X = 0; X < OW; X++) mapX[X] = Math.min(W - 1, c.x0 + Math.floor((X + 0.5) / c.px));
    mapKey = key;
  }
  let last = -1;
  for (let Y = 0; Y < OH; Y++) {
    const sy = Math.min(H - 1, c.y0 + Math.floor((Y + 0.5) / c.py)), row = Y * OW;
    if (sy === last) { dst.copyWithin(row, row - OW, row); continue; }
    last = sy;
    const from = sy * W;
    for (let X = 0; X < OW; X++) dst[row + X] = src[from + mapX[X]];
  }
  return dst;
}
