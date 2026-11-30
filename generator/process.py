import os
from PIL import Image, ImageOps
from photos import P
S='/workspace/site9/source/'; O='/workspace/site9/sitegen/assets/img/'
for pid,src,cat,alt in P:
    im=Image.open(S+src+'.jpg'); im=ImageOps.exif_transpose(im).convert('RGB')
    for suf,w,q in (('',1800,74),('-s',760,70)):
        out=f'{O}{pid}{suf}.webp'
        if os.path.exists(out): continue
        x=im.copy(); 
        if x.width>w: x=x.resize((w,round(x.height*w/x.width)),Image.LANCZOS)
        x.save(out,'WEBP',quality=q,method=5)
print(len(P),'done')
