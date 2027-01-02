from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from math import sin,cos,pi,sqrt,exp,log
import json,numpy as np,sys,subprocess,os,bisect
from multiprocessing import Pool
W,H=1080,1350
data=json.load(open('data.json')); pts=data['data']; first=data['first']; rad=data['r']
allr=np.array(data['samp']); sortr=np.sort(allr); line=np.array(data['line'])
fps=30; ends=[0,10,20,31,41,51]
lo='#071522'; white='#F1F6F8'; faint='#6F8B9D'; gray='#B0C4D1'; teal='#5BF1C3'; gold='#FFBE65'; blue='#A4B1FF'; aqua='#55CBF5'; grid='#233C50'; g2='#325268'; bright='#C7FFF2'
fonts=os.environ.get('FONT_ROOT','/usr/share/fonts/truetype/artifacts').rstrip('/')+'/'
@lru_cache(None)
def font(st,sz):
 p={'b':'space-grotesk/SpaceGrotesk_700Bold','r':'inter/Inter_400Regular','h':'inter/Inter_700Bold','m':'dm-mono/DMMono_400Regular'}[st]
 return ImageFont.truetype(fonts+p+'.ttf',sz)
def c(x): return min(1,max(0,x))
def ease(x): x=c(x);return x*x*(3-2*x)
def blend(a,b,t):
 def rgb(col):return tuple(bytes.fromhex(col[1:])) if isinstance(col,str) else col
 return tuple(round(x+(y-x)*c(t)) for x,y in zip(rgb(a),rgb(b)))
def num(x):return f'{round(x):,}'
def txt(x,y,v,s,col=white,kind='r',anc='lm',wid=None):
 f=font(kind,s)
 if wid and f.getlength(v)>wid:f=font(kind,int(wid*s/f.getlength(v)))
 draw.text((round(x),round(y)),v,font=f,fill=col,anchor=anc)
def ctr(y,v,s,col=white,kind='r',wid=955):txt(540,y,v,s,col,kind,'mm',wid)
def ln(p,color,width=2):draw.line([tuple(round(a) for a in xy) for xy in p],fill=color,width=width,joint='curve')
def box(x,y,w,h,cc,r=0,border=None,bw=2):draw.rounded_rectangle((round(x),round(y),round(x+w),round(y+h)),radius=r,fill=cc,outline=border,width=bw)
def dot(x,y,r,col,bord=None,width=1):draw.ellipse((round(x-r),round(y-r),round(x+r),round(y+r)),fill=col,outline=bord,width=width)
def halo(x,y,col,size,u=1):
 for i in range(size,2,-2):dot(x,y,i,blend('#0D2335',col,u*.52*(1-i/size)**2))
def point(x,y,col,s=1):
 dot(x,y,16*s,lo,col,3);dot(x,y,8*s,col)
def dash(x,y,X,Y,color,w=2,d=13):
 n=int(np.hypot(X-x,Y-y)/d)
 for j in range(0,n,2):ln([(x+(X-x)*j/n,y+(Y-y)*j/n),(x+(X-x)*(j+1)/n,y+(Y-y)*(j+1)/n)],color,w)
def base():
 a,b=np.mgrid[0:H,0:W]
 z=np.exp(-((b-350)**2+(a-555)**2)/510000)
 return Image.fromarray(np.stack([6+6*z,16+17*z,29+19*z],2).astype('uint8'))
bg=base()
def chapter(n,t,cat,title,sub):
 for i in range(5):
  box(62+i*193,45,181,5,g2,2)
  u=1 if i<n else (0 if i>n else c(t/(ends[n+1]-ends[n])))
  if u>.01:box(62+i*193,45,u*181,5,teal,2)
 txt(62,98,'PRIME LIGHT    /    '+cat,25,teal,'m')
 txt(1018,98,'0'+str(n+1)+'   /   05',25,gray,'m','rm')
 txt(60,186,title,68,white,'b','lm',960)
 txt(62,263,sub,34,gray,'r','lm',957)
def foot(a,b,col=white):
 ln([(62,1141),(1018,1141)],g2)
 ctr(1201,a,40,col,'b')
 ctr(1264,b,32,gray)
