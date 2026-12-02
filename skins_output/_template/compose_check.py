"""Usage: python -I compose_check.py <skin.png> [out.png]
Checks size/alpha and composites the skin over buddy-base-512.png for review."""
import sys, os
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__))
skin=Image.open(sys.argv[1]); print("size",skin.size,"mode",skin.mode)
s=skin.convert("RGBA")
a=s.getchannel("A"); hist=a.histogram()
print("transparent_px%",round(100*hist[0]/sum(hist),1),"bbox",a.getbbox())
base=Image.open(os.path.join(here,"buddy-base-512.png")).convert("RGBA")
if s.size!=base.size: s=s.resize(base.size,Image.LANCZOS)
out=Image.new("RGBA",base.size,(245,245,240,255)); out.alpha_composite(base); out.alpha_composite(s)
o=sys.argv[2] if len(sys.argv)>2 else os.path.splitext(sys.argv[1])[0]+"_composite_check.png"
out.save(o); print("composite",o)
