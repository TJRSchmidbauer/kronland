"""Generate the local 2:1 pixel density atlas plates from the P04 projection."""
from pathlib import Path
from io import BytesIO
from hashlib import sha256
import sys
import json
import zipfile
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[2]
archive = Path(sys.argv[1]).read_bytes()
metadata = json.loads(Path(__file__).with_name("sources.json").read_text())
if sha256(archive).hexdigest() != metadata["sha256"]:
    raise ValueError("Unexpected Natural Earth raster archive")
source = Image.open(BytesIO(zipfile.ZipFile(BytesIO(archive)).read("SR_50M.tif")))
assert source.size == (10800, 5400)
size = w,h = (3072,2048)
rng = np.random.default_rng(1250)
# Natural Earth, geographic coordinates at 30 pixels/degree
left, top = (187-110/94)*30, (38-130/105)*30
extent = (left,top,left+1536/94*30,top+1024/105*30)
shade = np.asarray(source.resize(size,Image.Resampling.BICUBIC,box=extent),dtype='f')-206

def noise(n):
    field = rng.normal(size=(n,round(1.5*n))).astype('f')
    return np.asarray(Image.fromarray(field).resize(size,Image.Resampling.BICUBIC))

wash = .6*noise(17)+.36*noise(44)+.26*noise(83)
grain = rng.normal(0,4,(h,w)).astype('f')
rough = np.minimum(1,gaussian_filter(abs(shade),10)/35)
y,x = np.ogrid[:h,:w]
hatch = np.cos(.97*x+.82*y+wash*4+.038*shade)>.6
ink = grain+shade*.9 - hatch*(5+25*rough)
rivers = json.loads((root/'src/data/physical.json').read_text())
def project(lon,lat):
    return round(2*(110+(lon-7)*94)),round(2*(130+(52-lat)*105))

wet = Image.new("L",size)
brush = ImageDraw.Draw(wet)
for ring in rivers["sea"]+rivers["lakes"]:
    brush.polygon([project(*p) for p in ring],fill=255)
for line in rivers["rivers"]:
    brush.line([project(*p) for p in line],fill=255,width=6,joint="curve")
stream=np.asarray(wet,dtype='f')/255
bank=gaussian_filter(stream,3)
water=(grain*.8+12*np.cos(y*.96+wash*3)+8*wash - 60*(1-bank))
land_edge=gaussian_filter(stream,8)
ink-=land_edge*65

# Repeatable decorative groups. Geography comes from the raster and vectors.
sites=json.loads((root/'data/history/places-1250.json').read_text())['places']
anchors=[project(p['position']['longitude'],p['position']['latitude']) for p in sites]
plots=[]
for _ in range(4300):
    a,b = int(rng.integers(w)),int(rng.integers(h))
    if land_edge[b,a]>.03 or any((a-c)**2+(b-d)**2<72**2 for c,d in anchors): continue
    hill=rough[b,a]>.78
    kind='mountain' if hill else ('forest' if wash[b,a]<-.18 else 'terrain')
    if not hill and kind=='terrain' and rng.random()<.77: continue
    width=int(rng.uniform(83,146) if hill else rng.uniform(45,99))
    if any((a-c)**2+2*(b-d)**2<(.41*(width+u))**2 for d,c,u,_ in plots): continue
    plots.append((b,a,width,kind))

for season in ('summer','autumn'):
    base = np.array([185,181,128] if season=='summer' else [204,177,124])
    rgb = base+wash[:,:,None]*[18,10,5]+ink[:,:,None]+rough[:,:,None]*[-12,-17,9]
    rgb[stream>0]=np.array([105,151,164])+water[stream>0,None]
    plate=Image.fromarray(np.uint8(rgb.clip(0,255)))
    pictures={}
    for kind in ('mountain','forest','terrain'):
        suffix='-autumn' if season=='autumn' and kind!='mountain' else ''
        pictures[kind]=Image.open(root/f'public/assets/{kind}{suffix}.png').convert('RGBA')
    for b,a,width,kind in sorted(plots):
        original=pictures[kind]
        height=round(width*original.height/original.width)
        crop=(a-width//2,b-height//2)
        patch=original.resize((width,height),Image.Resampling.LANCZOS)
        mask=patch.getchannel('A').point(lambda v:v*.87)
        plate.paste(patch,crop,mask)
    plate.save(root/f'public/terrain/atlas-{season}.webp',quality=90,method=5)
    print(season,len(plots))
