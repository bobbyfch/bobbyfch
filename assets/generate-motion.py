#!/usr/bin/env python3
"""Rebuild one-pass mobile-first profile motion assets from the public project captures."""
from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parent
FONT=Path(os.environ.get('PROFILE_FONT_DIR','/usr/share/fonts/truetype/artifacts'))
W,H=720,490
BLUE='#214A8E'; INK='#111318'; BG='#F5F7FB'; CLOUD='#DCE7F7'; PALE='#8FB8F3'; LINE='#B7C5DA'
def ft(size,bold=False):
    path=FONT/('manrope/Manrope_700Bold.ttf' if bold else 'dm-sans/DMSans_400Regular.ttf')
    try: return ImageFont.truetype(str(path),size)
    except OSError: return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf',size)
def ease(x): return x*x*(3-2*x)
def palette(images):
    w=max(i.width for i in images);h=max(i.height for i in images)
    p=Image.new('RGB',(w,h*len(images)),BG)
    for j,im in enumerate(images): p.paste(im,(0,j*h))
    return p.quantize(colors=128,dither=Image.Dither.NONE)
sirna=Image.open(ROOT/'side-a-sirna.webp').convert('RGB'); sela=Image.open(ROOT/'side-b-sela.webp').convert('RGB'); arcade=Image.open(ROOT/'arcade-play.webp').convert('RGB')
# Each frame contains one full project. No narrow side panel or tiny partial cards.
PVW,PVH=664,230
cards=[]
for no,name,im in [('01','Sirna',sirna),('02','Sela Viewer',sela),('03','Pocket Arcade',arcade)]:
    card=Image.new('RGB',(PVW,PVH),BLUE); d=ImageDraw.Draw(card)
    d.text((14,3),name,font=ft(25,True),fill='white');d.text((PVW-15,6),f'{no} / 03',font=ft(18),fill=CLOUD,anchor='ra')
    d.rounded_rectangle((13,39,PVW-14,PVH-8),radius=8,fill='#101D35',outline='#87A8DB',width=1)
    # Contain the actual project image, avoid cutting gameplay or product UI.
    thumb=ImageOps.contain(im,(PVW-34,PVH-53),Image.Resampling.LANCZOS)
    card.paste(thumb,((PVW-thumb.width)//2,42+(PVH-53-thumb.height)//2))
    cards.append(card)
def hero(phase):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,W-2,H-2),radius=16,fill=BG,outline=LINE,width=2)
    d.text((27,18),'BOBBYFCH',font=ft(17,True),fill=BLUE)
    d.text((692,18),'INDONESIA',font=ft(17),fill='#486181',anchor='ra')
    d.line((27,45,693,45),fill=LINE,width=1)
    d.text((25,48),'Bobby Fajar',font=ft(64,True),fill=INK)
    d.text((24,108),'Christian',font=ft(72,True),fill=BLUE)
    d.text((28,199),'Frontend engineering · UI/UX',font=ft(25),fill=INK)
    # One blue film frame, with cards advancing horizontally and no layout shifts.
    d.rounded_rectangle((14,242,706,472),radius=12,fill=BLUE)
    strip=Image.new('RGB',(PVW*2,PVH),BLUE)
    phase=phase%3;j=int(phase);u=phase-j;shift=round(u*PVW)
    strip.paste(cards[j],(0,0));strip.paste(cards[(j+1)%3],(PVW,0))
    im.paste(strip.crop((shift,0,shift+PVW,PVH)),(28,242))
    return im
hp=palette([hero(i) for i in range(3)]);frames=[]
N=72
for i in range(N+1):
    q=i/N*3;j=min(int(q),2);t=q-j
    phase=j+ease(max(0,min(1,(t-.6)/.4))) if i<N else 3
    frames.append(hero(phase).quantize(palette=hp,dither=Image.Dither.NONE))
frames[0].save(ROOT/'profile-mobile.gif',save_all=True,append_images=frames[1:],duration=67,optimize=True,disposal=1)
hero(0).save(ROOT/'profile-mobile-still.webp',quality=90,method=6)
# Compact comparison, actual original sample from both states.
BW,BH=720,360
before=sirna.crop((34,60,447,350));after=sirna.crop((493,60,906,350))
# Contain document in the shared panel; the graphic never implies a real interaction.
size=(405,285);before=ImageOps.fit(before,size,method=Image.Resampling.LANCZOS);after=ImageOps.fit(after,size,method=Image.Resampling.LANCZOS)
def proof(a):
    im=Image.new('RGB',(BW,BH),BG);d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,BW-2,BH-2),radius=12,fill=BG,outline=LINE,width=2)
    d.text((22,12),'Sirna · QR redaction',font=ft(26,True),fill=BLUE)
    d.text((22,45),'Sample document',font=ft(19),fill='#486181')
    lbl='Original' if a<.01 else 'Redacted' if a>.99 else 'Comparison'
    d.text((697,45),lbl,font=ft(19,True),fill=BLUE,anchor='ra')
    d.rounded_rectangle((14,70,706,345),radius=10,fill='#DCE7F7')
    w,h=size; x=(BW-w)//2; y=70; h=275
    # Preserve the full QR area; fit identical source crops.
    img=before.resize((w,h),Image.Resampling.LANCZOS);aft=after.resize((w,h),Image.Resampling.LANCZOS)
    im.paste(img,(x,y)); cut=round(w*a)
    if cut: im.paste(aft.crop((0,0,cut,h)),(x,y))
    d=ImageDraw.Draw(im)
    if 0<cut<w:
        d.line((x+cut,y,x+cut,y+h-1),fill=BLUE,width=3)
        d.ellipse((x+cut-6,y+h//2-6,x+cut+6,y+h//2+6),fill=BLUE,outline=BG,width=2)
    return im
pp=palette([proof(0),proof(1)]);pf=[]
for i in range(49):
    t=i/48;a=ease(max(0,min(1,(t-.20)/.49)));pf.append(proof(a).quantize(palette=pp,dither=Image.Dither.NONE))
pf[0].save(ROOT/'sirna-mobile.gif',save_all=True,append_images=pf[1:],duration=70,optimize=True,disposal=1)
# QA at actual phone width.
hero(0).resize((360,245),Image.Resampling.LANCZOS).save(ROOT/'mobile-hero-review.png')
hero(1).resize((360,245),Image.Resampling.LANCZOS).save(ROOT/'mobile-sela-review.png')
proof(1).resize((360,180),Image.Resampling.LANCZOS).save(ROOT/'mobile-sirna-review.png')
# A portrait crop preserves readable Sela controls at phone widths.
reader=sela.crop((488,26,888,444)); dest=Image.new('RGB',(456,474),BG)
d=ImageDraw.Draw(dest);d.rounded_rectangle((1,1,454,472),radius=12,fill=BG,outline=LINE,width=2)
mask=Image.new('L',reader.size);ImageDraw.Draw(mask).rounded_rectangle((0,0,399,417),radius=20,fill=255)
dest.paste(reader,((456-reader.width)//2,(474-reader.height)//2),mask)
dest.save(ROOT/'sela-reader.webp',quality=90,method=6)
