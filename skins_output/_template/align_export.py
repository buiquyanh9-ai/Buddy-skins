"""Mechanical registration of generated accessory components; retain source export."""
import sys, json
from pathlib import Path
from PIL import Image
kind, source, target = sys.argv[1:]
source, target = Path(source), Path(target)
im = Image.open(source).convert('RGBA').resize((512,512), Image.Resampling.LANCZOS)
im.putalpha(im.getchannel('A').point(lambda a: 0 if a < 30 else a))
archive = Path(__file__).resolve().parent / 'unaligned'
archive.mkdir(exist_ok=True)
backup = archive / (target.stem + '-before-registration.png')
if not backup.exists(): im.save(backup)
plans = {
 'glasses': [((0,0,512,240),(205,208,357,277)),((0,240,512,512),(165,312,391,420))],
 'cape': [((0,0,512,512),(120,307,410,438))],
 'cap': [((0,0,512,250),(158,123,378,187)),((0,250,256,512),(156,309,197,419)),((256,250,512,512),(341,309,382,419))],
 'crown': [((0,0,512,240),(184,137,285,177)),((0,240,512,512),None)]
}
out = Image.new('RGBA',(512,512))
ops=[]
for crop, dest in plans[kind]:
 part=im.crop(crop)
 bbox=part.getchannel('A').getbbox()
 if bbox is None: raise ValueError('Empty component')
 if dest is None:
  out.alpha_composite(part,(crop[0],crop[1]))
 else:
  part=part.crop(bbox)
  x0,y0,x1,y1=dest
  part=part.resize((x1-x0,y1-y0),Image.Resampling.LANCZOS)
  out.alpha_composite(part,(x0,y0))
 ops.append({'crop':crop,'bbox':bbox,'destination':dest})
out.putalpha(out.getchannel('A').point(lambda a: 0 if a<30 else a))
out.save(target)
target.with_suffix('.registration.json').write_text(json.dumps({'source':str(source),'archive':str(backup),'kind':kind,'operations':ops,'status':'awaiting visual re-review'},indent=2),encoding='utf-8')
print(target)
