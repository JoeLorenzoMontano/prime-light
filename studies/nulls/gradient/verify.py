"""Score archived predictions, compare the circuit, state and ngspice calculations."""
from network import *
def tab(name):return np.genfromtxt(H/(name+'.csv'),delimiter=',',names=True,dtype=None,encoding='utf8')
def main():
    dips=tab('dips')
    g=tab('targets')['gamma']
    rows=[]
    for tag in ['base','up','down','balanced']:
        batch=dips[dips['geometry']==tag]
        for a in np.unique(batch['a']):
            x=batch[batch['a']==a]
            assert len(x)==len(g)==30 and np.all(np.diff(x['t'])>0)
            e=x['t']-g
            rows.append(dict(geometry=tag,a=a,minima=len(x),near_nulls_below_1e_6=sum(x['magnitude']<1e-6),
                             max_magnitude=max(x['magnitude']),median_magnitude=np.median(x['magnitude']),
                             max_position_error=max(abs(e)),rms_position_error=np.mean(e**2)**.5))
            if tag=='base' and a==.25:
                assert max(abs(e))<5e-10 and max(x['magnitude'])<2e-10
            elif tag!='balanced':assert min(x['magnitude'])>1e-6
    output('scores',rows)
    checks=tab('algebra')
    assert min(checks['min_b'])>0 and min(checks['h0'])>0
    assert max(checks['max_circuit_scalar_delta'])<1e-11 and checks[0]['max_modulus_deviation']<1e-13
    t=dips[(dips['geometry']=='base')&(dips['a']==.25)]['t']
    pencils=tab('pencils')
    v=pencils[pencils['geometry']=='base']
    zeros=v[v['kind']=='zero'];poles=v[v['kind']=='pole']
    assert max(poles['real'])<0 and len(zeros)==len(poles)==167
    z=zeros[(zeros['t']>10)&(zeros['t']<102)]
    cluster=z[abs(z['real'])<1e-6]
    assert len(z)==73 and len(cluster)==30 and max(abs(t-cluster['t']))<1e-9
    print('In-band zeros, near-axis zeros, max |real| in cluster',len(z),len(cluster),max(abs(cluster['real'])))
    print('Minimum distance of other in-band zeros from axis',min(abs(z[abs(z['real'])>=1e-6]['real'])))
    for tag in ['base','up','down']:
        e,w=input_data('' if tag=='base' else '_'+tag)
        b,d=synth(e,w)
        q=np.linspace(10.002,101.998,101)
        c=circuit(components(b,d,.25),q)
        # Independent determinant-ratio check at generic points.
        rows=pencils[pencils['geometry']==tag]
        zeros=rows[rows['kind']=='zero'];poles=rows[rows['kind']=='pole']
        p=.5j*q[:,None]
        from_roots=np.exp(np.sum(np.log(p-zeros['real']-1j*zeros['imag'])-np.log(p-poles['real']-1j*poles['imag']),axis=1))
        assert max(abs(c-from_roots))<1e-10
    grid=tab('spice_grid');s=tab('spice_dips')
    assert len(grid)==9201 and len(s)==30
    assert max(grid['abs_difference'])<1e-10 and max(s['abs_difference'])<1e-10
    assert max(s['magnitude'])<3e-10
    assert max(abs(s['f_Hz']/500-t))<1e-10
    assert min(tab('components')['R_s_ohm'])>0
    jitter=tab('tolerance')
    for size,n in [(.0001,2675),(.001,606)]:
        group=jitter[jitter['multiplier']==size]
        assert len(group)==100 and sum(group['within_001'])==n and sum(group['at_boundary'])==0
    print('Circuit, scalar, ngspice and state checks passed')
if __name__=='__main__':main()
