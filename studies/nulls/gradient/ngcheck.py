"""Read the generated .cir file into libngspice and compare AC responses to the branch solver."""
import ctypes as ct, ctypes.util
from network import *
class Pair(ct.Structure):
    _fields_=[('real',ct.c_double),('imag',ct.c_double)]
class Info(ct.Structure):
    _fields_=[('name',ct.c_char_p),('type',ct.c_int),('flags',ct.c_short),('real',ct.POINTER(ct.c_double)),('complex',ct.POINTER(Pair)),('length',ct.c_int)]
def main():
    lib=ct.CDLL(ctypes.util.find_library('ngspice') or 'libngspice.so.0')
    @ct.CFUNCTYPE(ct.c_int,ct.c_char_p,ct.c_int,ct.c_void_p)
    def on_log(message,*args):
        m=message.decode(errors='replace')
        if any(s in m.lower() for s in ['warning','error','ngspice-','abort']):print(m,flush=True)
        return 0
    @ct.CFUNCTYPE(ct.c_int,ct.c_int,ct.c_bool,ct.c_bool,ct.c_int,ct.c_void_p)
    def on_exit(code,*args):
        print('Simulator exit code',code)
        return 0
    assert lib.ngSpice_Init(on_log,None,on_exit,None,None,None,None)==0
    lib.ngGet_Vec_Info.restype=ct.POINTER(Info)
    def call(cmd):
        if lib.ngSpice_Command(cmd.encode())!=0:raise RuntimeError(cmd)
    def vec(name):
        v=lib.ngGet_Vec_Info(name.encode()).contents
        if v.complex:return np.array([v.complex[j].real+1j*v.complex[j].imag for j in range(v.length)])
        return np.ctypeslib.as_array(v.real,(v.length,)).copy()
    os.chdir(H)
    call('set nomoremode');call('set noaskquit')
    call('source gradient.cir');call('run')
    f=vec('frequency').real
    r=2*vec('v(port)')-1
    assert len(r)==len(f)==9201
    parts=components(*synth(*input_data()),.25)
    check=circuit(parts,f/500)
    print('Grid max |difference|',max(abs(check-r)),flush=True)
    assert max(abs(check-r))<2e-10
    np.savetxt(H/'spice_grid.csv',np.column_stack([f,r.real,r.imag,abs(check-r)]),header='f_Hz,real,imag,abs_difference',comments='',delimiter=',',fmt='%.15e')
    a=np.genfromtxt(H/'dips.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    out=[]
    for row in a[(a['geometry']=='base')&(a['a']==.25)]:
        freq=row['f_Hz']
        call(f'ac lin 1 {freq:.17e} {freq:.17e}')
        measured=vec('frequency')[0].real
        assert abs(measured-freq)<1e-6
        q=2*vec('v(port)')[0]-1
        out.append(dict(index=row['index'],f_Hz=measured,real=q.real,imag=q.imag,magnitude=abs(q),abs_difference=abs(q-row['real']-1j*row['imag'])))
    print('Maximum simulated |R| at predicted dips',max(row['magnitude'] for row in out))
    print('Maximum dip residual difference',max(row['abs_difference'] for row in out))
    output('spice_dips',out)
if __name__=='__main__':main()
