"""Render a silent explanation of the patch example and the fixed follow-up."""
from functools import lru_cache
from pathlib import Path
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from math import comb

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'checks'))
from check_patches import H,A,B,X,Y,closeup
from plan import sample

width,height = 1080,1350
fps = 30
cuts = (0,8,18,27,38)
lo,navy,dim,line = '#071522','#0C2235','#29475E','#41627A'
white,gray,green,gold,lilac = '#EFF7FA','#B1C9D6','#5BF1C3','#FFC26E','#BAABFF'
fonts = Path(os.environ.get('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
@lru_cache(None)
def font(size,style):
    path = {'b':'space-grotesk/SpaceGrotesk_700Bold','r':'inter/Inter_400Regular','m':'dm-mono/DMMono_400Regular'}
    return ImageFont.truetype(str(fonts/(path[style]+'.ttf')),size)

def clamp(u):
    return max(0,min(1,u))

def ease(u):
    u = clamp(u)
    return u*u*(3-2*u)

def blend(x,y,t):
    return tuple(round(a+(b-a)*clamp(t)) for a,b in zip(bytes.fromhex(x[1:]),bytes.fromhex(y[1:])))

def text(x,y,s,size,color=white,style='r',anchor='mm',lim=950):
    f = font(size,style)
    if f.getlength(s)>lim:
        f = font(int(lim*size/f.getlength(s)),style)
    draw.text((x,y),s,font=f,fill=color,anchor=anchor)

def box(x,y,w,h,color,border=None,r=9,bw=2):
    draw.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=color,outline=border,width=bw)

def dot(x,y,r,color):
    draw.ellipse((x-r,y-r,x+r,y+r),fill=color)

def head(n,t,title,sub):
    for i in range(4):
        x=62+244*i
        box(x,45,224,5,dim,r=2)
        u=1 if i<n else (0 if i>n else clamp(t/(cuts[i+1]-cuts[i])))
        if u>.01:
            box(x,45,224*u,5,green,r=2)
    text(62,98,'PRIME LIGHT    /    TEN READINGS',25,green,'m','lm')
    text(1018,98,f'0{n+1}   /   04',25,gray,'m','rm')
    text(60,186,title,68,white,'b','lm')
    text(62,265,sub,34,gray,'r','lm')

def foot(a,b,col=white):
    box(62,1142,956,2,dim,r=0)
    text(540,1201,a,39,col,'b')
    text(540,1265,b,32,gray)

tiles=closeup()
assert len(tiles)==315 and sum(not any(v) for v in tiles.values())==11
assert tiles[0,0][3]==10 and tiles[-8,0][3]==5 and not any(tiles[3,0])
assert (X-1,Y)==(A,B)
rows = [list(map(int,s.split())) for j in (18,19) for s in
        (ROOT/f'lists{j}.txt').read_text().splitlines()[1:]]
assert rows[0][2]==0 and rows[1][:4]==[H,501,1,257] and rows[1][-3:]==[257,A,B]
assert sample(18)[1][0]==H
dist=np.array([1.])
T=0
for h,n,x,k,*rest in rows:
    j=17*n//50
    T+=int(0<k<=j)
    p=1-comb(n-j,x)/comb(n,x)
    if p:
        dist=np.convolve(dist,[1-p,p])
mean=dist@np.arange(len(dist))
assert T==1632 and len(rows)==3072 and abs(dist[T:].sum()-.351720142159)<1.e-10
assert all(not any(v) or max(v)==10 or max(v)<=5 for v in tiles.values())

def mini(i,j,cx,cy,step,number,emphasis=1):
    vals=tiles[i,j]
    col=gold if 10 in vals else (green if any(vals) else lilac)
    for k,n in enumerate(vals):
        x=cx+((k%3)-1)*step
        y=cy+(k//3-1)*step
        border=(gold if n==10 else green) if n else dim
        fill=blend(navy,border,(.1+.48*n/10)*emphasis) if n else navy
        box(x-.46*step,y-.46*step,.92*step,.92*step,fill,border,r=step*.08,bw=max(1,int(step*.018)))
        if number:
            text(x,y,str(n),int(.46*step),white if n else gray,'b')

def close(t):
    head(0,t,'Ten primes at one point',f'A known hit on the grid for h = {H:,}.')
    text(540,352,'PRIME READINGS AT EACH POINT',26,gray,'m')
    mini(0,0,540,630,148,True,ease(t/3))
    text(540,935,f'The hit is at ({A:,}, −{abs(B):,}).',31,white)
    for k in range(10):
        u=ease((t-.4-k*.4)/.45)
        x=116+94*k
        dot(x,1027,28,blend(dim,gold,u))
        if u>.8:
            draw.line([(x-11,1027),(x-3,1035),(x+12,1019)],fill=lo,width=5)
    if t<4.5:
        foot('Each point gives ten numbers to check.','The nine points here form one small square.')
    else:
        foot('All ten numbers at the hit are distinct primes.','Two neighbors have just one prime each.',gold)

def make_map():
    chart=Image.new('RGB',(945,675),lo)
    g=ImageDraw.Draw(chart)
    for (i,j),vals in tiles.items():
        x=22+45*(i+10)
        y=22+45*(7-j)
        col=gold if 10 in vals else (dim if any(vals) else lilac)
        g.rounded_rectangle((x-21,y-21,x+21,y+21),radius=4,
            fill=navy if any(vals) else '#362E59',outline=col,width=1 if col==dim else 3)
        for k,n in enumerate(vals):
            dx=x+13*(k%3-1)
            dy=y+13*(k//3-1)
            r=6 if n==10 else (2+n*.62 if n else 1)
            g.ellipse((dx-r,dy-r,dx+r,dy+r),fill=gold if n==10 else (green if n else dim))
    return chart

chart=make_map()
def expand(t):
    head(1,t,'A wider view of the grid','Each outlined square contains nine points.')
    u=ease((t-.45)/3.3)
    z=9.6**(1-u)
    x,y=472.5,337.5
    frame=chart.resize(chart.size,Image.Resampling.BICUBIC,box=(x-x/z,y-y/z,x+x/z,y+y/z))
    img.paste(frame,(68,353))
    for x,col,s in [(84,lilac,'No primes'),(393,green,'Some primes'),(768,gold,'A hit')]:
        dot(x,1085,10,col)
        text(x+24,1085,s,30,white,'r','lm')
    if t<4.6:
        foot('Larger dots mean more prime readings.','We chose this window because it contains a hit.')
    else:
        foot('11 blank, 303 with some primes, 1 with a hit','The 11 blank squares contain 990 composite readings.',lilac)

def rank(t):
    head(2,t,'Did this hit come early?','Sort the surviving points from nearest to farthest.')
    text(62,359,'501 SCREENED CANDIDATES',28,gray,'m','lm')
    current=round(257*ease((t-.5)/4))
    for k in range(1,502):
        x=82+38*((k-1)%25)
        y=436+26*((k-1)//25)
        q=(green if k<=current else '#24645F') if k<=170 else (white if k<=current else dim)
        if k==257 and current==257:
            dot(x,y,17,gold)
            dot(x,y,9,lo)
            dot(x,y,5,gold)
        else:
            dot(x,y,7,q)
    text(85,1044,'First 34%  ·  ranks 1–170',31,green,'b','lm')
    text(993,1044,f'Rank  {current}',36,gold if current==257 else white,'b','rm')
    if t<4.6:
        foot('The test counts a search once if it hits early.','Here the first 170 candidates are in the early group.')
    else:
        foot('This hit came at rank 257 of 501.','It falls outside the first 34% of this list.',gold)

def compare(t):
    head(3,t,'All 3,072 fresh searches','Within each list, shuffle where its actual hits land.')
    text(62,355,'SEARCHES WITH A HIT IN THE FIRST 34%',27,gray,'m','lm')
    for x,val,title,col in [(63,f'{mean:,.1f}','Shuffle average',green),(561,f'{T:,}','Observed',gold)]:
        text(x,477,val,86,col,'b','lm')
        text(x,555,title,31,white,'r','lm')
    a,b=1540,1705
    X0=lambda k:87+5.48*(k-a)
    bot=936
    for k in range(a,b+1):
        h=258*dist[k]/dist.max()*ease((t-.18-1.15*(k-a)/(b-a))/.86)
        if h>=1:
            box(X0(k),bot-h,4.8,h,blend(dim,gold if k>=T else green,ease((t-2)/1.25)),r=0)
    box(78,bot,927,2,line,r=0)
    for k in (1550,1600,1650,1700):
        text(X0(k),bot+40,f'{k:,}',26,gray,'m')
    if t>2:
        y=bot-287*ease((t-2)/.85)
        box(X0(T),y,3,bot-y,gold,r=0)
        if t>3:
            text(X0(T)+14,627,'1,632 or more',26,gold,'m','lm')
    text(540,1062,'How often would a shuffle do at least this well?',32,white)
    if t<3.4:
        foot('Each bar shows a possible shuffle result.','Taller bars represent more likely outcomes.')
    elif t<7.25:
        foot('About 35% of shuffles do at least this well.','We saw little evidence that hits arrive early.',gold)
    else:
        foot('The general law remains open.','This test only measures order among screened points.')

def render(k):
    global img,draw
    t=k/fps
    n=sum(t>=u for u in cuts)-1
    img=Image.new('RGB',(width,height),lo)
    draw=ImageDraw.Draw(img)
    (close,expand,rank,compare)[n](t-cuts[n])
    u=min(1,(t-cuts[n])/.24 if n else 1,(cuts[n+1]-t)/.24 if n<3 else 1)
    if u<1:
        return Image.blend(Image.new('RGB',img.size,lo),img,ease(u))
    return img


if __name__=='__main__':
    out=Path(sys.argv[1])
    if out.suffix=='.png':
        sheet=Image.new('RGB',(1440,900))
        for k,t in enumerate([5,9.7,15,20,25,29,32,36]):
            frame=render(round(t*fps))
            sheet.paste(frame.resize((360,450),Image.Resampling.LANCZOS),(k%4*360,k//4*450))
        sheet.save(out)
    else:
        assert out.suffix=='.mp4' and not out.exists()
        cmd=['ffmpeg','-loglevel','error','-n','-f','rawvideo','-pix_fmt','rgb24',
             '-s','1080x1350','-r',str(fps),'-i','-','-an','-vcodec','libx264',
             '-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',
             '-movflags','+faststart','-metadata','title=Prime Light | Ten readings',str(out)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as process:
            for k in range(cuts[-1]*fps):
                process.stdin.write(render(k).tobytes())
            process.stdin.close()
            assert process.wait()==0
