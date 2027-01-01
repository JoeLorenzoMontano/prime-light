"""Optional recalculation from the geometry. Bundled coefficients are never overwritten."""
from network import H,np,input_data
from cavity import closed,compress
for label,bend in [('',0.),('_up',.0001),('_down',-.0001)]:
    E,W=compress(*closed(23,106,bend))
    e,w=input_data(label)
    assert len(E)==len(e)
    print('Wall',bend,'terms',len(E),'max relative energy / absolute weight discrepancies',max(abs(E-e)/(1+e)),max(abs(W-w)))
    np.savetxt(H/('regenerated'+label+'.csv'),np.column_stack([E,W]),header='energy,weight',comments='',delimiter=',')
