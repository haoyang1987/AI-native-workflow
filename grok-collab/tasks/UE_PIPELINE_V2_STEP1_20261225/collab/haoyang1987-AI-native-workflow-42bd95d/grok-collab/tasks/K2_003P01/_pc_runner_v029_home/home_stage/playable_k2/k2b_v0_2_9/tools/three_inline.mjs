// Convert three.core.min.js + three.module.min.js (ESM) into one classic script that sets globalThis.THREE.
// Owned by Web (box). Do not edit.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
const spec = (s) => s.split(',').map((p) => p.trim()).filter(Boolean).map((p) => { const m = p.split(/\s+as\s+/); return [m[0], m[1] || m[0]]; });
export function threeInline(root) {
  const dir = join(root, 'node_modules', 'three', 'build');
  let core = readFileSync(join(dir, 'three.core.min.js'), 'utf8');
  let mod = readFileSync(join(dir, 'three.module.min.js'), 'utf8');
  const ce = [...core.matchAll(/export\s*\{([^}]*)\}\s*;?/g)];
  if (ce.length !== 1) throw new Error('core export count ' + ce.length);
  core = core.replace(ce[0][0], 'return {' + spec(ce[0][1]).map(([l, e]) => e + ':' + l).join(',') + '};');
  const im = [...mod.matchAll(/import\s*\{([^}]*)\}\s*from\s*["']\.\/three\.core\.min\.js["']\s*;?/g)];
  if (im.length !== 1) throw new Error('module import count ' + im.length);
  mod = mod.replace(im[0][0], 'const {' + spec(im[0][1]).map(([e, l]) => e + ':' + l).join(',') + '}=__core;');
  mod = mod.replace(/export\s*\{[^}]*\}\s*from\s*["']\.\/three\.core\.min\.js["']\s*;?/g, '');
  const me = [...mod.matchAll(/export\s*\{([^}]*)\}\s*;?/g)];
  if (me.length !== 1) throw new Error('module export count ' + me.length);
  mod = mod.replace(me[0][0], 'return Object.assign({},__core,{' + spec(me[0][1]).map(([l, e]) => e + ':' + l).join(',') + '});');
  if (/\bimport\s*[{(]|\bexport\s*\{/.test(core + mod)) throw new Error('leftover ESM syntax');
  return '(function(){"use strict";const __core=(function(){' + core + '})();globalThis.THREE=(function(){' + mod + '})();})();';
}
