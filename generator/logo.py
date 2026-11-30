"""Redrawn mark for Outdoor Kitchens by Design (NEEDS REESE'S APPROVAL).
Faithful to their oval badge + mixed-case 'Outdoor Kitchens' + 'by design, inc.' + their yellow flame favicon.
The flame now dots the 'i' of Kitchens."""
import re, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg
from PIL import Image, ImageDraw, ImageFont
G='/usr/share/fonts/truetype/sand-box/google/'; OUT='/workspace/site9/logo'
INK='#16130F'; STONE='#26211B'; EMBER='#FF6A1A'; GOLD='#F6B21B'; BRASS='#C9A15A'; CREAM='#F4ECDD'
BRIC='Bricolage Grotesque/BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf'
ISERIF='Instrument Serif/InstrumentSerif-Italic.ttf'
_f={}
def font(path,axes):
    k=(path,tuple(sorted(axes.items())))
    if k not in _f:
        f=TTFont(G+path); _f[k]=instancer.instantiateVariableFont(f,axes) if 'fvar' in f else f
    return _f[k]
def text_path(txt,path,axes,size,x,y,track=0,anchor='start'):
    f=font(path,axes); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; s=size/upm
    hm=f['hmtx']; names=[cmap[ord(c)] for c in txt]; adv=[hm[n][0]*s+track for n in names]; W=sum(adv)-track
    x0=x-W if anchor=='end' else (x-W/2 if anchor=='middle' else x)
    out=[]; cx=x0; pos=[]
    for n,a in zip(names,adv):
        sp=SVGPathPen(gs); tp=TransformPen(sp,(s,0,0,-s,cx,y)); gs[n].draw(tp); out.append(sp.getCommands())
        bp=BoundsPen(gs); gs[n].draw(bp); b=bp.bounds or (0,0,0,0); pos.append((cx+b[0]*s,cx+b[2]*s,y-b[3]*s)); cx+=a
    return ' '.join(out),W,pos
FL=open(OUT+'/flame_y.svg').read()
FLD=re.search(r' d="([^"]+)"',FL).group(1); FT=re.search(r'translate\(([\d.]+),([\d.]+)\)',FL).groups()
# flame bbox in 1024 space ~ (164,56)-(840,940)
def flame(cx,base_y,h,fill):
    s=h/884.0; tx=cx-502*s; ty=base_y-940*s
    return f'<g transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f})"><path transform="translate({FT[0]} {FT[1]})" d="{FLD}" fill="{fill}"/></g>'
BAX={'wght':760,'wdth':88,'opsz':72}
def wordmark(cx,base,size,fg,flame_fill):
    t1='Outdoor K'; t2='\u0131tchens'
    full=t1+t2
    d,W,pos=text_path(full,BRIC,BAX,size,cx,base,track=-size*0.01,anchor='middle')
    ix=(pos[len(t1)][0]+pos[len(t1)][1])/2; itop=pos[len(t1)][2]
    return f'<path d="{d}" fill="{fg}"/>'+flame(ix,itop-size*0.05,size*0.5,flame_fill),W
