"""Render the two ways a first-radius prediction can fail."""
from fractions import Fraction
from pathlib import Path

lines=Path('radii.txt').read_text().splitlines()
e=lines[0].split()[1:]
rows=[list(map(int,line.split()[1:])) for line in lines[1:]]
assert len(rows)==1024 and all(len(r)==len(e) and r==sorted(r) for r in rows)
missing=252001
assert sum(r[-1]==missing for r in rows)==106
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 990 542" role="img" aria-labelledby="title desc">
<title id="title">Where the first radius goes wrong</title>
<desc id="desc">Stacked bars count false coverage and early radii. At exponent 0.4999 there are no false positives for coverage but three errors in the first radius.</desc>
<rect width="990" height="542" rx="15" fill="#0b1322"/>
<g font-family="DejaVu Sans, sans-serif">''')
ink,light,early,extra='#f4f8fe','#b8c8dc','#71dee1','#ffb569'

def label(x,y,t,sz=15,color=light,weight=400,anchor="start"):
    print(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{color}" '
          f'font-weight="{weight}" text-anchor="{anchor}">{t}</text>')


def box(x,y,w,h,c):
    print(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')


label(30,42,'Matching coverage can still give the wrong first radius',26,ink,700)
label(30,72,'1,024 scales  ·  radius up to 252,000  ·  higher exponents check larger divisors',17)
for x,c,t in [(32,early,'Earlier radius on a covered scale'),(390,extra,'Hit on a truly empty scale')]:
    box(x,96,16,16,c)
    label(x+27,110,t,16,ink)
for x,t in [(102,'Exponent'),(792,'Earlier'),(874,'False hit'),(953,'Total')]:
    label(x,154,t,15,light,400,'end')
for i,beta in enumerate(e):
    a=sum(r[i]<r[-1]<missing for r in rows)
    b=sum(r[i]<r[-1]==missing for r in rows)
    y=183+i*36
    label(102,y+5,'1/3' if i==0 else str(float(Fraction(beta))),16,ink,400,'end')
    box(124,y-8,592,16,'#25344c')
    f=592/len(rows)
    box(124,y-8,a*f,16,early)
    box(124+a*f,y-8,b*f,16,extra)
    for x,value,color in [(792,a,early),(874,b,extra),(953,a+b,ink)]:
        label(x,y+5,f'{value:,}',16,color,700 if x==953 else 400,'end')
label(30,520,'At 0.4999 the test recovers all 918 covered scales and places three first hits too early.',16,ink)
print('</g></svg>')
