"""Run each exported .cir directly in the shared ngspice library in its own process.
Python + numpy/scipy, libngspice with standard sharedspice API, tested on Linux.
"""
from network import *
import ctypes as ct,ctypes.util,sys,subprocess
from scipy.interpolate import CubicSpline
class Info(ct.Structure):
    _fields_=[('name',ct.c_char_p),('type',ct.c_int),('flags',ct.c_short),
              ('real',ct.POINTER(ct.c_double)),('complex',ct.c_void_p),('length',ct.c_int)]
def run(filename):
    lib=ct.CDLL(ctypes.util.find_library('ngspice') or 'libngspice.so.0')
    @ct.CFUNCTYPE(ct.c_int,ct.c_char_p,ct.c_int,ct.c_void_p)
    def log(message,*args):
        s=message.decode(errors='replace')
        if 'error' in s.lower() or 'warning' in s.lower() or 'ngspice-' in s.lower() or 'abort' in s.lower():print(s,flush=True)
        return 0
    @ct.CFUNCTYPE(ct.c_int,ct.c_int,ct.c_bool,ct.c_bool,ct.c_int,ct.c_void_p)
    def exitcb(code,*args):
        print('Simulator exit code',code)
        return 0
    lib.ngSpice_Init(log,None,exitcb,None,None,None,None)
    lib.ngSpice_Command(b'set nomoremode')
    lib.ngSpice_Command(b'set noaskquit')
    if lib.ngSpice_Command(('source '+filename).encode())!=0:raise ValueError(filename)
    if lib.ngSpice_Command(b'run')!=0:raise RuntimeError('ngspice run failed')
    lib.ngGet_Vec_Info.restype=ct.POINTER(Info)
    def vec(name):
        v=lib.ngGet_Vec_Info(name).contents
        if not v.real or v.length<1:raise RuntimeError('Missing vector')
        return np.ctypeslib.as_array(v.real,(v.length,)).copy()
    return vec(b'time'),vec(b'v(out)')
if __name__=='__main__':
    if len(sys.argv)==1:
        for s in ['smooth','compact-modular','modular']:
            subprocess.run([sys.executable,'-B',__file__,s],check=True)
        raise SystemExit
    stem=sys.argv[1]
    assert stem in ['smooth','compact-modular','modular']
    t,y=run(stem+'.cir')
    print(stem,len(t),'samples. V range',min(y),max(y),'stop',t[-1])
    assert t[-1]>.00319
    x=np.arange(500 if stem=='modular' else 300)*.04
    t_eval=x/(2*np.pi*1000)+(0 if stem=='smooth' else 1.051e-6)
    samples=CubicSpline(t,y)(t_eval)
    np.savetxt(stem+'-spice.csv',np.c_[t_eval,samples],delimiter=',',header='time_s,volts',comments='')
    if stem=='modular':
        z=band(pencil(samples));a=2*z.imag
    else:
        from pulse import rates
        a=rates(samples)
    print('Extracted doubled rates',a)
    ref=np.loadtxt('matched.csv',delimiter=',',skiprows=1)[:,0][:10 if stem=='modular' else 4]
    if len(a)!=len(ref):raise ValueError('unexpected mode count')
    np.savetxt(stem+'-extracted.csv',np.c_[ref,a,abs(ref-a)],delimiter=',',header='reference,pulse_estimate,abs_error',comments='')
    print('Max difference from reference:',max(abs(ref-a)))
