"""Run from the same directory as network.py and resonator.py."""
from network import *
import json,base64
def compress(m,z):
    # Relative fields on the mapped patch. For the selected modes z+1=s.
    f=m.mode(1+z,np.linspace(0,1,27),np.linspace(0,1,85))
    f=f/np.max(abs(f))
    return base64.b64encode(np.rint(np.stack([f.real,f.imag])*126).astype('i1').tobytes()).decode()
def geometry():
    rows=[];out=[]
    for radius in [.98,.99,.995,.999,1.,1.001,1.005,1.01,1.02]:
        m=Model(radius,8,15,62)
        p=parts(m); vals=band(poles(matrix(*p)))
        bright=vals[-vals.real>.6]
        assert len(bright)==10
        for z in vals: rows.append([radius,len(p[0]),z.real,z.imag,2*z.imag])
        out.append(dict(r=radius,count=len(p[0]),modes=[[z.imag,-z.real] for z in vals],
                        maps=[compress(m,z) for z in bright]))
    with open('shapes.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['radius','branches','real','imag','twice_imag']);w.writerows(rows)
    Path('runs.js').write_text('const runs='+json.dumps(out,separators=(',',':'))+';')
def extended():
    m=Model(1,11,22,89)
    p=parts(m,47,10)
    z=poles(matrix(*p))
    z=z[(z.imag>=5)&(z.imag<=40)&(-z.real>.6)&(-z.real<1.5)]
    import mpmath as mp
    refs=[float(mp.im(mp.zetazero(i))) for i in range(mp.nzeros(10)+1,mp.nzeros(80)+1)]
    print(len(p[0]),len(z),len(refs))
    if len(z)==len(refs):
        err=np.abs(np.array(refs)-2*z.imag)
        np.savetxt('extended.csv',np.column_stack([refs,2*z.imag,-z.real,err]),delimiter=',',header='reference,twice_imag,decay,error',comments='')
        print(err)
if __name__=='__main__':geometry();extended()
