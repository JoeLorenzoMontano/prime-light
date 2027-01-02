"""Retrospective plot of a common scale-specific cutoff. Run from paired."""
from csv import DictReader
with open("curve.csv") as f:
    rows=list(DictReader(f))
assert sum(int(r["scales"]) for r in rows)==17984

def x(j):
    return 83+43*(j-10)

def y(p):
    return 433-524*p

def label(a,b,t,size=15,col="#b8c8dc",anchor="start",weight=400):
    print(f'<text x="{a}" y="{b}" font-size="{size}" fill="{col}" '
          f'text-anchor="{anchor}" font-weight="{weight}">{t}</text>')

print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 530" role="img" aria-labelledby="title desc">
<title id="title">How often does the leading median radius find ten primes?</title>
<desc id="desc">Coverage rises from three percent to roughly a third. The finite forecast tracks these data much more closely than the limiting fifty percent target.</desc>
<rect width="920" height="530" rx="14" fill="#0b1322"/>
<g font-family="DejaVu Sans, sans-serif">''')
label(30,42,"Coverage at the proposed large-scale median radius",24,"#f4f8fe",weight=700)
label(30,73,"17,984 prime scales across 17 bands. Each scale uses its own radius.",16)
def line(x1,y1,x2,y2,col,w=1,extra=''):
    print(f'<line x1="{x1}" y1="{y1:.2f}" x2="{x2}" y2="{y2:.2f}" stroke="{col}" stroke-width="{w}" {extra}/>')
def circle(a,b):
    print(f'<circle cx="{a}" cy="{b:.2f}" r="5.3" fill="#63f1cf" stroke="#0b1322" stroke-width="1.8"/>')
circle(37,108)
label(53,113,"Observed")
line(174,108,207,108,"#f8b473",3)
label(216,113,"Finite forecast")
line(380,97,380,119,"#7293bc",3)
label(393,113,"±2 reference SD")
line(593,108,626,108,"#e6edf7",2,'stroke-dasharray="6 4"')
label(636,113,"Limiting target")
for s in range(0,60,10):
    a=y(s/100)
    label(61,a+5,f"{s}%",14,anchor="end")
    line(74,a,874,a,"#e6edf7" if s==50 else "#28374f",1.3,'stroke-dasharray="7 5"' if s==50 else "")
points=[]
for t in rows:
    j=int(t["j"])
    p=float(t["forecast"])/int(t["scales"])
    width=2*float(t["sd"])/int(t["scales"])
    line(x(j),y(p-width),x(j),y(p+width),"#7293bc",3)
    for a in (p-width,p+width):
        line(x(j)-5,y(a),x(j)+5,y(a),"#7293bc",1.8)
    points.append(f'{x(j)},{y(p):.2f}')
    label(x(j),459,str(j),14,anchor="middle")
print(f'<polyline fill="none" stroke="#f8b473" stroke-width="2.6" points="{" ".join(points)}"/>')
for t in rows:
    circle(x(int(t["j"])),y(int(t["covered"])/int(t["scales"])))
label(460,492,"Scale band j   •   prime h between 4ʲ and 4ʲ⁺¹",15,anchor="middle")
print('</g></svg>')
