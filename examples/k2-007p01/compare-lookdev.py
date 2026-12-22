#!/usr/bin/env python3
"""Build the local swipe-game A/B contact sheet from real verification receipts."""
import argparse
import html
import json
import os
import shutil
import subprocess
from pathlib import Path
from statistics import median
from PIL import Image


def read(path):
    return json.loads(path.read_bytes())


def brightness(pixel):
    rgb = [c/255 for c in pixel[:3]]
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
    return sum(channel*weight for channel,weight in zip(linear,(.2126,.7152,.0722)))


def torso_contrast(frame):
    with Image.open(frame) as image:
        if image.size != (1080,1350):
            raise ValueError('This comparison uses the 1080×1350 opening, seed 7001')
        def sample(center):
            return list(map(brightness,image.crop((center-7,875,center+7,903)).getdata()))
        torso = median(sample(540))
        road = median(sample(477)+sample(603))
    return round((max(torso,road)+.05)/(min(torso,road)+.05),3)


def build(root):
    out = root/'staging'
    out.mkdir(exist_ok=True)
    cards, rows, hashes = [], [], []
    for name in ('before','after'):
        src = root/name
        qa, verify, review = [read(src/file) for file in ('qa.json','verify.json','aesthetic.json')]
        if qa['ok'] is not True or verify['ok'] is not True:
            raise ValueError('Required verification failed')
        hashes.extend(verify['replay']['stateSha'])
        sheet = name+'.png'
        shutil.copyfile(qa['contact_sheet'],out/sheet)
        contrast = torso_contrast(qa['thumbnails'][0])
        row = dict(version=name,contrast=contrast,html_bytes=verify['bundle']['bytes'],
                   video_sha256=qa['sha256'],stateSha=verify['replay']['stateSha'][0],
                   scores=review.get('result',{}).get('reviews'),aesthetic=review['status'],
                   verify=str(src/'verify.json'),six_qa=str(src/'qa.json'),aesthetic_receipt=str(src/'aesthetic.json'))
        rows.append(row)
        video = html.escape(os.path.relpath(qa['video'],out),quote=True)
        cards.append(f'<article><h2>{name.title()}</h2><a href="{video}"><img src="{sheet}" alt="0秒、3秒、中段、结尾的四张实机帧"></a>'
                     f'<p>开场躯干与路面对比度 {contrast:.2f}∶1 · 6 项 AV QA 通过 · '
                     f'Gemini {html.escape(review["status"])}。<a href="{video}">播放原片</a></p></article>')
    if len(set(hashes)) != 1:
        raise ValueError('A/B state hashes differ')
    detail = out/'lookdev.json'
    detail.write_text(json.dumps(dict(versions=rows),ensure_ascii=False,indent=2)+'\n')
    (out/'staging_contact_sheet.html').write_text(
        '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        '<title>Bone March 画面对照</title><style>body{font:16px/1.5 system-ui;max-width:76rem;padding:1rem;margin:auto;'
        'background:#101d29;color:#ecf4f5}img{width:100%}a{color:#82d8fc}h2{margin-bottom:.4rem}</style>'
        '<h1>Bone March 画面对照</h1>'+''.join(cards)+'</html>')
    pack = Path(__file__).resolve().parents[2]/'packages/workflow-tools/workflow'
    subprocess.run([pack,'staging-pack',out,root.name,detail,'--review','human_required'],check=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('evidence_dir',type=Path)
    build(parser.parse_args().evidence_dir.resolve())
