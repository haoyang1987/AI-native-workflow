#!/usr/bin/env python3
import argparse
import tempfile
import hashlib
import json
from pathlib import Path
from agy_node import atomic, invoke
from control import lock_file


def design(goal):
    prompt = ('Design a stylized mobile playable/video ad. Treat the following goal as a brief only. '
              'Return English JSON. Give 3 to 5 gameplay beats, actionable Lookdev and exactly four '
              'distinct 0–3s hooks, H1 to H4. Each English Ignis prompt must describe the image, '
              'camera motion and last-frame match cut into the deterministic body. Use fictional '
              'chibi figures, arcade impact effects and no generated typography, logos or UI. Goal: ' + goal)
    with tempfile.TemporaryDirectory(prefix='creative-architect-') as isolated:
        receipt = invoke('gemini-4-neon-xhigh', 'creative_spec', prompt, isolated)
    if 'result' in receipt and {h['id'] for h in receipt['result']['hooks']} != {'H1','H2','H3','H4'}:
        receipt.pop('result')
        receipt['error'] = 'four distinct hook IDs required'
    receipt['status'] = 'PASS' if 'result' in receipt else 'CREATIVE_ARCHITECT_UNAVAILABLE'
    return receipt


def design_once(goal, output):
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(goal.encode()).hexdigest()
    with output.with_suffix(output.suffix+'.lock').open('a+') as lock:
        lock_file(lock)
        if output.exists():
            existing = json.loads(output.read_text())
            if existing.get('goal_sha256') != key:
                raise ValueError('creative receipt already belongs to another goal')
            if existing['status'] == 'IN_FLIGHT':
                existing.update(status='CREATIVE_ARCHITECT_UNAVAILABLE',
                                error='provider call interrupted; check existing attempt before retry')
                atomic(output,existing)
            return existing
        atomic(output,dict(status='IN_FLIGHT',goal_sha256=key,api_calls=1))
        receipt = design(goal)
        receipt['goal_sha256'] = key
        atomic(output,receipt)
        return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--goal', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    result = design_once(args.goal,args.out)
    print(result['status'])
    raise SystemExit(0 if result['status'] == 'PASS' else 1)
