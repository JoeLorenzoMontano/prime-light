"""Manufactured positive control from a hidden shape inside the allowed family."""
from planar import *
from alignment import compare

def main():
    folder=Path('control')
    folder.mkdir(exist_ok=True)
    # Fixed shape and scale defined independently of the 16 starts.
    a=np.array([.18,.06,.05,.04,.018,.022,-.05])
    f=Drum(40,14).eig(a,TOT)*2950
    path=folder/'generated.csv'
    np.savetxt(path,(f/500)[:,None],delimiter=',',header='reference',comments='')
    train(path,folder)
    evaluate(path,folder)
    t=np.arange(4096)*2*np.pi/4096
    state=json.loads((folder/'frozen.json').read_text())
    e,m,rot,mir,_=compare(t,radius(t,a),state['ranked'][0]['a'])
    print('Control winner radial relative RMS',e)
    (folder/'truth.json').write_text(json.dumps(dict(a=a.tolist(),scale=2950,
        rms_relative_radius=e,max_relative_radius=m,aligned_rotation=rot,reflected=mir),indent=2)+'\n')

if __name__=='__main__':
    main()
