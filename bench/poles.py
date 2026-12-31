"""Independent predictions from component values, including the source and scope model."""
import argparse
import numpy as np
from scipy.linalg import eigvals
import csv
def predict(path, extra_nf=0, source=50, series=60, shunt=11, pf=20, scope=1e6):
    with open(path,encoding="utf-8-sig") as f:
        lines=list(csv.reader(f))[1:]
    if (len(lines)!=16 or any(len(v)!=4 or int(v[0])!=k for k,v in enumerate(lines))
        or lines[0][3].strip()):
        raise ValueError("Expected branches 0 through 15, four columns, blank capacitance only at 0.")
    R=np.array([float(row[1]) for row in lines])
    L=np.array([float(row[2])*1e-3 for row in lines])
    C=np.array([float(row[3])*1e-9 for row in lines[1:]])
    C[8]+=extra_nf*1e-9
    pars=np.r_[R,L,C,source,series,shunt,pf,scope]
    if not np.all(np.isfinite(pars)&(pars>0)):
        raise ValueError("Every component must be finite and positive.")
    # Source returns to zero but its output remains connected.
    # State vector = branch currents, capacitor voltages, OUT voltage.
    G=1/(source+series)+1/shunt+1/scope
    A=np.zeros((32,32))
    A[:16,:16]=np.diag(-R/L)
    A[:16,-1]=1/L
    A[1:16,16:31]=-np.diag(1/L[1:])
    A[16:31,1:16]=np.diag(1/C)
    A[-1,:16]=-1/(pf*1e-12)
    A[-1,-1]=-G/(pf*1e-12)
    return eigvals(A)/(2*np.pi*1000)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--extra-nf",type=float,default=0,help="Additional capacitance across branch 9 capacitor in nF")
    for name,val in zip(["source","series","shunt","pf","scope"],[50,60,11,20,1e6]):
        p.add_argument("--"+name,type=float,default=val)
    args=vars(p.parse_args())
    try: z=predict(args.pop("csv"),**args)
    except (OSError,ValueError) as e:p.error(str(e))
    print("Frequency in Hz, dimensionless decay. * indicates the fixed selection window.")
    for a in z[np.argsort(z.imag)]:
        if 5<=a.imag<=16:
            print(f"{a.imag*1000:10.3f}   {-a.real:8.4f}", "*" if 0<-a.real<1.5 else "")
