"""Fourier evaluation of a contour-shifted Riemann Xi. No zeta or root tables."""
import numpy as np

def kernel(u,alpha,terms):
    # On the other half use K(-u+i alpha)=conj(K(u+i alpha)).
    z=u+1j*alpha
    r=np.pi*np.exp(2*z)
    v=np.zeros(len(z),complex)
    for n in range(1,terms+1):
        q=r*n*n
        v+=q*(2*q-3)*np.exp(-q)
    return 4*np.exp(z/2)*v
