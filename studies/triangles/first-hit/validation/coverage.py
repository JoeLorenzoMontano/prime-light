"""Write the static GitHub figure using only the published results."""
import csv

with open('results.csv') as f:
    rows = [row for row in csv.DictReader(f)
            if row['model']=='integrated' and row['k']=='10' and row['band']=='all']
assert [r['multiplier'] for r in rows]==['0.5','1.0','1.5','2.0']

def x(t):
    return 76+322*t

def y(rate):
    return 385-254*rate

def label(a,b,s,size=16,color='#c4d1e3',anchor='middle',weight=400):
    print(f'<text x="{a}" y="{b}" fill="{color}" text-anchor="{anchor}" '
          f'font-size="{size}" font-weight="{weight}">{s}</text>')

def marks(a,b,kind):
    if kind=='actual':
        print(f'<circle cx="{a}" cy="{b}" r="5.5" fill="#65f0db" stroke="#0b1322" stroke-width="1.4"/>')
    else:
        print(f'<path d="M{a} {b-11}l11 11 -11 11 -11 -11Z" stroke="#ffbd80" stroke-width="2.5" fill="none"/>')

print('''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="465" viewBox="0 0 800 465" role="img" aria-labelledby="title desc">
<title id="title">Ten primes on 2,304 fresh scales</title>
<desc id="desc">The observed fraction tracks the adjusted forecast at four radii. At twice the predicted median, coverage remains below the proposed limiting curve.</desc>
<rect width="800" height="465" rx="15" fill="#0b1322"/>
<g font-family="DejaVu Sans, sans-serif">''')
label(34,44,'Ten primes on 2,304 fresh scales',26,'#f9fafc','start',700)
marks(44,83,'actual')
label(61,89,'Observed',17,'#65f0db','start')
marks(198,83,'forecast')
label(219,89,'Size-adjusted forecast',17,'#ffbd80','start')
print('<path d="M454 83h39" stroke="#bcabff" stroke-width="3" stroke-dasharray="7 5"/>')
label(503,89,'Proposed limit',17,'#bcabff','start')
for i in range(5):
    level = y(i/4)
    print(f'<path d="M76 {level}H747" stroke="#35445a"/>')
    label(65,level+5,str(25*i)+'%',15,anchor='end')
    label(x(i/2),410,f'{i/2:g}×')
curve = ' '.join(f'{x(i/100):.2f},{y(1-2**(-(i/100)**2)):.2f}' for i in range(201))
print(f'<polyline fill="none" stroke="#bcabff" stroke-width="2.7" stroke-dasharray="7 5" points="{curve}"/>')
for row in rows:
    t = float(row['multiplier'])
    actual,forecast = (float(row[m])/int(row['n']) for m in ('scales','expected_scales'))
    marks(x(t),y(forecast),'forecast')
    marks(x(t),y(actual),'actual')
    label(x(t),y(actual)+36,f'{actual:.1%}',17,'#65f0db',weight=700)
label(399,446,'Search radius as a multiple of the predicted median',17)
print('</g></svg>')
