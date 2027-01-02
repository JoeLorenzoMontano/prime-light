"""Plot the rate at the largest cutoffs. Run from this directory."""
from math import sqrt
import csv

def read(name):
    with open(name) as f:
        return list(csv.DictReader(f))

a,=[r for r in read("../validation/results.csv") if r["band"]=="all" and r["k"]=="10"
    and r["model"]=="integrated" and r["multiplier"]=="2.0"]
b,=[r for r in read("results.csv") if r["band"]=="all" and r["order"]=="32" and r["cutoff"]=="double"]
c=read("followup.csv")
observed=sum((len(row.split())-1)//2 for r in c for row in open("repeat"+r["j"]+".txt"))
trials=[("Prior sample",int(a["n"]),int(a["starts"]),float(a["expected_starts"])),
        ("First stage",int(b["n"]),int(b["starts"]),float(b["forecast_starts"])),
        ("Follow-up",sum(int(r["n"]) for r in c),observed,sum(float(r["starts64"]) for r in c))]

def text(x,y,s,size=15,color="#c5d5e6",anchor="start",weight=400):
    print(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" '
          f'font-size="{size}" font-weight="{weight}">{s}</text>')

print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 391" role="img" aria-labelledby="title desc">
<title id="title">How often did a start produce ten primes?</title>
<desc id="desc">All three samples had fewer successes than forecast. Only the first stage fell outside its two-deviation reference range.</desc>
<rect width="860" height="391" rx="14" fill="#0b1322"/>
<g font-family="DejaVu Sans, sans-serif">''')
text(26,40,"Successful starts as a share of the forecast",24,"#f7fbff",weight=700)
text(27,70,"Largest search radius in each band. The model predicts 100%.",16)
def x(delta):
    return 464+delta*60
for i in (-4,-2,0,2,4):
    col="#e2edf8" if i==0 else "#26384e"
    print(f'<path d="M{x(i)} 113V312" stroke="{col}" stroke-width="1.4"/>')
    text(x(i),103,f"{100+i}%",14,anchor="middle")
for k,(name,n,m,lam) in enumerate(trials):
    y=143+70*k
    width=200/sqrt(lam)
    diff=100*(m/lam-1)
    col="#ffb570" if abs(diff)>width else "#65f0db"
    text(27,y-1,name,18,"#ecf3fb",weight=700)
    text(27,y+20,f"{n:,} scales",14)
    print(f'<path d="M{x(-width):.2f} {y}H{x(width):.2f}" stroke="#587796" stroke-width="10" stroke-linecap="round"/>')
    print(f'<circle cx="{x(diff):.2f}" cy="{y}" r="9" stroke="#0b1322" stroke-width="2" fill="{col}"/>')
    text(830,y-1,f"{100+diff:.2f}%",18,col,"end",700)
    text(830,y+20,f"{m:,} / {round(lam):,}",13,anchor="end")
print('<path d="M30 348H67" stroke="#587796" stroke-width="10" stroke-linecap="round"/>')
text(84,354,"Forecast ± 2 reference standard deviations",15)
for x0,label,col in [(468,"Observed","#65f0db"),(613,"Outside range","#ffb570")]:
    print(f'<circle cx="{x0}" cy="348" r="7" fill="{col}"/>')
    text(x0+15,354,label,15)
print('</g></svg>')
