import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import { prepare } from './publish.mjs';
import { stageRules } from './stage-rules.mjs';
import { redact } from './redact.mjs';

function fixture(t) {
  const root = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'rules-only-')));
  t.after(() => fs.rmSync(root, { recursive: true, force: true }));
  fs.mkdirSync(path.join(root, 'docs/orchestration'), { recursive: true });
  fs.mkdirSync(path.join(root, 'docs/data'), { recursive: true });
  const names = ['AGENTS.md','docs/workflow.md','docs/orchestration/roles.md',
    'docs/orchestration/weekly-runbook.md','docs/data/projects.md',
    'docs/data/weekly-pull.md','docs/data/material-matching.md'];
  for (const name of names) fs.writeFileSync(path.join(root, name), '# Title\n');
  fs.writeFileSync(path.join(root, 'AGENTS.md'), '[See](docs/data/material-matching.md)\n[local](http://localhost/)\n');
  return {root, first: path.join(root,'output/a'), second: path.join(root,'output/b')};
}

test('only repository inputs are needed and identical projections produce no patches', t => {
  const {root,first,second} = fixture(t);
  assert.deepEqual(stageRules(first, root), { rules: 7, index: 1 });
  assert.throws(() => stageRules(first, root), /EEXIST/);
  stageRules(second, root);
  const text = fs.readFileSync(path.join(first, '70-AI事项/工作流规则/工作台项目规则.md'), 'utf8');
  assert.ok(text.includes('编号匹配|See') && text.includes('REDACTED_LOOPBACK_URL'));
  assert.ok(!text.includes(root));
  const plan = prepare({source: second, vault: first});
  assert.equal(plan.changed, 0);
  assert.equal(plan.files, 8);
});
test('an absent required source, symlink or escaped output cannot stage a partial batch', t => {
  const {root, first} = fixture(t);
  assert.throws(() => stageRules(path.join(root, 'outside'), root), /PATH_SCOPE/);
  const rel = path.join(root,'docs/orchestration/weekly-runbook.md');
  fs.unlinkSync(rel);
  assert.throws(() => stageRules(first, root), /INVALID_PATH/);
  assert.ok(!fs.existsSync(first));
  fs.symlinkSync(path.join(root,'AGENTS.md'), rel);
  assert.throws(() => stageRules(first, root), /INVALID_PATH/);
  assert.ok(!fs.existsSync(first));
});
test('redaction protects nested fields, inline assignments and private URLs', () => {
  const synthetic = ['fixture', 'only'].join('-');
  const out = redact({keep: 'normal', password: synthetic, items: [
    'api_key=' + synthetic, 'Bearer ' + synthetic, 'https://example.invalid/?token=' + synthetic,
    'https://example.invalid/config/' + synthetic, 'http://127.0.0.1/' + synthetic,
    '-----BEGIN PRIVATE KEY-----\n' + synthetic + '\n-----END PRIVATE KEY-----',
  ]});
  assert.ok(!JSON.stringify(out).includes(synthetic));
  assert.equal(out.keep, 'normal');
});
