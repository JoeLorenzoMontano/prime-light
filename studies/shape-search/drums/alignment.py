"""Post-fit geometry check. Rotation and mirror alignment on the polar grid."""
from planar import *
def compare(t,target,a):
    y=radius(t,a)
    opts=[]
    n=len(t)
    for mirror,u in enumerate((y,np.roll(y[::-1],1))):
        cross=np.fft.ifft(np.conj(np.fft.fft(u))*np.fft.fft(target)).real
        lag=int(np.argmax(cross))
        aligned=np.roll(u,lag)
        resid=(aligned-target)/np.mean(target)
        opts.append((rmse(resid),max(abs(resid)),lag*360/n,mirror,aligned))
    return min(opts,key=lambda p:p[0])
def main():
    folder=Path('results')
    state=json.loads((folder/'frozen.json').read_text())
    t=np.arange(4096)*(2*np.pi/4096)
    target=radius(t,np.array(state['ranked'][0]['a']))
    fields=[]
    with (folder/'alignment.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['stage','start','training_rmse_hz','relative_rms','relative_max','rotation_deg','reflected'])
        for x in state['ranked']:
            e,m,rot,mir,aligned=compare(t,target,x['a'])
            w.writerow(['final',x['start'],x['train_rmse'],e,m,rot,mir])
            print('final',x['start'],x['train_rmse'],e,m)
            fields.append(aligned)
        for i,e0,a,e1 in state['starts']:
            e,m,rot,mir,_=compare(t,target,a)
            w.writerow(['screen',i,e0,e,m,rot,mir])
            print('screen',i,e0,e,m)
    np.savetxt(folder/'contours.csv',np.column_stack([t,*fields])[::16],delimiter=',',
               header='theta_rad,drum_1,drum_2,drum_3,drum_4,drum_5',comments='')
if __name__=='__main__':main()
