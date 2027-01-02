import film as f
from math import atan2,pi,cos,sin,sqrt
from PIL import ImageDraw,Image
import sys,bisect,subprocess
from sympy import isprime
from multiprocessing import Pool
from film import box,dot,ln,txt,ctr,foot,ease,c,blend,point,num
from film import bg,teal,white,gray,grid,gold,lo,g2,aqua,blue
stops=[0,10,20,28]
theta=atan2(3*sqrt(3),2)
places=[(1,-1),(1,1)]+[(m,r) for m in (5,25) for r in (-3,-1,1,3)]
vals=[(m*9065-3*r*529396)**2+3*(m*226149+r*218569)**2 for m,r in places]
assert len(set(vals))==10 and all(isprime(n) for n in vals)
assert 2*66241-9*13713==9065 and 3*66241+2*13713==226149
def head(n,t,title,sub):
 for i in range(3):
  box(62+i*323,45,309,5,g2,2)
  u=1 if i<n else (0 if i>n else c(t/(stops[n+1]-stops[n])))
  if u>.01:box(62+i*323,45,u*309,5,teal,2)
 txt(62,98,'PRIME LIGHT    /    THE GRID',25,teal,'m')
 txt(1018,98,'0'+str(n+1)+'   /   03',25,gray,'m','rm')
 txt(60,186,title,68,white,'b','lm',960)
 txt(62,263,sub,34,gray,'r','lm',957)
def lattice(x,y,jump,M,N,col,d,alpha=1,tint=True):
 def pos(a,b):return (x+jump*(a*cos(d)-sqrt(3)*b*sin(d)),y-jump*(a*sin(d)+sqrt(3)*b*cos(d)))
 for a in range(-M,M+1):ln([pos(a,-N),pos(a,N)],blend(lo,col,.43 if a else .8),2)
 for b in range(-N,N+1):ln([pos(-M,b),pos(M,b)],blend(lo,col,.43 if b else .8),2)
 for a in range(-M,M+1):
  for b in range(-N,N+1):
   xx,yy=pos(a,b)
   dot(xx,yy,4+3*alpha,col)
 if tint:
  ln([pos(0,0),pos(1,0)],gold,6)
  point(*pos(1,0),gold,.85)
 dot(x,y,11,lo,white,3);dot(x,y,4,white)
def motion(t):
 head(0,t,'Keep the center fixed.','Rotate and enlarge the whole grid in one move.')
 u=ease((t-1.2)/5.25);scale=sqrt(31)**u
 for i in range(-32,33):
  for j in range(-12,13):
   dot(540+14.7*i,658-14.7*sqrt(3)*j,2.3,'#466079')
 lattice(540,658,14.7*scale,3,1,teal,u*theta,u)
 txt(93,1060,f'{scale:.2f}× spacing',43,teal,'b')
 txt(992,1060,f'{u*theta*180/pi:.1f}° rotation',43,teal,'b','rm')
 if t<6.45:foot('Gray dots show the underlying lattice.','The gold point traces one step from the origin.')
 else:foot('The new grid lands on old grid points.','It keeps one out of every 31 sites in the long run.',teal)
def hit(t):
 head(1,t,'A real hit on both grids','Starting prime  888,552,782,209')
 txt(66,361,'NEW GRID INDEX',26,gray,'m')
 txt(66,420,'(66,241, 13,713)',46,teal,'b')
 txt(620,361,'ORIGINAL POINT',26,gray,'m')
 txt(620,420,'(9,065, 226,149)',46,white,'b')
 ln([(441,419),(575,419)],gold,4);ln([(553,403),(575,419),(553,435)],gold,4)
 ln([(62,502),(1018,502)],g2)
 ctr(563,'THE TEN READINGS',27,gray,'m')
 for i,n in enumerate(vals):
  x=69+i//5*490;y=657+(i%5)*98
  u=ease((t-.48-i*.36)/.36)
  dot(x+18,y,17,blend(lo,teal,.16*u),blend(g2,teal,u),2)
  if u>.1:ln([(x+11,y),(x+16,y+5),(x+26,y-6)],blend(lo,teal,u),3)
  txt(x+60,y,str(n),40,blend(grid,white,u),'m','lm',404)
 if t<4.2:foot('The two addresses reach the same point.','The original test gives exactly the same ten numbers.')
 else:foot('All ten are distinct primes.','One example shows the geometry. The law needs a limit.',teal)
def limit(t):
 head(2,t,'What is left to prove?','A change of grid gives a related mathematical result.')
 lattice(285,580,39,5,3,blue,0,.25,False)
 lattice(790,580,39+26*ease(t/3.5),3,1,teal,.86*ease(t/3.5),.3,False)
 txt(285,881,'Original grid',45,blue,'b','mm');txt(790,881,'New grid',45,teal,'b','mm')
 for i,(x,v,w) in enumerate(((285,'Fixed spacing','Conjecture open'),(790,'Growing spacing','Proof draft'))):
  txt(x,971,v,35,white,'r','mm')
  txt(x,1043,w,36,blue if i==0 else teal,'h','mm')
 if t<3.7:foot('The draft averages over prime multipliers.','Each multiplier rotates and stretches the grid.')
 else:foot('The two searches use different distances.','A proof for enlarged grids leaves the original case open.',gold)
def render(k):
 t=k/30;n=bisect.bisect_right(stops,t)-1
 img=bg.copy();f.draw=ImageDraw.Draw(img)
 [motion,hit,limit][n](t-stops[n])
 u=min(1,(t-stops[n])/.22 if n else 1,(stops[n+1]-t)/.22 if n<2 else 1)
 return img if u>=1 else Image.blend(bg,img,ease(u))
def save(i):
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','1080x1350','-r','30','-i','-','-an','-vcodec','libx264','-threads','2','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','grid%d.mp4'%i]
 with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
  for j in range(stops[i]*30,stops[i+1]*30):proc.stdin.write(render(j).tobytes())
  proc.stdin.close()
  assert proc.wait()==0
if __name__=='__main__':
 if len(sys.argv)>1:
  with Pool(3) as pool:pool.map(save,range(3))
 else:
  sheet=Image.new('RGB',(1600,500))
  for i,t in enumerate([3,8,17,26]):
   im=render(t*30);sheet.paste(im.resize((400,500),Image.Resampling.LANCZOS),(400*i,0))
  sheet.save('grid.jpg',quality=96)
