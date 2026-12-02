"""Package requested assets, review evidence and reproducible export helpers."""
import hashlib
import json
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
archive = root.parent / 'buddy-skins-delivery.zip'
manifest = json.loads((root / 'delivery-manifest.json').read_text(encoding='utf-8'))
assert len(manifest['variants']) == 80
for item in manifest['variants']:
    assert hashlib.sha256((root/item['file']).read_bytes()).hexdigest() == item['sha256']
for item in manifest['selection']:
    assert (root/'selected'/item['filename']).read_bytes() == (root/item['source']).read_bytes()
files = []
for path in root.rglob('*'):
    if not path.is_file():
        continue
    relative = path.relative_to(root)
    top = relative.parts[0]
    if top.startswith(tuple(f'{i:02d}-' for i in range(1,9))) or top == 'selected':
        files.append(path)
    elif len(relative.parts) == 1 and path.suffix in ('.json', '.md'):
        files.append(path)
    elif top == '_template' and (
        (len(relative.parts) == 2 and (path.suffix == '.py' or path.name in
         ('buddy-base-512.png','buddy-base-512-guides.png')))
        or (len(relative.parts) == 3 and relative.parts[1] == 'qa')):
        files.append(path)
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as bundle:
    for path in sorted(files):
        bundle.write(path, path.relative_to(root).as_posix())
    bundle.write(root.parent/'Chat.md', 'Chat.md')
    bundle.write(root.parent/'Rules.md', 'Rules.md')
    bundle.write(root.parent/'buddy_wardrobe_design_brief.md', 'buddy_wardrobe_design_brief.md')
with zipfile.ZipFile(archive) as bundle:
    assert bundle.testzip() is None, 'ZIP CRC check failed'
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
archive.with_suffix('.sha256.txt').write_text(f'{digest}  {archive.name}\n', encoding='ascii')
print(json.dumps({'archive':str(archive),'bytes':archive.stat().st_size,
                  'sha256':digest,'variants':80,'selected':8}))
