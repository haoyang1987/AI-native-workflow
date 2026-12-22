import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { allowed, hash, makePatch, prepare, defaultVault } from './publish.mjs';
const name='70-AI事项/工作流规则/索引.md';
function setup(t) {
  const root=fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(),'obs-publish-')));
  t.after(()=>fs.rmSync(root,{recursive:true,force:true}));
  const source=path.join(root,'source'),vault=path.join(root,'vault');
  fs.mkdirSync(path.dirname(path.join(source,name)),{recursive:true});
  fs.mkdirSync(vault); fs.writeFileSync(path.join(source,name),'# New\n');
  return {root,source,vault};
}
test('only scoped markdown targets are allowed',()=>{
  assert.equal(allowed(name),true);
  for(const x of ['../bad.md','70-AI事项/议题记录/../bad.md','50-重点专项/other.md','70-AI事项/议题记录/state.json']) assert.equal(allowed(x),false);
});
test('historical records stay in the manifest but cannot be published again', t => {
  const x=setup(t), old='70-AI事项/议题记录/索引.md';
  const manifest = { [old]: hash('# archived\n') };
  assert.equal(allowed(old), false);
  assert.equal(prepare({...x,manifest}).entries[old], manifest[old]);
  fs.mkdirSync(path.dirname(path.join(x.source,old)),{recursive:true});
  fs.writeFileSync(path.join(x.source,old), '# rejected\n');
  assert.throws(()=>prepare({...x,manifest}), /SOURCE_SCOPE/);
});
test('new files and unchanged repeat are safe',t=>{
  const x=setup(t);assert.equal(prepare(x).changed,1);
  fs.mkdirSync(path.dirname(path.join(x.vault,name)),{recursive:true});
  fs.writeFileSync(path.join(x.vault,name),'# New\n');
  assert.equal(prepare(x).changed,0);
});
test('user changes rejected, explicitly reviewed original accepted',t=>{
  const x=setup(t);fs.mkdirSync(path.dirname(path.join(x.vault,name)),{recursive:true});
  fs.writeFileSync(path.join(x.vault,name),'# Original\n');
  assert.throws(()=>prepare(x),/UNREVIEWED/);
  assert.equal(prepare({...x,reviewed:{[name]:hash('# Original\n')}}).changed,1);
});
test('symlink source and target rejected',t=>{
  const x=setup(t);fs.symlinkSync(path.join(x.source,name),path.join(x.source,'linked.md'));
  assert.throws(()=>prepare(x),/SYMLINK/);
  fs.unlinkSync(path.join(x.source,'linked.md'));fs.symlinkSync(x.source,path.join(x.vault,'70-AI事项'),'dir');
  assert.throws(()=>prepare(x),/SYMLINK/);
});
test('patch content is line prefixed',()=>{
  assert.ok(makePatch('/tmp/test.md',null,'*** End Patch\n').includes('+*** End Patch'));
  assert.equal(makePatch('/tmp/test.md','x\n','x\n'),'');
});
test('HOME keeps the original Mac vault path and accepts OBSIDIAN_VAULT',()=>{
  assert.equal(
    defaultVault({ HOME: '/Users/zhaohaoyang' }),
    '/Users/zhaohaoyang/Library/Mobile Documents/iCloud~md~obsidian/Documents/Haoyang的知识库/个人工作台',
  );
  assert.equal(defaultVault({ HOME: '/Users/zhaohaoyang', OBSIDIAN_VAULT: '/tmp/vault' }), '/tmp/vault');
  assert.equal(defaultVault({ HOME: '/Users/zhaohaoyang', OBSIDIAN_VAULT: './vault' }), path.resolve('./vault'));
});
