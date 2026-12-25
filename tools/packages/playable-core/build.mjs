import {build} from 'esbuild';
import {readFile,writeFile,mkdir,rename} from 'node:fs/promises';
import {resolve,join,basename,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=fileURLToPath(new URL('../../../',import.meta.url));
export async function pack(example,{specPath,out}={}) {
  const dir=resolve(example), spec=JSON.parse(await readFile(specPath||join(dir,'game.spec.json'),'utf8'));
  const assets={};
  for (const key of spec.assets||[]) {
    if(!/^[a-z][a-z0-9-]*$/.test(key)) throw Error('Invalid asset key');
    const binary=await readFile(join(root,'tools/packages/asset-pack/dist',key+'.glb'));
    assets[key]='data:model/gltf-binary;base64,'+binary.toString('base64');
  }
  const entry=[
    'import {start} from '+JSON.stringify(join(root,'tools/packages/playable-core/runtime.js')),
    'import * as rules from '+JSON.stringify(join(dir,'rules.js')),
    'start('+JSON.stringify(spec)+',rules,'+JSON.stringify(assets)+').catch(e=>{document.body.textContent=e.message;console.error(e)})'
  ].join(';\n');
  const result=await build({stdin:{contents:entry,resolveDir:root},bundle:true,write:false,
    minify:true,format:'iife',target:'es2020',treeShaking:true,legalComments:'none'});
  const js=result.outputFiles[0].text.replace(/<\/script/gi,'<\\/script');
  const title=String(spec.title||basename(dir)).replace(/[<>&]/g,'');
  const html='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover"><title>'+title+'</title><style>*{box-sizing:border-box}html,body,canvas{margin:0;width:100%;height:100%;display:block;overflow:hidden;background:#18232b;touch-action:none}</style><canvas aria-label="'+title.replaceAll('"','')+'"></canvas><script>'+js+'</script></html>';
  out=resolve(out||join(dir,'dist/index.html'));
  await mkdir(dirname(out),{recursive:true});
  const tmp=out+'.'+process.pid+'.tmp';
  await writeFile(tmp,html);await rename(tmp,out);
  return {example:basename(dir),out,bytes:Buffer.byteLength(html)};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  const [example,specPath,out]=process.argv.slice(2);
  for(const p of example?[example]:['tools/examples/006-rift-alley-rescue','tools/examples/k2-007p01'])
    console.log(JSON.stringify(await pack(p,{specPath,out})));
}
