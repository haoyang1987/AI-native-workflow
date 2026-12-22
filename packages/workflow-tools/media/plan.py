"""Local plan only. Does not load encoders, invoke providers or render."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from titles import HOOKS, STORIES

HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parents[2] / 'examples/k2-007p01/game.spec.json'
RIGS = ('4x5', '9x16')
LANGS = ('EN', 'ZH')
MASTERS = {f'H{h+1}-{s}': (h, s) for h in range(len(HOOKS)) for s in STORIES}


def sha(value):
    return hashlib.sha256(value).hexdigest()


def signature(value):
    return sha(json.dumps(value, sort_keys=True, allow_nan=False).encode())


def build(scope='full', masters=None, creative=None, spec=None):
    if scope not in ('preview', 'selected', 'full') or bool(masters) != (scope == 'selected'):
        raise ValueError('Only selected scope requires a nonempty --masters list')
    names = list(masters or MASTERS)
    if len(set(names)) != len(names) or not set(names) <= MASTERS.keys():
        raise ValueError('Unknown or repeated master')
    raw = Path(spec or DEFAULT).read_bytes()
    base = json.loads(raw)
    if not (base.get('id') and isinstance(base.get('skin'), dict)
            and isinstance(base.get('rules'), dict) and type(base.get('seed')) is int):
        raise ValueError('Expected compatible gameplay spec')
    template = json.loads(DEFAULT.read_bytes())
    if not (base.get('tickHz') == template['tickHz'] and template['rules'].keys() <= base['rules'].keys()
            and base.get('controls') and base.get('view')):
        raise ValueError('Not compatible with the K2 story template')
    plan = dict(scope=scope, masters=names, backend='k2-007a01', spec_sha256=sha(raw),
                source_id=base['id'], creative_sha256=None, palette=None, jobs=[], review={})
    if creative:
        source = Path(creative).read_bytes()
        receipt = json.loads(source)
        if receipt['status'] != 'PASS':
            raise ValueError('Unusable creative receipt')
        result = receipt['result']
        palette = result['lookdev']['palette']
        if set(palette) != {'road','hero','energy_blue','energy_red','key_light','hud','cta'} or not all(
                re.fullmatch(r'#[a-fA-F0-9]{6}', v) for v in palette.values()):
            raise ValueError('Invalid creative palette')
        hooks = result['hooks']
        if len(hooks) != 4 or {h['id'] for h in hooks} != {'H1','H2','H3','H4'}:
            raise ValueError('Expected H1..H4')
        plan.update(creative_sha256=sha(source), palette=palette,
                    automated=['lookdev.palette'], review={
                        'input_and_events': result['beats'],
                        'opening_and_takeover': {h['id']: {k:h[k] for k in ('opening','turn','handoff')}
                                                 for h in hooks}})
    rigs, langs = (RIGS[:1], LANGS[:1]) if scope == 'preview' else (RIGS, LANGS)
    for master in names:
        h, story = MASTERS[master]
        for rig in rigs:
            for lang in langs:
                hid = f'H{h+1}'
                review = plan['review']
                plan['jobs'].append(dict(id=f'{master}-{rig}-{lang}', args=[h,story,rig,lang],
                    intent_sha256=signature([plan['spec_sha256'], plan['palette'], master, rig, lang,
                        review.get('input_and_events'), review.get('opening_and_takeover', {}).get(hid)])))
    plan['body_stories'] = sorted({s for m in names for s in (MASTERS[m][1], HOOKS[MASTERS[m][0]][0])})
    plan['rigs'] = rigs
    return plan


def options(cli):
    cli.add_argument('--scope', choices=('full', 'preview', 'selected'), default='full')
    cli.add_argument('--masters', nargs='+', choices=list(MASTERS))
    cli.add_argument('--spec', type=Path)
    cli.add_argument('--creative', type=Path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    options(parser)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    result = build(args.scope, args.masters, args.creative, args.spec)
    with args.out.open('x', encoding='utf-8') as dest:
        json.dump(result, dest, indent=2, ensure_ascii=False)
    print(json.dumps(dict(scope=result['scope'], planned=len(result['jobs']), rendered=0)))
