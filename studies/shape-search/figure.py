from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json
import numpy as np
from math import comb
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'text.color':'#f2f6ff','axes.labelcolor':'#bfcee2','xtick.color':'#bfcee2','ytick.color':'#bfcee2','axes.edgecolor':'#314056','axes.facecolor':'#0b1321','axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#0b1321'})
mint='#5ff3da';lilac='#c2a4ff';warn='#ffbb79';gray='#aec0d6'
base=Path(__file__).resolve().parent / 'open_search' / 'results'
z=json.loads((base/'locked.json').read_text())
x=np.linspace(0,.5,500)
def wall(a):
 c=a['stages'][-1]['heights']
 if c[0]<c[-1]:c=c[::-1]
 return sum(b*comb(5,i)*(2*x)**i*(1-2*x)**(5-i) for i,b in enumerate(c))
t=np.genfromtxt(base/'extension.csv',delimiter=',',names=True)
fig=plt.figure(figsize=(11.8,6.3),dpi=160)
fig.text(.051,.913,'What did eight tones reveal?',fontsize=26,weight='bold')
fig.text(.052,.845,'Prime Light   /   Simulated open waveguide   /   12 searches',fontsize=14,color=gray)
a=fig.add_axes([.054,.236,.399,.47]);a.set_aspect('equal',adjustable='box')
a.set_xlim(0,.5);a.set_ylim(.75,1.065)
a.set_xticks([0,.1,.2,.3,.4,.5]);a.set_yticks([.8,.9,1.])
a.grid(True,color='#a3bbd2',alpha=.12)
a.fill_between(x,wall(z[0]),1.065,color='#1c4656',alpha=.65)
a.text(.25,1.028,'Open above',ha='center',color='#c4e6f4',fontsize=12)
a.plot(x,wall(z[-1]),color=warn,lw=2)
for v in z[:-1]:a.plot(x,wall(v),color=mint,lw=5,alpha=.42)
a.plot(x,np.sqrt(1-x*x),lw=1.5,color='#ffffff',ls=(0,(4,4)))
a.set_title('The fitted lower wall',loc='left',pad=14,weight='bold',fontsize=16)
a.text(.022,.860,'11 runs overlap the arc',color=mint,fontsize=13)
a.text(.022,.822,'1 run settled lower',color=warn,fontsize=13)
a.set_xlabel('Horizontal position',labelpad=7,fontsize=12)
a.tick_params(axis='both',labelsize=11)
b=fig.add_axes([.547,.236,.408,.47]);b.set_xlim(0,31);b.set_ylim(-.4,.4)
b.set_yticks([-.4,-.2,0,.2,.4]);b.set_xticks([1,8,14,20,25,30])
b.set_title('Prediction error in scaled Hz',loc='left',pad=14,weight='bold',fontsize=16)
b.axvspan(0,8.5,color=lilac,alpha=.08);b.axhline(0,color=gray,lw=.85)
b.axvline(8.5,color=lilac,alpha=.52,ls='--',lw=1)
b.set_axisbelow(True);b.grid(True,axis='y',color='#a3bbd2',alpha=.14)
b.bar(t['index'],t['error_hz'],width=.63,color=[lilac]*8+[mint]*22)
b.text(4.1,.33,'Fit',ha='center',color=lilac,fontsize=13)
b.text(10,.33,'22 withheld tones',color=mint,fontsize=13)
b.tick_params(labelsize=11)
b.set_xlabel('Riemann zero number',labelpad=7,fontsize=12)
fig.text(.052,.066,'Only the selected resonances are shown. The model uses 500 Hz per unit of zero height.',color=gray,fontsize=13)
fig.savefig(Path(__file__).with_name('arc.png'))
