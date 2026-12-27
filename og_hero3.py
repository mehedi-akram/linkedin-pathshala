import sys; sys.path.insert(0,'/workspace')
from hbtext import HFont, split_runs
from PIL import Image, ImageDraw, ImageFilter

INK=(26,17,24); MAROON=(122,0,63); GOLD=(232,168,56); CREAM=(245,240,236)
W,H=1200,630
TIRO=HFont('/workspace/.fonts/TiroBangla-Regular.ttf')
FRA =HFont('/workspace/.fonts/Fraunces.ttf')
DM  =HFont('/workspace/.fonts/DMSans.ttf')

def sha(f,text,size):
    g,w=f.shape(text,size); return g,w

def wid(f,text,size):
    return f.shape(text,size)[1]

def draw(img,f,text,size,x0,baseline,color,alpha=255,bold=0,track=0):
    f.load_size(size)
    gl=[]; total=0
    for sc,seg in split_runs(text):
        g,w=f.shape(seg,size)
        for gid,ox,oy,adv in g:
            gl.append((gid,ox+total,oy,adv))
        total+=w
    for i,(gid,ox,oy,adv) in enumerate(gl):
        bm,bl,bt=f.glyph_bitmap(gid)
        if bm is None: continue
        gx=int(x0+ox+bl+i*track); gy=int(baseline-oy-bt)
        for k in range(bold+1):
            tmp=Image.new('RGBA',bm.size,(color[0],color[1],color[2],alpha))
            img.paste(tmp,(gx+k,gy),bm)
    return x0+total

def wrapf(f,text,size,maxw):
    words=text.split(' '); lines=[]; cur=''
    for wd in words:
        t=(cur+' '+wd).strip()
        if wid(f,t,size)<=maxw or not cur: cur=t
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    return lines

img=Image.new('RGBA',(W,H),(255,255,255,255))
d=ImageDraw.Draw(img)

# background: ink + glows (site .glow)
base=Image.new('RGBA',(W,H),INK+(255,))
g1=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g1)
gd.ellipse([120,-140,1080,260],fill=MAROON+(150,))
g1=g1.filter(ImageFilter.GaussianBlur(150))
g2=Image.new('RGBA',(W,H),(0,0,0,0)); g2d=ImageDraw.Draw(g2)
g2d.ellipse([760,430,1500,790],fill=MAROON+(60,))
g2=g2.filter(ImageFilter.GaussianBlur(140))
img.alpha_composite(base); img.alpha_composite(g1); img.alpha_composite(g2)
d=ImageDraw.Draw(img)

# ---------- topbar ----------
TB=58
x=28; x=draw(img,FRA,'LinkedIn ',22,x,38,CREAM,bold=1)
draw(img,FRA,'Pathshala',22,x,38,GOLD,bold=1)
nx=742
for t in ['রিসোর্স','ক্যাটাগরি','আমার কথা']:
    nx=draw(img,TIRO,t,15,nx,37,CREAM,alpha=205)+30
pw=154; px0=W-28-pw
d.rounded_rectangle([px0,10,px0+pw,48],radius=19,fill=MAROON+(255,),outline=GOLD+(255,),width=1)
tw=wid(TIRO,'শুরু করুন',14)
draw(img,TIRO,'শুরু করুন',14,px0+(pw-tw)/2,37,CREAM)
d.line([(0,TB),(W,TB)],fill=GOLD+(42,),width=1)

# ---------- hero left ----------
d.line([(28,146),(62,146)],fill=GOLD,width=2)
ex=28+44
for ch in 'CURATED BY MEHEDI AKRAM':
    if ch!=' ': draw(img,DM,ch,12,ex,147,GOLD)
    ex+=wid(DM,ch,12)+3.4
