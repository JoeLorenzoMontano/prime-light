"""Resolution check. Repeat with another height, grid, mode margin and integration contour."""
from extend import *
if __name__=='__main__':
    t,r=extended(calibration(),step=.0625,y0=.784,Q=287,tilt=.0145,sz=98304,margin=5.4)
    np.savetxt(HERE/'confirm.csv',np.column_stack((t,r.real,r.imag)),delimiter=',',comments='',header='t,real,imag',fmt=['%.8f','%.16g','%.16g'])
