"""Alternative numerical resolutions and reflection domains chosen by their angles."""
from generate import save,np
def run(q):
    if q=='check':save('circle_fine',step=.25,y0=.805,tilt=.018,margin=5.1,Q=217)
    elif q=='4':save('square_angle',w=2*np.cos(np.pi/4),y0=.646,tilt=.020)
    elif q=='5':save('fifth_angle',w=2*np.cos(np.pi/5),y0=.532,tilt=.020)
    else:raise ValueError(q)
if __name__=='__main__':
    import sys
    for q in sys.argv[1:] or ['check','4','5']:run(q)
