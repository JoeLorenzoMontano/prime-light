"""Draw the plot from the finest calculation in three_walls.csv. Requires matplotlib."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator
d=np.genfromtxt("three_walls.csv", delimiter=",", names=True)
bg="#0a101d"; fg="#f2f7ff"; dim="#aabcda"; grid="#2c3950"; cyan="#61e5da"; amber="#ffc077"
fig=plt.figure(figsize=(10,5.25),dpi=180,facecolor=bg)
def say(x,y,v,c=fg,size=11,bold=False,ha="left"):
    fig.text(x,y,v,color=c,fontsize=size,va="center",ha=ha,weight="bold" if bold else "normal")
say(.045,.91,"Three different walls share six resonances",size=20,bold=True)
say(.045,.826,"The two smaller radii add distinct resonances in the selected band.",dim,12)
say(.045,.708,"BASE RADIUS",dim,9,True)
say(.272,.708,"▏ Riemann resonances",cyan,11,True)
say(.605,.708,"◆  Additional resonances",amber,11,True)
ax=fig.add_axes([.263,.239,.688,.398],facecolor=bg)
ax.set(xlim=(2,19.5),ylim=(-.5,2.5),yticks=[])
ax.xaxis.set_major_locator(FixedLocator([2,4,6,8,10,12,14,16,18]))
ax.tick_params(axis="x",colors=dim,length=0,pad=7,labelsize=10)
for sp in ax.spines.values():sp.set_visible(False)
for x in np.arange(2,20,2):ax.axvline(x,color="#1b2941",lw=.8,zorder=0)
for q in [1,2,3]:
    row=3-q
    ax.axhline(row,color=grid,lw=1.4,zorder=1)
    y=.239+.398*(row+.5)/3
    say(.045,y,("1.000","0.707","0.577")[q-1],fg,13,True)
    inset=fig.add_axes([.139,y-.059,.105,.118],facecolor=bg)
    inset.set_aspect("equal");inset.set_axis_off()
    x=np.linspace(0,.5,100);b=np.sqrt(1/q-x*x)
    inset.set(xlim=(-.02,.52),ylim=(.24,1.15))
    inset.fill_between(x,b,1.13,color="#233453")
    inset.vlines([0,.5],[b[0],b[-1]],1.13,color=dim,lw=1.2)
    inset.plot(x,b,color=fg,lw=1.8)
    sub=d[(d['q']==q)&(d['nx']==24)]
    for item in sub:
        f=item['frequency_hz']/1000
        if item['nearest_zeta_error_hz']<1:
            ax.plot([f,f],[row-.265,row+.265],color=cyan,lw=2.7,solid_capstyle='round')
        else:
            ax.plot(f,row,marker="D",color=amber,ms=7)
            ax.text(f,row+.22,f"{f:.3f}",color=amber,fontsize=9,ha='center',va='bottom')
say(.605,.137,"Simulated frequency (kHz)",dim,10,False,'center')
say(.045,.053,"Prime Light   /   1 kHz scale   •   Selected modes from 2 to 19.5 kHz   •   Only the lower walls are shown.",dim,9)
fig.savefig("three-walls.png",facecolor=bg)
