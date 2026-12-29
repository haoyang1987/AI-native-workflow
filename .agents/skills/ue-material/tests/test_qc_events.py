"""脱机回归。四帧两枪，第一枪命中，第二枪未命中。"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL))

from ue_mat_lib import qc, qc_rules


def fixture():
    frames = [dict(f=f, red_back=0, blue_back=0, blue=2, spread_cm=10, left_pct=50,
                   fire=f % 2, stopped=0, no_pair=0, empty_attack=0, front_cm=f,
                   white_span_px=5, truck_visible=True, top=25, bottom=75,
                   delta_luma=30, bad_gun=0, muzzle_cm=0) for f in range(4)]
    shots = [dict(shot_id=f, shooter='hero', fire_frame=f, attack_frame=f,
                  muzzle_frame=f, tracer_frame=f, hits=[]) for f in (1, 3)]
    shots[0]['hits'].append(dict(target='enemy', hit_frame=2, feedback=['spark'],
                                 feedback_frame=3, death_frame=None))
    return dict(
        n=4, fps=2, frames=frames, shots=shots, unhit=0, shrink_exits=0, tail_frames=1,
        gates=[dict(frame=0, gate=2, entered=1, actual=2)],
        segments=[dict(start=0, end=4, dy=1, ref_dy=1, visible=2, ref_visible=2, lanes=[1, 1, 1])],
        ai=dict(split=False, white_band=False, recognition_s=1),
        spec=dict(combat_end=4, waves=[[1, 2]], safe=[10, 80], min_hold_s=0.5, max_muzzle_cm=1,
                  global_scale=1, original_paths=[], min_retained=4, max_feedback_frames=1),
        assets=dict(scales=[[1, 1, 1]], global_scale=1, building_meshes=['house'],
                    material_paths=['stone'], batch_tint_count=0, retained_objects=4, post_2d_count=0),
    )


def checks(data):
    return {c['id']: c['status'] for c in qc_rules.measure(data)}


class CombatEventTests(unittest.TestCase):
    def test_complete_and_numbered(self):
        report, md, _ = qc.run_check(fixture(), {})
        self.assertEqual(report['verdict'], 'PASS', md)
        self.assertEqual(report['qc_rule_ids'], [])
        self.assertEqual(set(qc_rules.RULE_IDS), set(qc_rules.BUILTIN_QUESTIONS))
        for row in report['checks']:
            self.assertRegex(row['rule_id'], r'^(CP|UE)-[0-9]{2}\Z')
            self.assertIn(f"|{row['id']}|{row['rule_id']}|", md)

    def test_each_shot_and_target_even_with_ai_fields(self):
        data = fixture()
        data['shots'][1]['tracer_frame'] = 2
        hit = data['shots'][0]['hits'][0]
        data['shots'][0]['hits'].append(dict(hit, target='second', feedback=[], death_frame=2))
        report, md, _ = qc.run_check(data, {})
        self.assertEqual(report['verdict'], 'FAIL')
        self.assertEqual(report['qc_rule_ids'], ['UE-16', 'UE-15', 'UE-15'])
        for label in ('Q28/UE-16', 'Q29/UE-15', 'Q30/UE-15', 'hits[1]', 'shots[1]'):
            self.assertIn(label, md)

    def test_alignment_and_tolerance(self):
        data = fixture()
        hit = data['shots'][0]['hits'][0]
        for field, value in [('hit_frame', 0), ('feedback_frame', 1), ('death_frame', 2)]:
            with self.subTest(field=field):
                original = hit[field]
                hit[field] = value
                self.assertEqual(checks(data)['Q30'], 'FAIL')
                hit[field] = original
        data['spec']['max_feedback_frames'] = 0
        self.assertEqual(checks(data)['Q30'], 'FAIL')
        hit.update(feedback_frame=2, death_frame=2, feedback=['reaction', 'flash'])
        self.assertEqual(checks(data)['Q30'], 'PASS')

    def test_shot_count_mismatch_and_duplicate(self):
        data = fixture()
        data['shots'][1]['shot_id'] = 1
        self.assertEqual(checks(data)['Q28'], 'FAIL')
        data['shots'].pop()
        self.assertEqual(checks(data)['Q28'], 'FAIL')

    def test_missing_or_malformed_evidence_never_passes(self):
        for key, value, expected in [
            ('shot_id', '', 'Q28'), ('attack_frame', True, 'Q28'), ('muzzle_frame', 4, 'Q28'),
            ('hits', None, 'Q29'), ('hits', [], 'Q30'), ('target', '', 'Q29'), ('feedback', 'spark', 'Q29'),
            ('feedback_frame', -1, 'Q30'), ('death_frame', False, 'Q30'), ('max_feedback_frames', None, 'Q30'),
        ]:
            with self.subTest(key=key, value=value):
                data = fixture()
                shot = data['shots'][0]
                record = data['spec'] if key in data['spec'] else shot if key in shot else shot['hits'][0]
                record[key] = value
                self.assertEqual(checks(data)[expected], qc_rules.UNKNOWN)
                self.assertEqual(qc.run_check(data, {})[0]['verdict'], 'INCOMPLETE')

    def test_no_feedback_and_broken_export(self):
        data = fixture()
        data['shots'][0]['hits'][0]['feedback'] = []
        rows = checks(data)
        self.assertEqual(rows['Q29'], 'FAIL')
        self.assertEqual(rows['Q30'], qc_rules.UNKNOWN)
        data['spec']['combat_end'] = None
        data['frames'][1]['fire'] = '1'
        self.assertEqual(checks(data)['Q28'], qc_rules.UNKNOWN)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'events.json'
            path.write_text('{', encoding='utf-8')
            with self.assertRaisesRegex(qc.QcInputError, 'UE-20'):
                qc.load_inputs(events=path)

    def test_legacy_inputs_and_external_questions(self):
        data = fixture()
        del data['shots']
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'questions.md'
            path.write_text('| Q09 | 旧空播检查 | 动作 | 脚本 | 0 次 |\n', encoding='utf-8')
            qc_rules.set_questions_file(path)
            self.addCleanup(qc_rules.set_questions_file, None)
            report, md, _ = qc.run_check(data, {})
            self.assertIn('旧空播检查', md)
            self.assertEqual(report['counts'][qc_rules.UNKNOWN], 3)
            self.assertEqual(report['verdict'], 'INCOMPLETE')
            data['frames'][0]['empty_attack'] = 1
            data['assets']['retained_objects'] = 0
            data['segments'][0]['dy'] = 2
            report, md, _ = qc.run_check(data, {})
            self.assertEqual(report['qc_rule_ids'], ['UE-23', 'UE-16', 'UE-06'])
            self.assertIn('Q24/UE-06', md)

    def test_non_shooting_needs_explicit_consistent_evidence(self):
        data = fixture()
        data['spec']['shooting'] = False
        self.assertEqual(checks(data)['Q28'], 'FAIL')
        data['shots'] = []
        self.assertEqual(checks(data)['Q28'], 'FAIL')
        for frame in data['frames']:
            frame['fire'] = 0
        report, md, _ = qc.run_check(data, {})
        self.assertEqual(report['verdict'], 'PASS', md)
        self.assertEqual(report['counts']['N/A'], 8)
        data['frames'][1]['empty_attack'] = 1
        self.assertEqual(checks(data)['Q09'], 'FAIL')
        del data['frames'][0]['fire']
        self.assertEqual(checks(data)['Q28'], qc_rules.UNKNOWN)

    def test_cli_split_events_and_written_report(self):
        data = fixture()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            shots = data.pop('shots')
            (path / 'qc_input.json').write_text(json.dumps(data), encoding='utf-8')
            (path / 'events.json').write_text(json.dumps(dict(shots=shots)), encoding='utf-8')
            result = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(SKILL / 'ue_mat.py'),
                                     'qc', 'check', '--run-dir', tmp, '--report-dir', tmp],
                                    capture_output=True, encoding='utf-8')
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn('|Q28|UE-16|开火同步|PASS|', (path / 'qc_report.md').read_text(encoding='utf-8'))
            report = json.loads((path / 'qc_report.json').read_text(encoding='utf-8'))
            self.assertEqual(report['verdict'], 'PASS')