def firstscene(t):
 chapter(0,t,'THE SEARCH','Where do ten primes meet?','Each screened point gives us ten numbers to test.')
 R=round(rad*(.08+.92*ease((t-.45)/5.65)));idx=bisect.bisect_right([z[0] for z in pts],R)
 x,y,s=88,726,367/252000
 for j in range(-4,5):
  yy=y+j*367/4;ln([(x,yy),(x+367,yy)],grid,2)
 for j in range(5):
  xx=x+j*367/4;ln([(xx,y-367),(xx,y+367)],grid,2)
 ln([(x,y-367),(x,y+367)],faint,2)
 ln([(x,y),(x+367,y)],faint,2)
 z=R*s
 box(x,y-z,z,2*z,'#11394B',0,teal if idx>first else aqua,4)
 for k,(r,a,b,f) in enumerate(pts):
  X=x+s*a;Y=y-s*b
  if k<idx:dot(X,Y,4,blend('#6898B4',aqua,exp(-(R-r)/6500)))
  else:dot(X,Y,3,'#355369')
 dot(x,y,7,white)
 txt(x,y-408,'SCREENED CANDIDATES',23,gray,'m')
 txt(x,y+395,'0',23,gray,'m','mm')
 txt(x+367,y+395,'252k',23,gray,'m','rm')
 txt(533,367,'SEARCH RADIUS',26,gray,'m')
 txt(526,445,num(R),98,white,'b','lm',490)
 txt(533,562,'CANDIDATES CHECKED',26,gray,'m')
 txt(528,631,str(idx),79,teal if idx>first else white,'b')
 txt(533,745,'HIGHLIGHTED POINT',26,gray,'m')
 fidx=idx if idx>first else min(idx,bisect.bisect_right([z[0] for z in pts],round(rad*(.08+.92*ease(((int(t*3)/3)-.45)/5.65)))))
 f=pts[max(0,fidx-1)][3] if fidx else [0]*10
 for i in range(10):
  a=560+(i%5)*93;b=816+86*(i//5)
  col=teal if f[i] else ('#435C6F' if not fidx else gold)
  dot(a,b,29,blend('#102532',col,.16),col,2)
  if not fidx:continue
  if f[i]:ln([(a-12,b),(a-3,b+9),(a+14,b-10)],col,5)
  else:
   for v in (-1,1):ln([(a-9,b-v*9),(a+9,b+v*9)],col,4)
 txt(531,1000,str(sum(f))+' of 10 prime',47,teal if idx>first else white,'b')
 if idx>first:
  X=x+s*data['a'];Y=y-s*data['b']
  halo(X,Y,teal,41);point(X,Y,teal)
  dot(X,Y,20+12*(.5+.5*sin(4*t)),None,teal,2)
  txt(533,1069,'FIRST HIT',27,teal,'m')
  foot('Point 129 gives ten distinct primes.','The first hit is at (130,508, −131,236).',teal)
 else:
  if fidx:
   _,a,b,_=pts[fidx-1];point(x+s*a,y-s*b,gold,.72)
  foot('We check points from the center out.','The starting prime for this search is 958,891,468,933.')
def many(t):
 chapter(1,t,'THE SAMPLE','Now repeat 2,048 times.','Each dot lights up at the first hit in one search.')
 R=round(126000*(ease((t-.4)/3.5)+ease((t-5.3)/2.9)))
 got=int((allr<=R).sum())
 txt(66,377,'SEARCH RADIUS',26,gray,'m')
 txt(63,448,num(R),75,white,'b')
 txt(1015,377,'SEARCHES WITH A HIT',26,gray,'m','rm')
 txt(1016,448,f'{100*got/2048:.1f}%',79,teal,'b','rm')
 for i,v in enumerate(allr):
  a=74+(i%64)*14.8;b=555+(i//64)*15.2
  colour='#2C465A' if v>R else blend('#39C59F',bright,exp((v-R)/9000))
  dot(a,b,5.5,colour)
 txt(66,1090,num(got)+' with a hit',31,teal,'h')
 txt(1016,1090,num(2048-got)+' still waiting',31,gray,'r','rm')
 if t<3.85:foot('Every search uses a different prime.','All 2,048 use the same ten-number test.')
 elif t<5.3:foot('At 126,000, just over half have a hit.','1,030 of the 2,048 searches succeeded by this radius.',teal)
 else:foot('We stop at a radius of 252,000.','211 searches still had no hit at that cutoff.' if R==252000 else 'More points enter the box as its radius grows.')
def axes(top,bottom,labels):
 for i in range(5):
  y=bottom-(bottom-top)*i/4
  ln([(155,y),(965,y)],g2 if i%2==0 else grid)
  txt(129,y,str(i*25)+'%',28,gray,'m','rm')
 for j,name in enumerate(labels):
  x=155+j*810/(len(labels)-1)
  ln([(x,top),(x,bottom)],grid)
  txt(x,bottom+43,name,28,gray,'m','mm')
def chart(t):
 chapter(2,t,'THE FORECAST','Which curve fits the data?','We track the share of searches with a first hit.')
 frac=(ease((t-.4)/3.5)+ease((t-5.6)/2.75))*.5
 r=round(frac*252000); x=155+810*frac
 axes(500,985,['0','63k','126k','189k','252k']);ctr(1090,'SEARCH RADIUS',25,gray,'m')
 for i,(name,color) in enumerate([('Observed',teal),('Size-adjusted',blue),('Limiting law',gold)]):
  center=[191,532,869][i];dot(center-18-len(name)*7,350,8,color)
  txt(center+13,350,name,30,color,'h','mm')
  vals=line[:,[1,3,2][i]]
  v=np.searchsorted(sortr,r,side='right') if i==0 else np.interp(r,line[:,0],vals)
  txt(center,412,f'{100*v/2048:.1f}%',52,white,'b','mm')
 for i,color in [(2,gold),(3,blue),(1,teal)]:
  if i==1:
   xx=sortr[sortr<=r];yy=np.arange(1,len(xx)+1);v=len(xx)
  else:
   xx=line[line[:,0]<=r,0];yy=line[:len(xx),i];v=np.interp(r,line[:,0],line[:,i])
  L=[(155,985)]+list(zip(155+810*xx/252000,985-485*yy/2048))+[(x,985-485*v/2048)]
  ln(L,color,6 if i!=3 else 14)
  dot(x,L[-1][1],9,color)
 if t<4:foot('The gold curve uses the proposed law.','It describes what we expect at much larger scales.',gold)
 elif t<5.6:foot('The law predicts too many early hits.','At 126,000 it predicts 77.1%. We saw 50.3%.',gold)
 else:foot('The adjusted forecast tracks the data.','It accounts for the sizes of all ten numbers.',blue)
def med(t):
 chapter(3,t,'THE GAP','A closer look at halfway','Each search has its own predicted median radius.')
 txt(62,350,'SEARCHES WITH A HIT BY THAT RADIUS',25,gray,'m')
 for i,(name,col,f,n) in enumerate([('Limiting law',gold,.5,'1,024 expected'),('Observed',teal,572/2048,'572 found'),('Size-adjusted forecast',blue,567.277/2048,'567 expected')]):
  y=450+215*i;u=ease((t-i*1.65-.25)/1.8)
  txt(62,y,name,40,col,'b')
  if u>.03:txt(1018,y,f'{100*f:.2f}%',51,blend(lo,white,u),'b','rm')
  box(62,y+52,956,38,grid,10)
  if u>.01:box(62,y+52,956*f*u,38,col,10)
  if u>.03:txt(62,y+133,n,31,blend(lo,gray,u),'r')
  ln([(540,y+43),(540,y+98)],white,3)
 if t<4.4:foot('The limiting formula predicts 50%.','The predicted radii range from 73,861 to 95,446.')
 else:foot('The sample falls well short of half.','These searches are finite. The law concerns a limit.',gold)
def theory(t):
 chapter(4,t,'THE CONJECTURE','The shape we hope to prove','Measure distance in multiples of the predicted median.')
 ctr(365,'Predicted share with a hit',33,gray)
 txt(581,451,'1 − 2',82,gold,'b','rm');txt(587,420,'−x',48,gold,'b');txt(646,401,'2',29,gold,'b')
 axes(564,980,['0','0.5','1','1.5','2'])
 ctr(1083,'DISTANCE  x  /  MEDIAN UNITS',24,gray,'m')
 v=ease((t-.25)/2.3)+ease((t-4.2)/2.05)
 fn=lambda x:980-416*(1-2**(-x*x))
 pts2=[(155+x*405,fn(x)) for x in np.linspace(0,v,max(2,int(v*200)))]
 ln(pts2,gold,7)
 for xx,tag in [(1,'50%'),(2,'93.75%')]:
  if v>=xx:
   x=155+405*xx;y=fn(xx)
   dash(x,y+10,x,980,gold)
   txt(x-22,y-32,tag,38,gold,'b','rm');point(x,y,gold,.85)
 if v<1 or 1<v<2:point(155+405*v,fn(v),gold)
 if t<4.2:foot('One median radius gives a 50% chance.','Doubling the radius gives four times the area.')
 elif t<6.6:foot('At double the distance, the law predicts 93.75%.','This is a prediction for very large starting primes.')
 else:foot('The original law is still open.','We need to prove how often the first hit occurs.',teal)
def render(j):
 global draw
 t=j/fps;n=bisect.bisect_right(ends,t)-1
 img=bg.copy();draw=ImageDraw.Draw(img)
 [firstscene,many,chart,med,theory][n](t-ends[n])
 u=min(1,(t-ends[n])/.23 if n else 1,(ends[n+1]-t)/.23 if n<4 else 1)
 if u<1:img=Image.blend(bg,img,ease(u))
 return img
def frames(start):
 path=f'part{start:02}.mp4'
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','1080x1350','-r',str(fps),'-i','-','-an','-vcodec','libx264','-threads','2','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',path]
 with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
  for j in range(ends[start]*fps,ends[start+1]*fps):
   proc.stdin.write(render(j).tobytes())
  proc.stdin.close()
  assert proc.wait()==0
 print(path,flush=True)
if __name__=='__main__':
 if len(sys.argv)==1:
  sheet=Image.new('RGB',(1440,1350))
  for i,t in enumerate([.8,4,7,12,14.6,19,24.5,29.5,33.8,38,44.6,49.5]):
   im=render(int(t*fps));sheet.paste(im.resize((360,450),Image.Resampling.LANCZOS),(i%4*360,i//4*450))
  sheet.save('sheet.jpg',quality=93)
 else:
  with Pool(4) as pool:pool.map(frames,range(5))
