// @ts-check
// The browser of the page tools (capture_pixelcore.mjs, contact_sheet.mjs): headless Chrome on the real GPU.
// On Windows it draws through Vulkan: the same picture to the byte as Direct3D, but the shaders are ready in 3 seconds instead of 1 to 3 minutes
// (measured on the RTX 3050). Where Vulkan gives no hardware it goes on with Direct3D by itself.

import { launch, findChrome } from '../../pixelcore/scripts/harness.mjs';
import { useTmp } from './store.mjs';

export const GPUS = ['auto', 'vulkan', 'd3d11', 'hardware', 'gl', 'metal', 'swiftshader'];
const software = (/** @type {string} */ renderer) => /^$|none|swiftshader|llvmpipe|softpipe|software|microsoft basic render/i.test(renderer);

/**
 * @param {{ gpu?: string, allowSoftware?: boolean }} [o]
 * @returns {Promise<{ page: any, renderer: string, hardware: boolean }>} a blank page; the caller closes it
 */
export async function openBrowser({ gpu = 'auto', allowSoftware = false } = {}) {
  if (!GPUS.includes(gpu)) throw new Error(`--gpu ${gpu}: one of ${GPUS.join(' ')}`);
  const chrome = findChrome();
  if (!chrome) throw new Error('Chrome/Edge not found. Install Google Chrome or set CHROME=C:\\Path\\to\\chrome.exe');
  useTmp();
  const ways = gpu !== 'auto' ? [gpu] : process.platform === 'win32' ? ['vulkan', 'd3d11'] : ['hardware'];
  let seen = '';
  for (const way of allowSoftware ? [...ways, 'auto'] : ways) {
    /** @type {any} */ let page;
    try {
      page = await launch({ chrome, gpu: way, args: way === 'vulkan' ? ['--use-gl=angle'] : [], uncapped: true, watchBusy: false });
      await page.goto('about:blank');
      const renderer = await page.eval(`(() => {
        const gl = document.createElement('canvas').getContext('webgl2'), ext = gl && gl.getExtension('WEBGL_debug_renderer_info');
        return gl ? String(gl.getParameter(ext ? ext.UNMASKED_RENDERER_WEBGL : gl.RENDERER)) : 'none';
      })()`);
      if (!software(renderer) || (allowSoftware && renderer !== 'none' && way === 'auto')) return { page, renderer, hardware: !software(renderer) };
      seen += ` ${way}: ${renderer};`;
    } catch (e) { seen += ` ${way}: ${/** @type {Error} */ (e).message.split('\n')[0]};`; }
    await page?.close().catch(() => {});
  }
  throw new Error(`no hardware WebGL2 (${seen.trim()}). Check the GPU driver, or pass --allow-software for slow CPU testing.`);
}
