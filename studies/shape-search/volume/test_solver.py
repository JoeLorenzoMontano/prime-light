"""Check spectral assembly against a direct tensor rule and exact boxes."""
from solver import *
import unittest

def direct(p,d):
    # Compute gradients directly with a dense, higher-order 3D integration rule.
    i,j,k=np.array([(i,j,k) for k in range(d+1) for i in range(d+1) for j in range(d+1)
              if 5*i+7*j+9*k<=5*d]).T
    t,w,P,D=basis(d,15)
    u,v,s=np.indices((len(t),)*3).reshape(3,-1)
    A=P[u[:,None],i]*P[v[:,None],j]*P[s[:,None],k]
    X=D[u[:,None],i]*P[v[:,None],j]*P[s[:,None],k]
    Y=P[u[:,None],i]*D[v[:,None],j]*P[s[:,None],k]
    Z=P[u[:,None],i]*P[v[:,None],j]*D[s[:,None],k]
    def height(x,y):
        a,b,c,e,f,g=p[2:]
        X,Y=2*x-1,2*y-1
        return p[1]*np.exp(a*X+b*Y+c*X*Y+e*(1.5*X**2-.5)+f*(1.5*Y**2-.5)+g*(1.5*X**2-.5)*Y)
    h=height(t[u],t[v])
    # Complex-step derivatives independently check roof gradients.
    dx=height(t[u]+1e-16j,t[v]).imag*1e16
    dy=height(t[u],t[v]+1e-16j).imag*1e16
    F=(w[u]*w[v]*w[s]*h*p[0])[:,None]
    grad=[X-(t[s]*dx/h)[:,None]*Z,(Y-(t[s]*dy/h)[:,None]*Z)/p[0], Z/h[:,None]]
    K=sum(g.T@(F*g) for g in grad)
    M=A.T@(F*A)
    return np.sqrt(eigh(K,M,eigvals_only=True)[1:15])

class TestSolver(unittest.TestCase):
    def test_box(self):
        for a,b in [(.69,.42),(.52,.26),(.85,.65)]:
            f=tones([a,b,0,0,0,0,0,0],18,14)
            np.testing.assert_allclose(f,box(a,b,14),rtol=2e-6)
    def test_tilt(self):
        p=[.7,.44,.21,.13,-.17,.12,-.15,.082]
        np.testing.assert_allclose(tones(p,6,14),direct(p,6),rtol=1e-8)
    def test_reflection(self):
        p=np.array([.7,.44,.21,.13,-.17,.12,-.15,.082])
        r=p.copy();r[[3,4,7]]*=-1
        np.testing.assert_allclose(tones(p,12,14),tones(r,12,14),atol=1e-8,rtol=0)
    def test_nested(self):
        p=np.array([.7,.44,.21,.13,-.17,.12,-.15,.082])
        self.assertTrue(np.all(tones(p,12,14)<=tones(p,9,14)+1e-8))
if __name__=="__main__":unittest.main()
