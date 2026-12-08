// The dashboard compiles and verifies the exact same frozen spec and HTML.
import {readFile, writeFile, mkdir} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {join, resolve} from 'node:path';
import {pack} from '../playable-core/build.mjs';
import {verify} from '../playable-verify/cli.mjs';
const [variant, output] = process.argv.slice(2);
const skins = {
  ember: {},
  frost: {style:'frost', name:'Frost Watch', hero:'#19bdf0', road:'#544974', gate:'#a0eaff'},
  sunset: {name:'Sunset Watch', hero:'#246cff', road:'#945848', gate:'#4effc3'}
};
if (!Object.hasOwn(skins, variant) || !output) throw Error('Expected ember, frost or sunset and an output directory');
const example = fileURLToPath(new URL('../../examples/k2-007p01/', import.meta.url));
const dir = resolve(output), specPath = join(dir,'game.spec.json'), htmlPath = join(dir,'index.html');
await mkdir(dir, {recursive:true});
const spec = JSON.parse(await readFile(join(example, 'game.spec.json')));
Object.assign(spec.skin, skins[variant]);
await writeFile(specPath, JSON.stringify(spec, null, 2));
const build = await pack(example, {specPath, out:htmlPath});
const report = await verify(example, {specPath, htmlPath});
await writeFile(join(dir, 'verify.json'), JSON.stringify(report, null, 2));
console.log(JSON.stringify({ok:report.ok, variant, bytes:build.bytes, stateSha:report.replay.stateSha[0]}));
if (!report.ok) process.exitCode=1;
