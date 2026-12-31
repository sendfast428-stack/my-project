"""Cut a logo out of its background for the glass tiles.
usage: python3 -I logos.py <in> <out.png> <mode> [--crop x0,y0,x1,y1]
mode: dark-ink   one-colour logo, dark on light background  -> white mask (recoloured by the tile)
      light-ink  one-colour logo, light on dark background  -> white mask
      colour     full-colour logo on black                   -> keeps colours, black becomes transparent
then:  python3 -I logos.py --embed <img_dir> <out/logos.js>   (masks must be embedded: file:// pages cannot load CSS masks)"""
import sys, json, base64, glob, os
import numpy as np
from PIL import Image
if sys.argv[1]=='--embed':
    d={os.path.splitext(os.path.basename(p))[0]:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode() for p in sorted(glob.glob(sys.argv[2]+'/*.png'))}
    open(sys.argv[3],'w').write('window.LOGO_DATA='+json.dumps(d)+';'); print('embedded',list(d)); sys.exit()
src,dst,mode=sys.argv[1:4]; im=Image.open(src).convert('RGB')
if '--crop' in sys.argv: im=im.crop(tuple(int(v) for v in sys.argv[sys.argv.index('--crop')+1].split(',')))
a=np.array(im).astype(np.float32)
if mode in('dark-ink','light-ink'):
    L=a.mean(2); al=np.clip(((255-L) if mode=='dark-ink' else L)*1.25-40,0,255)
    out=np.zeros(L.shape+(4,),np.uint8); out[...,:3]=255; out[...,3]=al
else:
    mx=a.max(2); al=np.clip((mx-28)*3.2,0,255); rgb=np.clip(a*255/np.maximum(al[...,None],1),0,255); out=np.dstack([rgb,al]).astype(np.uint8)
ys,xs=np.nonzero(out[...,3]>8); c=out[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=c.shape[:2]; s=int(max(h,w)*1.12)
sq=np.zeros((s,s,4),np.uint8); sq[(s-h)//2:(s-h)//2+h,(s-w)//2:(s-w)//2+w]=c
Image.fromarray(sq).resize((400,400),Image.LANCZOS).save(dst); print('saved',dst)
