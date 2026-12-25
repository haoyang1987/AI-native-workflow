#!/usr/bin/env python3
"""Verify machine receipts, then grade the decoded pixels of one batch in isolation."""
import argparse
import hashlib
import json
import secrets
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from agy_node import atomic, digest, invoke
from control import lock_file

CHECKS = {'format','cadence','bitrate','picture','audio','ocr'}
PLAYABLE = {'replay','frustum','fuzzAndEdges','gameplay','bundle','offlineBudget'}
MAX_AESTHETIC_RETRIES = 2


def hard_checks(verify, qa_paths, sheets):
    playable = json.loads(verify.read_text())
    if playable.get('ok') is not True or any(playable['gates'].get(k) is not True for k in PLAYABLE):
        raise ValueError('playable verification did not pass')
    if not 1 <= len(qa_paths) <= 12 or len(qa_paths) != len(sheets):
        raise ValueError('one media QA receipt per sheet required, 1 to 12 rows')
    rows = []
    for qa_path, sheet in zip(qa_paths, sheets):
        qa = json.loads(qa_path.read_text())
        if qa.get('ok') is not True or any(qa['checks'].get(k,{}).get('pass') is not True for k in CHECKS):
            raise ValueError('six hard media checks must pass for each row')
        video = Path(qa['video'])
        if digest(video) != qa['sha256'] or digest(sheet) != qa['contact_sheet_sha256']:
            raise ValueError('media or contact sheet hash does not match QA')
        rows.append((video.stem, sheet, qa['contact_sheet_sha256']))
    if len({row[0] for row in rows}) != len(rows):
        raise ValueError('nonunique media names')
    return rows


def prepare(rows, work):
    # Codes are only visible in the pixels. An answer derived from filenames or the prompt fails.
    codes = {}
    for i, (name, source, _) in enumerate(rows, 1):
        code = ''.join(secrets.choice('ACDEFHJKMNPQRTUVWXY234679') for _ in range(6))
        codes[name] = code
        with Image.open(source) as source_image:
            if source_image.format != 'PNG':
                raise ValueError('PNG contact sheets required')
            sheet = source_image.convert('RGB')
        labelled = Image.new('RGB', (sheet.width, sheet.height + 60), 'white')
        labelled.paste(sheet, (0,60))
        monaco = Path('/System/Library/Fonts/Monaco.ttf')
        font = ImageFont.truetype(str(monaco), size=30) if monaco.is_file() else ImageFont.load_default(size=30)
        ImageDraw.Draw(labelled).text((8,8), name + '   CODE ' + code, font=font, fill='black')
        labelled.save(work / ('row-%02d.png' % i))
    return codes


def grade(rows, lease_dir):
    criteria = ('Use your image-viewing tool to OPEN each PNG in the added directory. Each sheet has '
                'four ordered frames (0s, 3s, middle, final CTA). Copy the ID and visual_code printed '
                'above EACH row and write concrete observations tied to those frames. Use only visible '
                'evidence. Score all five scales 0 to 10: hook (opening legibility and impact), '
                'separation (actor/background contrast), chibi (cohesive stylization), artifact_integrity '
                '(10 = no visible malformed figures or discontinuity in sampled frames), cta_hud (readability). '
                '5 = recognizable but clearly deficient, 7 = clear at mobile size, 9 = exceptionally clear. '
                'Return specific implementable changes for weak dimensions. English JSON only. No file edits.')
    with tempfile.TemporaryDirectory(prefix='sheets-', dir=lease_dir) as isolated:
        work = Path(isolated)
        codes = prepare(rows, work)
        receipt = invoke('gemini-4-neon-high','aesthetic_rubric',criteria,work,add_dir=work)
    if 'result' in receipt:
        reviews = receipt['result']['reviews']
        if len(reviews) != len(rows) or {r['id']:r['visual_code'] for r in reviews} != codes:
            receipt['error'] = 'contact-sheet visual readback mismatch'
            receipt.pop('result')
        else:
            low = any(min(r['scores'].values()) < 7 for r in reviews)
            receipt['status'] = 'REVISE' if low else 'PASS'
    if 'result' not in receipt:
        receipt['status'] = 'AESTHETIC_GATE_SKIPPED'
    return receipt


def review(staging, verify, qa, sheets, attempt=0):
    try:
        rows = hard_checks(verify, qa, sheets)
    except (KeyError, ValueError, OSError, TypeError) as exc:
        return dict(status='HARD_QA_FAILED', api_calls=0, error=str(exc))
    staging.mkdir(parents=True, exist_ok=True)
    fingerprint = hashlib.sha256(json.dumps([digest(verify),[(r[0],r[2]) for r in rows]]).encode()).hexdigest()
    with (staging / '.aesthetic.lock').open('a+') as lock:
        lock_file(lock)
        entry = staging / ('aesthetic-attempt-%d.json' % attempt)
        if entry.exists():
            prior = json.loads(entry.read_text())
            if prior.get('fingerprint') == fingerprint:
                if prior['status'] == 'IN_FLIGHT':
                    return {**prior,'status':'AESTHETIC_GATE_SKIPPED','error':'provider call interrupted; manual review required'}
                return {**prior,'cached':True}
            return dict(status='AESTHETIC_GATE_SKIPPED',error='attempt already bound to another sheet',api_calls=0)
        if attempt > MAX_AESTHETIC_RETRIES or attempt < 0:
            return dict(status='AESTHETIC_GATE_SKIPPED',error='maximum two aesthetic retries',api_calls=0)
        if attempt:
            previous = staging / ('aesthetic-attempt-%d.json' % (attempt-1))
            if not previous.exists() or json.loads(previous.read_text()).get('status') != 'REVISE':
                return dict(status='AESTHETIC_GATE_SKIPPED',error='no preceding remediation request',api_calls=0)
        meta = dict(fingerprint=fingerprint,attempt=attempt,media_ids=[r[0] for r in rows],
                    sheet_sha256=[r[2] for r in rows],verify_sha256=digest(verify))
        atomic(entry,{**meta,'status':'IN_FLIGHT','api_calls':1})
        try:
            result = grade(rows,staging)
        except (OSError,ValueError) as exc:
            result = dict(status='AESTHETIC_GATE_SKIPPED',api_calls=0,error=str(exc))
        result.update(meta)
        result['needs_human_review'] = result['status'] == 'AESTHETIC_GATE_SKIPPED' or (
            result['status'] == 'REVISE' and attempt == MAX_AESTHETIC_RETRIES)
        atomic(entry,result)
        return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--staging',required=True,type=Path)
    parser.add_argument('--verify',required=True,type=Path)
    parser.add_argument('--qa',action='append',required=True,type=Path)
    parser.add_argument('--sheet',action='append',required=True,type=Path)
    parser.add_argument('--attempt',type=int,default=0)
    parser.add_argument('--out',required=True,type=Path)
    args = parser.parse_args()
    receipt = review(args.staging,args.verify,args.qa,args.sheet,args.attempt)
    atomic(args.out,receipt)
    print(receipt['status'])
    raise SystemExit(1 if receipt['status'] == 'HARD_QA_FAILED' else 0)
