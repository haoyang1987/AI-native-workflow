"""Hermetic checks for measurement and the scope of production, no rendering."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
sys.path[:0] = [str(TOOLS), str(TOOLS/'media')]
from experiment import reconcile
from plan import build, DEFAULT


class OutputProfile(unittest.TestCase):
    """Frame rate comes from the template; sizes have defaults the template can override."""
    def test_defaults_without_template(self):
        from qa import output_profile
        p = output_profile()
        self.assertEqual(p['fps'], 60)
        self.assertEqual(p['sizes']['9x16'], (1080, 1920))
        self.assertEqual(p['sizes']['4x5'], (1080, 1350))

    def test_template_overrides_fps_and_adds_sizes(self):
        from qa import output_profile
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)/'template.json'
            t.write_text(json.dumps({'output': {'fps': 30, 'sizes': {'9x16': [720, 1280], '2x3': [1080, 1620]}}}),
                         encoding='utf-8')
            p = output_profile(t)
            self.assertEqual(p['fps'], 30)
            self.assertEqual(p['sizes']['9x16'], (720, 1280))
            self.assertEqual(p['sizes']['2x3'], (1080, 1620))
            self.assertEqual(p['sizes']['4x5'], (1080, 1350))

    def test_rejects_bad_values(self):
        from qa import output_profile, parse_size, inspect
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)/'template.json'
            for bad in ({'fps': 0}, {'fps': 29.97}, {'sizes': {'9x16': [1079, 1920]}}):
                t.write_text(json.dumps({'output': bad}), encoding='utf-8')
                with self.assertRaises(ValueError):
                    output_profile(t)
            with self.assertRaises(ValueError):
                parse_size('1080x1921')
            with self.assertRaises(ValueError):
                inspect(Path(tmp)/'x.mp4', '7x9', Path(tmp)/'out', {0.0: 'GO'})


class Measurements(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads((HERE/'synthetic.json').read_bytes())
        self.a, self.b = self.doc['sources']

    def calculate(self):
        return reconcile(json.dumps(self.doc).encode())

    def test_reconcile(self):
        data = self.calculate()
        self.assertEqual(data['status'], 'aligned')
        self.assertEqual(data['learning']['status'], 'pending')
        t = data['total']
        self.assertEqual([t[k] for k in ('cost','roi_d3','roi_d30','multiplier','retention_d3')],
                         ['30','1.5','3','2','0.2'])
        self.assertEqual(len(data['observations']), 2)

    def test_duplicate_observation(self):
        self.b['rows'][0] = self.b['rows'][1]
        with self.assertRaises(ValueError):
            self.calculate()

    def test_conflict_with_equal_totals(self):
        self.b['rows'][0]['cost'] += 1
        self.b['rows'][1]['cost'] -= 1
        result = self.calculate()
        self.assertEqual(result['status'], 'conflict')
        self.assertNotIn('total', result)

    def test_incomplete(self):
        self.b['rows'].pop()
        self.assertEqual(self.calculate()['status'], 'truncated')
        self.b['row_count'] = 1
        self.assertEqual(self.calculate()['status'], 'incomplete')

    def test_receipts(self):
        for field, value, state in [('timezone','UTC','scope_mismatch'),('definition','v2','scope_mismatch'),
                                    ('truncated',True,'truncated'),('status','error','failed'),
                                    ('business_scope','PC','route_blocked'),('route','K2','route_blocked')]:
            old = self.b[field]
            self.b[field] = value
            self.assertEqual(self.calculate()['status'], state)
            self.b[field] = old

    def test_immature(self):
        for s in self.doc['sources']:
            s['as_of'] = '2026-10-07'
            for r in s['rows']:
                r['revenue_d30'] = None
        result = self.calculate()
        self.assertEqual(result['status'], 'immature')
        self.assertEqual(result['total']['roi_d3'], '1.5')
        self.assertIsNone(result['total']['multiplier'])
        self.assertIsNone(result['total']['roi_d30'])

    def test_routes(self):
        for row in (self.doc, self.a, self.b):
            row['project_key'] = 'K2'
        self.a['route'] = 'K2'
        self.assertEqual(self.calculate()['status'], 'route_blocked')
        self.doc['sources'].pop()
        self.assertEqual(self.calculate()['status'], 'single_source')
        self.doc['project_key'] = self.a['project_key'] = self.a['route'] = 'neo'
        self.assertEqual(self.calculate()['status'], 'route_blocked')

    def test_outcomes(self):
        for outcome in ('win','loss','invalid','insufficient'):
            self.doc['decision']['outcome'] = outcome
            self.assertEqual(self.calculate()['decision']['outcome'], outcome)
        self.doc['decision']['outcome'] = 'approved'
        with self.assertRaises(ValueError):
            self.calculate()

    def test_same_source_cannot_prove_agreement(self):
        self.b['evidence_ref'] = self.a['evidence_ref']
        self.assertEqual(self.calculate()['status'], 'not_independent')

    def test_explicit_scope(self):
        self.doc['business_scope'] = ''
        with self.assertRaises(ValueError):
            self.calculate()


class Production(unittest.TestCase):
    def test_scope(self):
        self.assertEqual(len({j['id'] for j in build()['jobs']}),48)
        self.assertEqual(len(build('preview')['jobs']),12)
        selected = build('selected',['H1-close'])
        self.assertEqual(len(selected['jobs']),4)
        self.assertEqual(selected['body_stories'],['close','rush'])
        for args in [('preview',['H1-rush']),('selected',[]),('selected',['H1-fake']),
                     ('selected',['H1-close','H1-close'])]:
            with self.assertRaises(ValueError):
                build(*args)

    def test_review_scope(self):
        palette = {k:'#012abc' for k in ('road','hero','energy_blue','energy_red','key_light','hud','cta')}
        receipt = dict(status='PASS',result=dict(lookdev=dict(palette=palette),
            beats=[dict(beat='t0',player_action='tap',feedback='light')],
            hooks=[dict(id=f'H{h}',opening='first',turn='turn',handoff='takeover') for h in range(1,5)]))
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)/'creative.json'
            target.write_text(json.dumps(receipt), encoding='utf8')
            a = build(creative=target)
            self.assertEqual(a['automated'], ['lookdev.palette'])
            receipt['result']['hooks'][1]['handoff'] = 'changed'
            target.write_text(json.dumps(receipt), encoding='utf8')
            b = build(creative=target)
            self.assertEqual([j['id'] for j,k in zip(a['jobs'],b['jobs']) if j != k],
                             [j['id'] for j in a['jobs'] if j['id'].startswith('H2-')])

    def test_selected_receipts(self):
        # Synthetic bytes exercise integrity and coverage, never media quality.
        from qa import digest, SIZES, write
        from verify_matrix import audit, CHECKS
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            chosen = ['H2-rally']
            plan = build('selected', chosen)
            write(root/'matrix-plan.json', plan)
            (root/'input.spec.json').write_bytes(DEFAULT.read_bytes())
            verify = root/'verify.json'
            write(verify, dict(ok=True, project='k2-007a01-rally', replay={'stateSha':['1','1']}))
            items = []
            for job in plan['jobs']:
                h, story, rig, lang = job['args']
                name = job['id']
                video, qa = root/(name+'.sample'), root/(name+'.json')
                video.write_text(name, encoding='utf8')
                checks = {k:{'pass':True} for k in CHECKS}
                checks['format']['size'] = list(SIZES[rig])
                checks['cadence']['frames'] = 1200
                checks['ocr']['samples'] = [{'pass':True}] * 5
                write(qa, dict(ok=True, sha256=digest(video), contact_sheet_sha256=digest(video), checks=checks))
                items.append(dict(id=name, master=chosen[0], story=story, rig=rig, lang=lang, ok=True,
                                  verify=str(verify), path=str(video), qa=str(qa), contact_sheet=str(video),
                                  sha256=digest(video), hook={'path':str(video),'sha256':digest(video)}))
            write(root/'matrix.json',dict(items=items,scope='selected',plan_sha256=digest(root/'matrix-plan.json')))
            self.assertTrue(audit(root,'selected',chosen)['ok'])
            with self.assertRaises(ValueError):
                audit(root)
            video.write_bytes(b'changed')
            self.assertFalse(audit(root,'selected',chosen)['ok'])

    def test_variant_spec(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/'bundle'
            args = [sys.executable, '-B', str(TOOLS/'workflow'), 'variant', 'custom', str(dest),
                    '--project', str(DEFAULT.parent), '--spec', str(DEFAULT), '--plan']
            out = subprocess.run(args, capture_output=True, check=True)
            self.assertFalse(json.loads(out.stdout)['built'])
            info = json.loads((dest/'inputs.json').read_bytes())
            self.assertEqual(info['spec_sha256'], build()['spec_sha256'])
            self.assertNotEqual(subprocess.run(args, capture_output=True).returncode,0)
            self.assertNotEqual(subprocess.run(args[:6]+['--plan'], capture_output=True).returncode,0)

    def test_asset_pack_runs_through_python(self):
        # Windows cannot execute the extensionless k2-asset-pack script directly.
        text = (TOOLS/'workflow').read_text(encoding='utf-8')
        self.assertIn("'asset-pack':[sys.executable,str(ROOT/'tools/packages/asset-pack/k2-asset-pack')]", text)
        self.assertNotIn("'asset-pack':[str(ROOT/'tools/packages/asset-pack/k2-asset-pack')]", text)


if __name__ == '__main__':
    unittest.main()
