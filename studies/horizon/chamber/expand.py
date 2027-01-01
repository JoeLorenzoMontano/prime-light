"""Exploratory wider band, same reflection data. No integer labels in peak estimation."""
from readout import *
if __name__=='__main__':
    for tag in ['circle_fine','circle']:
        t,s=read(tag)
        rows,u,c=scan(t,s,limit=4.62,threshold=.0017)
        print(tag,len(rows),[round(r['exp_frequency'],6) for r in rows])
        save(tag+'_wide',rows)