def horizontal(fg=CREAM,ring=BRASS,fl=GOLD,sub=None,bg=None,one=None):
    if one: fg=ring=fl=one
    sub=sub or ring
    W,H=1000,420; p=[]
    if bg: p.append(f'<rect width="{W}" height="{H}" rx="40" fill="{bg}"/>')
    p.append(f'<ellipse cx="500" cy="212" rx="478" ry="190" fill="none" stroke="{ring}" stroke-width="7"/>')
    p.append(f'<ellipse cx="500" cy="212" rx="458" ry="172" fill="none" stroke="{ring}" stroke-width="2" opacity="{1 if one else .55}"/>')
    wm,ww=wordmark(500,236,116,fg,fl); p.append(wm)
    d,sw,_=text_path('by design, inc.',ISERIF,{},50,500,300,anchor='middle')
    gap=24; L=ww/2-30
    p.append(f'<path d="{d}" fill="{sub}"/>')
    p.append(f'<rect x="{500-L:.1f}" y="284" width="{L-sw/2-gap:.1f}" height="3" fill="{sub}"/><rect x="{500+sw/2+gap:.1f}" y="284" width="{L-sw/2-gap:.1f}" height="3" fill="{sub}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Outdoor Kitchens by Design, Inc.">'+''.join(p)+'</svg>'
def stacked(fg=CREAM,ring=BRASS,fl=GOLD,bg=None,one=None):
    if one: fg=ring=fl=one
    W,H=640,720; p=[]
    if bg: p.append(f'<rect width="{W}" height="{H}" rx="40" fill="{bg}"/>')
    p.append(f'<ellipse cx="320" cy="160" rx="96" ry="128" fill="none" stroke="{ring}" stroke-width="7"/>')
    p.append(f'<ellipse cx="320" cy="160" rx="82" ry="114" fill="none" stroke="{ring}" stroke-width="2" opacity="{1 if one else .55}"/>')
    p.append(flame(320,238,150,fl))
    d,w1,_=text_path('Outdoor',BRIC,BAX,118,320,440,track=-1.2,anchor='middle'); p.append(f'<path d="{d}" fill="{fg}"/>')
    d,w2,_=text_path('Kitchens',BRIC,BAX,118,320,560,track=-1.2,anchor='middle'); p.append(f'<path d="{d}" fill="{fg}"/>')
    d,sw,_=text_path('by design, inc.',ISERIF,{},50,320,640,anchor='middle'); p.append(f'<path d="{d}" fill="{ring}"/>')
    L=max(w1,w2)/2; gap=22
    p.append(f'<rect x="{320-L:.1f}" y="624" width="{L-sw/2-gap:.1f}" height="3" fill="{ring}"/><rect x="{320+sw/2+gap:.1f}" y="624" width="{L-sw/2-gap:.1f}" height="3" fill="{ring}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Outdoor Kitchens by Design, Inc.">'+''.join(p)+'</svg>'
def emblem(bg=INK,ring=BRASS,fl=GOLD,one=None,favicon=False):
    if one: ring=fl=one
    p=[]
    if favicon:
        p.append(f'<rect width="256" height="256" rx="56" fill="{bg}"/>')
        p.append(f'<ellipse cx="128" cy="128" rx="92" ry="112" fill="none" stroke="{ring}" stroke-width="14"/>')
        p.append(flame(128,214,160,fl))
    else:
        if bg: p.append(f'<ellipse cx="128" cy="128" rx="104" ry="124" fill="{bg}"/>')
        p.append(f'<ellipse cx="128" cy="128" rx="98" ry="118" fill="none" stroke="{ring}" stroke-width="8"/>')
        p.append(f'<ellipse cx="128" cy="128" rx="86" ry="106" fill="none" stroke="{ring}" stroke-width="2.5" opacity="{1 if one else .55}"/>')
        p.append(flame(128,206,150,fl))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" role="img" aria-label="Outdoor Kitchens by Design flame emblem">'+''.join(p)+'</svg>'
def save(name,svg,w=None):
    import os; os.makedirs(OUT+'/svg',exist_ok=True); os.makedirs(OUT+'/png',exist_ok=True)
    open(f'{OUT}/svg/{name}.svg','w').write(svg)
    if w: cairosvg.svg2png(bytestring=svg.encode(),write_to=f'{OUT}/png/{name}.png',output_width=w)
if __name__=='__main__':
    V={
     'okbd-horizontal-dark':horizontal(),                       # for dark backgrounds
     'okbd-horizontal-light':horizontal(fg=INK,ring='#9A7434',fl=EMBER,sub='#9A7434'),
     'okbd-horizontal-onecolor-ink':horizontal(one=INK),
     'okbd-horizontal-onecolor-white':horizontal(one='#FFFFFF'),
     'okbd-horizontal-card':horizontal(bg=INK),
     'okbd-stacked-dark':stacked(),
     'okbd-stacked-light':stacked(fg=INK,ring='#9A7434',fl=EMBER),
     'okbd-emblem-dark':emblem(),
     'okbd-emblem-light':emblem(bg=None,ring='#9A7434',fl=EMBER),
     'okbd-emblem-onecolor':emblem(bg=None,one=INK),
     'okbd-favicon':emblem(favicon=True),
    }
    for k,v in V.items(): save(k,v,1600 if 'horizontal' in k else 1000)
    fav=emblem(favicon=True)
    for s in (16,32,48,180,192,512):
        cairosvg.svg2png(bytestring=fav.encode(),write_to=f'{OUT}/png/favicon-{s}.png',output_width=s,output_height=s)
    Image.open(f'{OUT}/png/favicon-48.png').save(f'{OUT}/png/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    print('ok')
