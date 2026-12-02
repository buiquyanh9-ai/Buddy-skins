"""Export 512px RGBA; discard near-invisible alpha noise as reviewer requested.

Original generated source is preserved at the path recorded in prompt metadata.
RGB is retained after resizing. Alpha additionally follows fixed accessory
keepout and sprout occlusion masks below; the existing sprout is never redrawn.
"""
import sys
from pathlib import Path
from PIL import Image, ImageChops
im = Image.open(sys.argv[1]).convert('RGBA')
im = im.resize((512, 512), Image.Resampling.LANCZOS)
im.putalpha(im.getchannel('A').point(lambda a: 0 if a < 30 else a))
if '03-skin-explorer-cap' in sys.argv[2].replace('\\', '/'):
    alpha = im.getchannel('A')
    alpha.paste(0, (0, 0, 512, 110))
    im.putalpha(alpha)
if any(group in sys.argv[2].replace('\\', '/') for group in
       ('03-skin-explorer-cap', '04-skin-tech-hoodie', '08-skin-ambassador-crown')):
    # The existing sprout remains in front of headwear; never redraw its pixels.
    base = Image.open(Path(__file__).with_name('buddy-base-512.png')).convert('RGBA')
    leaf_box = (260, 90, 345, 153)
    leaf_mask = Image.new('L', (512, 512), 0)
    leaf_mask.paste(base.getchannel('A').crop(leaf_box), leaf_box[:2])
    alpha = ImageChops.multiply(im.getchannel('A'), ImageChops.invert(leaf_mask))
    im.putalpha(alpha.point(lambda a: 0 if a < 30 else a))
im.save(sys.argv[2])
print(sys.argv[2])
