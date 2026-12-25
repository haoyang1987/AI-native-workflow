"""Offline regressions for the four-submission ceiling. No provider traffic."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import threading
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ignis_hooks as hooks


class Budget(unittest.TestCase):
    def test_disconnect_does_not_resubmit_and_partial_files_survive(self):
        with TemporaryDirectory() as tmp:
            directory=Path(tmp)
            barrier=threading.Barrier(4)
            submitted=[]
            def cli(*args,timeout):
                if args[0]=='models':
                    model=args[2]
                    if model==hooks.MODEL:
                        return 0,{'model':{'duration':{'min':4,'max':30},'aspect_ratios':['9:16']}},''
                    return 1,{},'invalid material contract'
                if '--no-wait' in args:
                    i=next(i for i,p in enumerate(hooks.PROMPTS) if args[1].startswith(p))
                    submitted.append(i)
                    barrier.wait(timeout=5)
                    return (1,{},'connection lost') if i==0 else (0,{'task_id':f't{i}'},'')
                self.assertIn('--wait',args)
                (Path(args[-2])/'saved.mp4').write_bytes(b'fixture')
                return 0,{'status':'completed','result':{'successful':[{'file_id':'saved.mp4','draft_task_id':'t'}]}},''
            with patch.object(hooks,'command',side_effect=cli), patch.object(hooks,'authorize') as checks:
                for _ in range(2):
                    manifest=hooks.generate(directory,None,'4x4s-draft-once')
                    rows=json.loads(manifest.read_bytes())
                    self.assertTrue(hooks.unresolved(directory))
                    self.assertIsNone(rows[0])
                    self.assertEqual([r['id'] for r in rows[1:]],['H2','H3','H4'])
            self.assertEqual(sorted(submitted),[0,1,2,3])
            self.assertEqual([c.args[0] for c in checks.call_args_list], [0,1,1,1,1,0])
            self.assertEqual(json.loads((directory/'H1/receipt.json').read_bytes())['status'],'submission_unconfirmed')


if __name__=='__main__':
    unittest.main()
