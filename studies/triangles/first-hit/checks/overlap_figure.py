"""Generate the worked example from the recorded central witness."""
from check_correction import data, positions, labels, isprime

h,a,b,c,d=map(int,(data/'inner14.txt').read_text().split())
assert h==c*c+3*d*d and isprime(h)
table=dict(zip(positions(3),labels(a,b,c,d,3)))
left=set(positions(2))
right={(5*m,r) for m,r in left}
assert left|right==set(table) and len(left&right)==6
assert len(set(table.values()))==14 and all(isprime(p) and p!=h for p in table.values())
colors=('#ffbe82','#66eee0','#c7b1ff')


def label(x,y,s,size=18,weight=400,color='#f2f6ff',align='middle'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
          f'fill="{color}" text-anchor="{align}">{s}</text>')


def tile(x,y,n,i):
    color=colors[i]
    print(f'<rect x="{x-96}" y="{y-25}" width="192" height="50" rx="9" '
          f'fill="{color}" fill-opacity=".10" stroke="{color}" stroke-width="1.2"/>')
    label(x,y+6,f'{n:,}',18,700,color)


print('''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="496" viewBox="0 0 920 496" role="img" aria-labelledby="title desc">
<title id="title">Two ten-prime starts share six primes</title>
<desc id="desc">At scale 75211, starts (448,0) and (2240,0) give four primes unique to each start and six in common. The fourteen values appear by position and offset.</desc>
<rect width="920" height="496" rx="16" fill="#0b1322"/>
<g font-family="DejaVu Sans, sans-serif">''')
label(34,45,'Two ten-prime starts share six primes',28,700,align='start')
label(35,79,f'Scale {h:,}   ·   First start ({a:,}, {b})   ·   Second start ({5*a:,}, {5*b})',
      18,400,'#c4d1e3','start')
for i,(x,text) in enumerate([(36,'First only  ·  4'),(320,'Both starts  ·  6'),(612,'Second only  ·  4')]):
    print(f'<rect x="{x}" y="107" width="16" height="16" rx="3" fill="{colors[i]}"/>')
    label(x+26,121,text,18,700,colors[i],'start')
print('<path d="M34 146H886" stroke="#34465e"/>')
label(43,179,'r',17,400,'#c4d1e3')
for j,m in enumerate((1,5,25,125)):
    label(178+203*j,179,f'{m}× start',17,400,'#c4d1e3')
for i,r in enumerate((3,1,-1,-3)):
    y=218+60*i
    label(43,y+6,f'{r:+}',18,600,'#c4d1e3')
    for j,m in enumerate((1,5,25,125)):
        key=(m,r)
        if key in table:
            tile(178+203*j,y,table[key],0 if key not in right else 2 if key not in left else 1)
label(460,465,'Each column multiplies the first starting point. Each row uses a different offset r.',
      17,400,'#c4d1e3')
print('</g></svg>')
