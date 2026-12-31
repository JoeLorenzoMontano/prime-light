"""Analyze the 20 us bench pulse. Only NumPy and SciPy required. See README.md."""
import argparse
import os
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.signal import butter, sosfiltfilt
from scipy.linalg import svd, eigvals

def read(path):
    a = np.loadtxt(path, skiprows=1, delimiter=",",ndmin=2)
    if a.shape[1]!=2 or len(a)<100 or not np.isfinite(a).all():
        raise ValueError("Use one header, then two columns of numeric seconds and volts.")
    t, y = a.T
    dt = np.diff(t)
    if (dt<=0).any() or np.max(np.abs(dt/np.median(dt)-1))>0.01:
        raise ValueError("Need uniform, strictly increasing sample times to within 1%.")
    fs = 1/np.median(dt)
    if fs<999900 or t[0]>-19.99e-6 or t[-1]<.0020999:
        raise ValueError("Need at least 1 MS/s and coverage from -20 us to +2.1 ms, zero at the leading edge.")
    base = y[t < -3e-6]
    y = y-np.mean(base)
    if np.ptp(y)==0:
        raise ValueError("Flat trace. Check the trigger, input and scope scale.")
    return t, y, fs, np.std(base)

def pilot(t,y,L_mH):
    # Estimate frequency from a padded FFT, then fit phase, offset, frequency and decay.
    # Units for the optimizer are ms, kHz and mV.
    mask=(t>=25e-6)&(t<=.0005)
    x=(t[mask]-t[mask][0])*1e3
    v=y[mask]*1e3
    n=len(x)*8
    f=np.fft.rfftfreq(n,x[1])
    ft=np.abs(np.fft.rfft(v-v.mean(),n=n))
    use=(f>2)&(f<40)
    f0=f[use][np.argmax(ft[use])]
    def basis(freq,decay):
        angle=2*np.pi*freq*x
        return np.column_stack([np.exp(-decay*x)*np.cos(angle),
                                np.exp(-decay*x)*np.sin(angle),np.ones_like(x)])
    def residual(p):
        B=basis(*p)
        return B@np.linalg.lstsq(B,v,rcond=None)[0]-v
    opt=least_squares(residual,[f0,10],bounds=([2,.01],[40,100]))
    freq,decay=opt.x
    err=np.linalg.norm(opt.fun)/max(np.linalg.norm(v-v.mean()),1e-12)
    print("Single damped sinusoid fit over 25 to 500 us")
    print(f"Frequency {freq:.4f} kHz   Period {1000/freq:.3f} us   Decay time {1000/decay:.2f} us")
    print(f"Relative RMS residual {100*err:.2f}%")
    if not opt.success or err>.2 or np.ptp(v)<.01:
        print("Unreliable fit. Check ringing, trace units and clipping before using these numbers.")
        return
    extra=2*L_mH*decay-20
    print(f"Approx. excess series loss {extra:.3f} ohm assuming L={L_mH:g} mH and 10 + 10 ohm known losses.")
    print("Includes leads and capacitor ESR. Negative values indicate measurement error or inaccurate assumptions.")

def modes(t,y,fs):
    # Low-pass before resampling. No reference heights enter the estimator.
    smooth=sosfiltfilt(butter(5,48000,fs=fs,output="sos"),y)
    q=np.arange(300)*.04/(2*np.pi*1000)
    z=CubicSpline(t,smooth)(q)[80:]
    H=np.lib.stride_tricks.sliding_window_view(z,81)
    U,S,Vh=svd(H[:,:80],full_matrices=False)
    if S[15]<=S[0]*1e-13:
        raise ValueError("Too little independent signal for the 16th-order fit.")
    M=((U[:,:16].T@H[:,1:])@Vh[:16].T)/S[:16]
    rates=np.log(eigvals(M))/.04
    ok=(rates.real<0)&(rates.real>-1.5)&(rates.imag>=5)&(rates.imag<=16)
    return rates[ok][np.argsort(rates[ok].imag)]

def compare(z):
    f=z.imag*1000
    print("Selected fitted modes. Decays are sensitive to noise, losses and the fit window.")
    print("      Hz     decay time, us")
    for a in z: print(f"{1000*a.imag:10.3f}     {-1e3/(2*np.pi*a.real):10.3f}")
    # Comparison only. Keep all modes passing the fixed frequency and decay window.
    expected=500*np.array([14.134725141735,21.022039638772,25.010857580146,30.424876125860])

    print("Reference (Hz)",np.round(expected,3))
    if len(f)!=4:
        print("Screen failed. Expected exactly four selected modes.")
        return
    delta=f-expected
    print("Differences (Hz)",np.round(delta,3))
    print("Within 25 Hz for all four" if max(abs(delta))<=25 else "Screen failed. At least one difference exceeds 25 Hz.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('test',choices=['baseline','pilot','full'])
    p.add_argument('csv')
    p.add_argument('--mh',type=float,default=1.,help="Pilot measured inductance in mH")
    a=p.parse_args()
    if a.mh<=0: p.error("Inductance must be positive.")
    try:
        t,y,fs,noise=read(a.csv)
        print(f"Pretrigger RMS after centering {noise*1e6:.2f} uV")
        print(f"Pulse plateau midpoint {1000*np.median(y[(t>7e-6)&(t<13e-6)]):.3f} mV")
        print(f"Peak absolute signal after 25 us {1000*np.max(abs(y[(t>25e-6)&(t<.0021)])):.3f} mV")
        if a.test=='baseline':
            print("With no resonator, expect about 100 mV during drive and no sustained ringing.")
        elif a.test=='pilot': pilot(t,y,a.mh)
        else: compare(modes(t,y,fs))
    except (ValueError,OSError) as e: p.error(str(e))
if __name__=="__main__":
    main()
