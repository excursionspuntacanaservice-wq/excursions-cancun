from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, sys
W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def f(w,s): return ImageFont.truetype(F+f'InterDisplay-{w}.otf',s)
NAVY=(8,38,56); YEL=(255,206,58); WHITE=(255,255,255); SOFT=(200,225,235); GREEN=(37,211,102)
SRC='/tmp/ig/web/'
LOGO=Image.open('/tmp/ig/logo.png').convert('RGBA')

def wrap(d,text,font,maxw):
    out=[]
    for para in text.split('\n'):
        line=''
        for w in para.split(' '):
            t=(line+' '+w).strip()
            if d.textlength(t,font=font)<=maxw: line=t
            else: out.append(line); line=w
        out.append(line)
    return out

def text_block(d,x,y,text,font,fill,maxw=W-120,lh=1.15,anchor='l'):
    for ln in wrap(d,text,font,maxw):
        if anchor=='c': d.text((W//2,y),ln,font=font,fill=fill,anchor='ma')
        else: d.text((x,y),ln,font=font,fill=fill)
        y+=int(font.size*lh)
    return y

def logo(im,x,y,h=90):
    l=LOGO.copy(); l.thumbnail((999,h)); im.paste(l,(x,y),l)

def fit_width(path,w=W):
    p=Image.open(SRC+path).convert('RGB')
    r=w/p.width; return p.resize((w,round(p.height*r)),Image.LANCZOS)

def gradient(im,y0,y1,top=0,bot=200):
    g=Image.new('L',(1,y1-y0))
    for i in range(y1-y0): g.putpixel((0,i),int(top+(bot-top)*i/max(1,(y1-y0-1))))
    g=g.resize((W,y1-y0)); blk=Image.new('RGB',(W,y1-y0),(0,0,0))
    im.paste(blk,(0,y0),g)

def chips(d,y,items,font,center=True):
    pad=22; h=font.size+28; gap=14
    ws=[d.textlength(t,font=font)+2*pad for t in items]
    rows=[];row=[];tw=0
    for t,w in zip(items,ws):
        if tw+w>W-100 and row: rows.append(row); row=[]; tw=0
        row.append((t,w)); tw+=w+gap
    rows.append(row)
    for r in rows:
        tot=sum(w for _,w in r)+gap*(len(r)-1); x=(W-tot)/2
        for t,w in r:
            d.rounded_rectangle((x,y,x+w,y+h),radius=h//2,fill=(255,255,255,40) if False else (20,70,95))
            d.text((x+w/2,y+h/2),t,font=font,fill=WHITE,anchor='mm'); x+=w+gap
        y+=h+gap
    return y

def hero(photo,crop_x,title,sub,price,price_note,chips_items,out):
    p=Image.open(SRC+photo).convert('RGB')
    s=H/p.height; p=p.resize((round(p.width*s),H),Image.LANCZOS)
    im=p.crop((crop_x,0,crop_x+W,H))
    gradient(im,0,420,170,0); gradient(im,700,H,0,215)
    d=ImageDraw.Draw(im)
    logo(im,60,50,100)
    y=text_block(d,0,200,title,f('Black',96),WHITE,anchor='c')
    text_block(d,0,y+10,sub,f('SemiBold',42),WHITE,anchor='c')
    d.text((W//2,860),price,font=f('Black',190),fill=YEL,anchor='ma')
    d.text((W//2,1065),price_note,font=f('SemiBold',38),fill=WHITE,anchor='ma')
    chips(d,1140,chips_items,f('SemiBold',32))
    im.save(out,quality=93)

def band(photo,head,body,out,kicker=None,chip_items=None,small=None):
    im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im)
    y=70
    if kicker: d.text((60,y),kicker.upper(),font=f('Bold',30),fill=YEL); y+=55
    y=text_block(d,60,y,head,f('Black',72),WHITE,maxw=W-120,lh=1.1)+20
    ph=fit_width(photo); ph_h=min(ph.height,620)
    top=max(y,330) if y<330 else y
    ph=ph.crop((0,(ph.height-ph_h)//2,W,(ph.height-ph_h)//2+ph_h))
    im.paste(ph,(0,top)); y=top+ph_h+40
    y=text_block(d,60,y,body,f('Medium',46),SOFT,maxw=W-120,lh=1.3)
    if chip_items: chips(d,max(y+10,H-170),chip_items,f('SemiBold',30))
    if small: d.text((W//2,H-50),small,font=f('Medium',28),fill=SOFT,anchor='ma')
    im.save(out,quality=93)

def textcard(head,lines,out,kicker=None,foot=None,cta=False,photo=None):
    if photo:
        p=Image.open(SRC+photo).convert('RGB'); s=H/p.height; p=p.resize((round(p.width*s),H),Image.LANCZOS)
        im=p.crop(((p.width-W)//2,0,(p.width-W)//2+W,H)).filter(ImageFilter.GaussianBlur(18))
        ov=Image.new('RGB',(W,H),NAVY); im=Image.blend(im,ov,0.78)
    else: im=Image.new('RGB',(W,H),NAVY)
    d=ImageDraw.Draw(im); y=110
    if kicker: d.text((80,y),kicker.upper(),font=f('Bold',32),fill=YEL); y+=60
    y=text_block(d,80,y,head,f('Black',80),WHITE,maxw=W-160,lh=1.08)+50
    for ln in lines:
        if ln.startswith('$'):
            parts=ln.split('|'); d.text((80,y),parts[0],font=f('Black',64),fill=YEL)
            text_block(d,330,y+10,parts[1],f('SemiBold',40),WHITE,maxw=W-410,lh=1.2); y+=110; continue
        n=None
        if ln[:2] in ('1 ','2 ','3 ','4 ','5 ','6 ','7 ','8 '): n,ln=ln[0],ln[2:]
        if n:
            d.ellipse((80,y,138,y+58),fill=YEL); d.text((109,y+29),n,font=f('Black',34),fill=NAVY,anchor='mm')
            yy=text_block(d,165,y+4,ln,f('SemiBold',40),WHITE,maxw=W-245,lh=1.22); y=max(yy,y+70)+22
        else:
            d.text((80,y+8),'✓',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40),fill=YEL)
            yy=text_block(d,140,y+4,ln,f('SemiBold',40),WHITE,maxw=W-220,lh=1.22); y=max(yy,y+60)+20
    if cta:
        bw,bh=820,110; x=(W-bw)//2; by=H-330
        d.rounded_rectangle((x,by,x+bw,by+bh),radius=55,fill=GREEN)
        d.text((W//2,by+bh/2),cta,font=f('Black',44),fill=WHITE,anchor='mm')
    if foot: d.text((W//2,H-170),foot,font=f('SemiBold',34),fill=SOFT,anchor='ma')
    logo(im,W-190,H-130,95)
    im.save(out,quality=93)
