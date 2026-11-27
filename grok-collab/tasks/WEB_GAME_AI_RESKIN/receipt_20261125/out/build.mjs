import { createHash } from 'node:crypto';
import { build } from 'esbuild';
import { readFile, writeFile } from 'node:fs/promises';
const source = new URL('./src/', import.meta.url);
const codeHash = createHash('sha256');
for (const file of ['main.js','sim.js','input.js','bot.js','art.js','record.js','shell.html','style.css']) codeHash.update(await readFile(new URL(file,source)));
codeHash.update(await readFile(new URL('./package-lock.json',import.meta.url)));
const id = '006-v0.1-' + codeHash.digest('hex').slice(0,12);
const result = await build({
  entryPoints: [new URL('main.js', source).pathname],
  bundle: true, format: 'iife', platform: 'browser', target: 'es2022',
  minify: true, write: false, legalComments: 'inline',
  define: { '__BUILD_ID__':JSON.stringify(id), 'process.env.NODE_ENV': '"production"' }
});
const [template, css] = await Promise.all(['shell.html','style.css'].map(name => readFile(new URL(name, source),'utf8')));
const js = result.outputFiles[0].text.replace(/<\/script/gi, '<\\/script');
const licenses = await Promise.all(['NOTICE.txt','Three-MIT.txt','Apache-2.0.txt'].map(name =>
  readFile(new URL('./licenses/' + name,import.meta.url),'utf8')));
const html = template.replace('/*__INLINE_CSS__*/', () => css).replace('/*__INLINE_JS__*/', () => js)
  .replace('</html>', () => '<!-- Bundled component licenses\n' + licenses.join('\n').replace(/-->/g,'-- >') + '\n-->\n</html>');
await writeFile(new URL('./index.html', import.meta.url), html);
console.log('out/index.html', Buffer.byteLength(html), 'bytes');
