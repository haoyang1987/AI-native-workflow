// Freeze local inputs once and verify the same HTML that was built.
import {readFile, writeFile, mkdir, realpath} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {join, resolve} from 'node:path';
import {parseArgs} from 'node:util';
import {createHash} from 'node:crypto';

const {values, positionals} = parseArgs({allowPositionals:true, options:{
  project:{type:'string'}, spec:{type:'string'}, plan:{type:'boolean'}
}});
const [variant, output] = positionals;
const skins = {
  ember: {},
  frost: {style:'frost', name:'Frost Watch', hero:'#19bdf0', road:'#544974', gate:'#a0eaff'},
  sunset: {name:'Sunset Watch', hero:'#246cff', road:'#945848', gate:'#4effc3'}
};
const custom = variant === 'custom';
if (positionals.length!==2 || (custom ? !(values.project && values.spec)
    : (!Object.hasOwn(skins,variant) || values.project || values.spec))) {
  throw Error('Use custom OUT --project DIR --spec FILE, or ember|frost|sunset OUT');
}
const project = await realpath(custom ? values.project : fileURLToPath(new URL('../../examples/k2-007p01/', import.meta.url)));
const source = await realpath(custom ? values.spec : join(project,'game.spec.json'));
const raw = await readFile(source);
const spec = JSON.parse(raw);
if (!spec.id || !spec.skin || !spec.rules || !Number.isInteger(spec.seed)) throw Error('Invalid gameplay spec');
if (!custom) Object.assign(spec.skin, skins[variant]);
const dir = resolve(output), specPath = join(dir,'game.spec.json'), htmlPath = join(dir,'index.html');
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
const effective = custom ? raw : Buffer.from(JSON.stringify(spec,null,2));
const facts = {variant, project, source, source_sha256:sha(raw), spec_sha256:sha(effective),
  rules_sha256:sha(await readFile(join(project,'rules.js')))};
if (custom) await mkdir(dir,{recursive:false});
else await mkdir(dir,{recursive:true});
await writeFile(join(dir,'inputs.json'),JSON.stringify(facts,null,2),{flag:'wx'});
if (values.plan) {
  console.log(JSON.stringify({...facts, built:false}));
} else {
  const {pack} = await import('../playable-core/build.mjs');
  const {verify} = await import('../playable-verify/cli.mjs');
  await writeFile(specPath,effective,{flag:'wx'});
  const build = await pack(project,{specPath,out:htmlPath});
  const report = await verify(project,{specPath,htmlPath});
  if (sha(await readFile(join(project,'rules.js'))) !== facts.rules_sha256 ||
      sha(await readFile(specPath)) !== facts.spec_sha256) throw Error('Inputs changed during build');
  await writeFile(join(dir,'verify.json'),JSON.stringify(report,null,2),{flag:'wx'});
  console.log(JSON.stringify({ok:report.ok, variant, bytes:build.bytes, stateSha:report.replay.stateSha[0]}));
  if (!report.ok) process.exitCode=1;
}