h1=262
hx=draw(img,FRA,'LinkedIn ',62,28,h1,CREAM,bold=1)
draw(img,TIRO,'শিখুন',58,hx,h1,CREAM,bold=2)
h2=352
draw(img,TIRO,'ফ্রিতে',58,28,h2,CREAM,bold=2)
w2=wid(TIRO,'ফ্রিতে',58)
pts=[]
for t in range(0,101,2):
    tt=t/100; xx=28+(w2+10)*tt
    u=tt*192+4
    # bezier M4 10 C 55 3 145 3 196 8
    yy=(1-tt)**3*10+3*(1-tt)**2*tt*3+3*(1-tt)*tt**2*3+tt**3*8
    pts.append((xx,h2+26+(yy-10)*1.3))
d.line(pts,fill=GOLD,width=5,joint='curve')

# ---------- hero right ----------
rx=700; maxw=W-28-rx
lead='LinkedIn প্রোফাইল অপটিমাইজেশন, কনটেন্ট রাইটিং আর পার্সোনাল ব্র্যান্ডিং শেখার সেরা ফ্রি কোর্স, গাইড, টেমপ্লেট আর ভিডিও — ক্যাটাগরি ধরে সাজানো।'
lines=wrapf(TIRO,lead,17,470)
ly=170
for ln in lines:
    draw(img,TIRO,ln,17,rx,ly,CREAM,alpha=205); ly+=31
by=ly+22
bt='রিসোর্স দেখুন'; bw=wid(TIRO,bt,15)
pw2=bw+30+26; ph=46
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
sd.rounded_rectangle([rx-6,by-4,rx+pw2+6,by+ph+4],radius=23,fill=MAROON+(150,))
sh=sh.filter(ImageFilter.GaussianBlur(12)); img.alpha_composite(sh)
d=ImageDraw.Draw(img)
d.rounded_rectangle([rx,by,rx+pw2,by+ph],radius=23,fill=MAROON+(255,),outline=GOLD+(255,),width=1)
draw(img,TIRO,bt,15,rx+16,by+ph/2+7,CREAM)
ax=rx+pw2-26; ay=by+ph/2
d.line([(ax-7,ay),(ax+4,ay)],fill=CREAM,width=2); d.line([(ax,ay-4),(ax+5,ay),(ax,ay+4)],fill=CREAM,width=2)
gx0=rx+pw2+26; gt='আমার কথা'; gw=wid(TIRO,gt,15)
gpw=gw+30+26; gph=42
d.rounded_rectangle([gx0,by+2,gx0+gpw,by+2+gph],radius=21,outline=GOLD+(130,),width=1)
draw(img,TIRO,gt,15,gx0+16,by+2+gph/2+7,GOLD)
d.line([(gx0+gpw-26,by+2+gph/2),(gx0+gpw-15,by+2+gph/2)],fill=GOLD,width=2)
d.line([(gx0+gpw-19,by+2+gph/2-4),(gx0+gpw-14,by+2+gph/2),(gx0+gpw-19,by+2+gph/2+4)],fill=GOLD,width=2)

# ---------- stats ----------
sy=470
d.line([(0,sy),(W,sy)],fill=GOLD+(58,),width=1)
d.line([(0,H-40),(W,H-40)],fill=GOLD+(58,),width=1)
stats=[('৪৬','প্রকাশিত রিসোর্স'),('৪','ক্যাটাগরি'),('৪৩','ফ্রি'),('৩','পেইড')]
colw=W/4
for i,(num,lbl) in enumerate(stats):
    x0=i*colw
    if i>0: d.line([(x0,sy),(x0,H-40)],fill=GOLD+(42,),width=1)
    nw=wid(TIRO,num,38)
    draw(img,TIRO,num,38,x0+(colw-nw)/2,sy+62,GOLD)
    lw=wid(TIRO,lbl,15)
    draw(img,TIRO,lbl,15,x0+(colw-lw)/2,sy+96,CREAM,alpha=170)

img.convert('RGB').save('og_hero3.png')
print('ok',img.size)
