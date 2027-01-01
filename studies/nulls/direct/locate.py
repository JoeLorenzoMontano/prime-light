"""Stricter follow-up on the longer and more coarsely sampled wave sweep."""
from readout import *
if __name__=='__main__':
    t,z=data('extended')
    for n in (18,28):
        q=minima(t,z,n=n)
        print(n,len(q),sum(row['deep'] for row in q),max(row['amplitude'] for row in q),flush=True)
        save('extended_'+str(n),q)
    if (HERE/'confirm.csv').exists():
        t,z=data('confirm')
        q=minima(t,z,n=18)
        print('confirm',len(q),sum(row['deep'] for row in q),max(row['amplitude'] for row in q),flush=True)
        save('confirm_18',q)
