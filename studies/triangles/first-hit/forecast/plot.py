"""Draw the observed coverage and two counterfactuals as a vector diagram."""
from pathlib import Path
from html import escape
import sys

data = next(row.split() for row in Path('diagnostics.txt').read_text().splitlines()
            if row.startswith('forecast '))
scales,initial,total,hits,covered = map(float,data[1:6])
pred,conditional = map(float,data[6:8])
ink,muted,teal,purple,gold = '#152C40','#495E72','#006F69','#5843A8','#A04F09'
s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 540" width="1000" height="540" role="img">',
     '<title>Why predicted and observed coverage nearly matched</title>',
     '<desc>The extra completed rows would raise expected coverage by about 34 scales. The observed rows shared scales more often, offsetting this increase.</desc>',
     '<rect width="1000" height="540" fill="#F7F9FB"/>']


def label(x,y,msg,size,color=ink,bold=False,anchor='middle'):
    s.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" font-family="DejaVu Sans, sans-serif">{escape(msg)}</text>')


def line(x,y,X,Y,color,width=1,dash=''):
    attr = f' stroke-dasharray="{dash}"' if dash else ''
    s.append(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{color}" stroke-width="{width}"{attr}/>')


def pos(v):
    return round(354-(v-1890)*4.2,2)


label(40,51,'Why the coverage forecast looked so accurate',30,ink,True,'start')
label(40,84,f'Scales with at least one complete row, out of {scales:,.0f} tested',19,muted,False,'start')
for n in range(1890,1941,10):
    y = pos(n)
    label(87,y+5,f'{n:,}',15,muted,False,'end')
    line(104,y,966,y,'#D4DDE4')
x = [224,539,852]
ys = [pos(v) for v in (pred,conditional,covered)]
for i in range(2):
    line(x[i],ys[i],x[i+1],ys[i+1],muted,3,'7 6')
for j,(v,c) in enumerate(zip([pred,conditional,covered],[purple,gold,teal])):
    s.append(f'<circle cx="{x[j]}" cy="{ys[j]}" r="10" fill="{c}" stroke="white" stroke-width="3"/>')
    label(x[j]+(j-1)*43,ys[j]-21,f'{v:,.2f}' if j<2 else f'{v:,.0f}',26,c,True)
for X,g in [(371,conditional-pred),(705,covered-conditional)]:
    s.append(f'<rect x="{X-56}" y="223" width="112" height="35" rx="5" fill="#FFFFFF" stroke="#D4DDE4"/>')
    label(X,248,f'{g:+.2f}'.replace('-','−'),21,ink,True)
for X,title,sub,c in zip(x,['Rate forecast','Uniform placement','Actual search'],
                          [f'{hits:,.1f} rows expected',f'{total:,.0f} rows redistributed',f'{total:,.0f} rows observed'],[purple,gold,teal]):
    label(X,391,title,20,c,True)
    label(X,420,sub,16,muted)
line(40,449,960,449,'#BCCBD6')
label(40,481,'The middle estimate places the observed hits uniformly among the starting rows.',18,ink,False,'start')
label(40,511,'More hits raised expected coverage. More hits sharing a scale offset that gain.',18,ink,False,'start')
print('\n'.join(s+['</svg>']))
