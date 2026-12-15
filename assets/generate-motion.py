#!/usr/bin/env python3
"""Rebuild the profile's self-hosted stills and one-pass motion from public product captures.
Requires Pillow and Manrope/DM Sans fonts; run from the directory with the 3 WebP inputs.
"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import math, os
ROOT=Path(__file__).resolve().parent
FONT=Path(os.environ.get('PROFILE_FONT_DIR','/usr/share/fonts/truetype/artifacts'))
W,H=940,300
BLUE='#214A8E'; INK='#111318'; BG='#F5F7FB'; CLOUD='#DCE7F7'; PALE='#8FB8F3'; LINE='#B7C5DA'
def ft(size,bold=False,mono=False):
    if mono: return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',size)
    name='Manrope_700Bold.ttf' if bold else 'DMSans_400Regular.ttf'
    path=FONT/('manrope' if bold else 'dm-sans')/name
    try: return ImageFont.truetype(str(path),size)
    except OSError: return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf',size)
def ease(x): return x*x*(3-2*x)
def fit(im,size): return ImageOps.fit(im,size,method=Image.Resampling.LANCZOS)
def draw_label(d,x,y,s,size=12,fill=INK): d.text((x,y),s,font=ft(size,mono=True),fill=fill)
# Actual public captures. The Sirna example uses the existing sample-file screenshot.
sirna=Image.open(ROOT/'side-a-sirna.webp').convert('RGB'); sela=Image.open(ROOT/'side-b-sela.webp').convert('RGB'); arcade=Image.open(ROOT/'arcade-play.webp').convert('RGB')
thumbs=[('01','SIRNA',sirna),('02','SELA VIEWER',sela),('03','POCKET ARCADE',arcade)]
# Right-hand contact sheet. Maintain stable typography; roll a continuous strip of actual works.
CW,CH,STEP=316,128,140
panel=Image.new('RGB',(CW,STEP*9),BLUE)
pd=ImageDraw.Draw(panel)
for i in range(9):
    num,name,im=thumbs[i%3]; y=i*STEP
    pd.rounded_rectangle((0,y,CW-1,y+CH-1),radius=8,fill='#101D35',outline='#87A8DB',width=1)
    pd.text((10,y+6),name,font=ft(14,True),fill='#FFFFFF')
    draw_label(pd,CW-30,y+8,num,12,PALE)
    # Crop to preserve the actual screenshot; letterbox when needed.
    thumb=ImageOps.contain(im,(CW-14,CH-25),method=Image.Resampling.LANCZOS)
    panel.paste(thumb,((CW-thumb.width)//2,y+23+(CH-25-thumb.height)//2))

def hero(phase):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,W-2,H-2),radius=13,fill=BG,outline=LINE,width=2)
    d.rounded_rectangle((550,9,931,291),radius=9,fill=BLUE)
    draw_label(d,34,27,'BOBBYFCH  /  INDONESIA',13,'#456187')
    d.line((34,53,515,53),fill=LINE,width=1)
    d.text((31,68),'Bobby Fajar',font=ft(65,True),fill=INK,stroke_width=0)
    d.text((30,130),'Christian',font=ft(80,True),fill=BLUE)
    d.line((34,226,515,226),fill=LINE,width=1)
    d.text((34,240),'Frontend engineering · UI/UX',font=ft(22),fill=INK)
    d.text((34,268),'Browser tools, games & creative work',font=ft(15),fill='#486181')
    draw_label(d,570,24,'WORK IN MOTION',12,'#DCE7F7')
    draw_label(d,879,24,'03',12,'#DCE7F7')
    # Filmstrip viewport starts with Sirna centered, and the next/previous frame edges signal movement.
    viewport=(570,47,886,266); vw,vh=316,219
    off=round((phase%3+3)*STEP - (vh-CH)/2)
    if off<0: off+=STEP*3
    crop=panel.crop((0,off,vw,off+vh))
    im.paste(crop,viewport[:2]);d=ImageDraw.Draw(im)
    # Perforated print edge: static, no fake progress or stats.
    for i in range(11):
        yy=51+19*i;d.rounded_rectangle((900,yy,913,yy+9),radius=2,fill='#8FB8F3')
    d.line((570,275,913,275),fill='#7298CF',width=1)
    return im
def common_palette(images):
    swatches=Image.new('RGB',(W, H*len(images)))
    for j, image in enumerate(images): swatches.paste(image.resize((W,H)),(0,j*H))
    return swatches.quantize(colors=128,dither=Image.Dither.NONE)
hero_palette=common_palette([hero(0),hero(1),hero(2)])
frames=[]; delays=[]
# One 4.8s cycle, with 3 held scenes and eased transitions. Final frame repeats initial composition.
fps=15; N=72
for i in range(N+1):
    q=i/N*3; k=min(int(q),2); local=q-k
    phase=k+ease(max(0,min(1,(local-.48)/.52))) if i<N else 3
    frames.append(hero(phase).quantize(palette=hero_palette,dither=Image.Dither.NONE));delays.append(67)
# No loop extension: plays once, then rests. Same initial/final phase for reload stability.
frames[0].save(ROOT/'profile-motion.gif',save_all=True,append_images=frames[1:],duration=delays,optimize=True,disposal=1)
hero(0).save(ROOT/'profile-still.webp',quality=88,method=6)
# The first/last still and a mid-frame are produced for manual review; not committed.
hero(1).save(ROOT/'review-second.png');hero(2).save(ROOT/'review-third.png')
# Redaction proof: animate a divider between the two actual states, with explicitly labelled sample.
# Crop the matching document inner frames from the approved public screenshot.
before=sirna.crop((34,60,447,350)); after=sirna.crop((493,60,906,350))
TW,TH=515,361
before=fit(before,(TW,TH));after=fit(after,(TW,TH))
def proof(a):
    im=Image.new('RGB',(940,400),BG);d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,938,398),radius=12,fill=BG,outline=LINE,width=2)
    d.text((31,46),'Sirna',font=ft(49,True),fill=BLUE)
    d.text((31,106),'File privacy',font=ft(26,True),fill=INK)
    d.text((31,154),'Sample document',font=ft(20),fill=INK)
    d.text((31,188),'Before / after redaction',font=ft(17),fill='#486181')
    d.line((31,236,344,236),fill=LINE,width=1)
    draw_label(d,31,258,'LOCAL PROCESSING',13,BLUE)
    # Right aligned actual source frames; no fabricated UI.
    x,y=400,19;im.paste(before,(x,y));w=round(TW*a)
    if w>0:im.paste(after.crop((0,0,w,TH)),(x,y))
    d=ImageDraw.Draw(im);d.rectangle((x-1,y-1,x+TW,y+TH),outline=BLUE,width=1)
    if 0<w<TW: d.line((x+w,y,x+w,y+TH),fill=BLUE,width=3);d.ellipse((x+w-7,y+TH//2-7,x+w+7,y+TH//2+7),fill=BLUE,outline=BG,width=2)
    label='ORIGINAL' if a<.01 else 'REDACTED' if a>.99 else 'COMPARISON'
    # A subtle tag rather than animated copy over the important document.
    d.text((31,330),label,font=ft(24,True),fill=BLUE)
    return im
proof_palette=common_palette([proof(0),proof(1)])
F=[]
for i in range(49):
    t=i/48; a=ease(max(0,min(1,(t-.19)/.52)));F.append(proof(a).quantize(palette=proof_palette,dither=Image.Dither.NONE))
F[0].save(ROOT/'sirna-motion.gif',save_all=True,append_images=F[1:],duration=70,optimize=True,disposal=1)
proof(1).save(ROOT/'review-sirna.png')
