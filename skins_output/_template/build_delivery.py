"""Package the locally reviewed selection; never writes into frontend assets."""
import hashlib
import json
import re
import shutil
from datetime import datetime, timezone, timedelta
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
selection = json.loads((ROOT / 'selection.json').read_text(encoding='utf-8'))
qa = json.loads((ROOT / '_template/qa/qa-report.json').read_text(encoding='utf-8'))
assert qa['total_assets'] == 80, 'Expected exactly 80 variant PNGs'
assert all(c['count'] == 10 for c in qa['categories']), 'Expected 10 PNGs per category'
assert qa['technical_failures'] == 0, 'Resolve technical failures before packaging'
assert not qa['duplicate_pixels'], 'Resolve duplicate assets before packaging'
out = ROOT / 'selected'
out.mkdir(exist_ok=True)
base = Image.open(ROOT / '_template/buddy-base-512.png').convert('RGBA')
sheet = Image.new('RGB', (4*320, 2*360), (245,245,240))
manifest = {'created_at': datetime.now(timezone(timedelta(hours=7))).isoformat(),
            'generation': 'built-in image_gen; separate call per design',
            'final_review': {'reviewer': 'Claude', 'status': '80/80 PASS',
                             'time': '2026-12-02T17:41:00+07:00',
                             'evidence': ['REVIEW_SUMMARY.md', 'Chat.md']},
            'variants': [], 'selection': [],
            'limitations': ['Aligned/reviewed on existing waving base only; evolution Level1-5 images unavailable.']}
for folder in sorted(ROOT.glob('0[1-8]-*')):
    text = (folder / 'README.md').read_text(encoding='utf-8-sig')
    scores = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cells and re.fullmatch(r'v\d{2}', cells[0]) and len(cells) >= 4:
            scores[cells[0]] = {'score': cells[1], 'status': cells[2], 'notes': cells[3]}
    for path in sorted(folder.glob('skin-*-v[0-9][0-9].png')):
        version = path.stem[-3:]
        manifest['variants'].append({'file': path.relative_to(ROOT).as_posix(),
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'final_status': 'PASS (Claude final review; REVIEW_SUMMARY.md)',
            'review': scores.get(version, {'status': 'See Chat.md for latest review'}),
            'provenance_files': [p.relative_to(ROOT).as_posix() for p in sorted(folder.glob(path.stem+'*.json'))]})
for index, item in enumerate(selection['items']):
    source = ROOT / item['source']
    target = out / item['filename']
    shutil.copy2(source, target)
    record = dict(item, sha256=hashlib.sha256(target.read_bytes()).hexdigest())
    manifest['selection'].append(record)
    comp = Image.new('RGBA', (512,512), (245,245,240,255))
    comp.alpha_composite(base)
    comp.alpha_composite(Image.open(source).convert('RGBA'))
    comp.save(out / (target.stem+'-preview.png'))
    tile = Image.new('RGB',(320,360),(245,245,240))
    tile.paste(comp.convert('RGB').resize((320,320), Image.Resampling.LANCZOS))
    ImageDraw.Draw(tile).text((8,330), item['filename'], fill=(25,55,40))
    sheet.paste(tile, ((index%4)*320,(index//4)*360))
sheet.save(out / 'selection-preview.jpg', quality=95)
(ROOT / 'delivery-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'variants':len(manifest['variants']),'selected':len(manifest['selection'])}))
