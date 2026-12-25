"""Offline regressions for the contracts around the paid Gemini boundary."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from PIL import Image
import aesthetic_gate as gate
from agy_node import digest, parse_output
from creative_architect import design_once


class GateBoundary(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.verify = self.dir/'verify.json'
        self.verify.write_text(json.dumps(dict(ok=True,gates=dict.fromkeys(gate.PLAYABLE,True))))
        self.qa = self.dir/'qa.json'
        self.video = self.dir/'test.mp4'
        self.video.write_bytes(b'offline fixture')
        self.sheet = self.dir/'contact.png'
        Image.new('RGB',(500,200)).save(self.sheet)
        self.write_qa()

    def write_qa(self):
        self.qa.write_text(json.dumps(dict(ok=True,video=str(self.video),sha256=digest(self.video),
            contact_sheet_sha256=digest(self.sheet),checks={k:{'pass':True} for k in gate.CHECKS})))

    def review(self, attempt=0):
        return gate.review(self.dir/'staging',self.verify,[self.qa],[self.sheet],attempt)

    @patch('aesthetic_gate.invoke')
    def test_hash_and_hard_gates_prevent_calls(self, provider):
        original = self.sheet.read_bytes()
        self.sheet.write_bytes(b'tampered')
        self.assertEqual(self.review()['status'],'HARD_QA_FAILED')
        self.sheet.write_bytes(original)
        self.verify.write_text('{"ok":false}')
        self.assertEqual(self.review()['status'],'HARD_QA_FAILED')
        provider.assert_not_called()

    @patch('aesthetic_gate.invoke', return_value={'api_calls':1,'result':{'reviews':[]}})
    def test_no_pixels_no_score(self, provider):
        receipt = self.review()
        self.assertEqual(receipt['status'],'AESTHETIC_GATE_SKIPPED')
        self.assertNotIn('result',receipt)
        self.assertTrue(self.review()['cached'])
        self.assertEqual(provider.call_count,1)

    @patch('aesthetic_gate.grade', return_value={'status':'REVISE','api_calls':1})
    def test_remediation_budget_survives_replay(self, provider):
        self.assertEqual(self.review(1)['api_calls'],0)
        for attempt in range(3):
            self.assertEqual(self.review(attempt)['status'],'REVISE')
            self.assertTrue(self.review(attempt)['cached'])
        self.assertTrue(self.review(2)['needs_human_review'])
        self.assertEqual(self.review(3)['api_calls'],0)
        self.assertEqual(provider.call_count,3)

    @patch('creative_architect.design',return_value={'status':'CREATIVE_ARCHITECT_UNAVAILABLE','api_calls':1})
    def test_creative_replay_never_calls_twice(self, provider):
        output = self.dir/'design.json'
        self.assertEqual(design_once('A',output), design_once('A',output))
        with self.assertRaises(ValueError):
            design_once('B',output)
        self.assertEqual(provider.call_count,1)

    def test_official_json_envelope(self):
        schema = {'type':'object','properties':{'a':{'type':'integer'}},'required':['a']}
        self.assertEqual(parse_output('{"status":"SUCCESS","structured_output":{"a":1}}',schema),{'a':1})
        with self.assertRaises(ValueError):
            parse_output('{"status":"SUCCESS","response":"a"}',schema)
        with self.assertRaises(ValueError):
            parse_output('{"status":"ERROR","structured_output":{"a":1}}',schema)


if __name__ == '__main__':
    unittest.main()
