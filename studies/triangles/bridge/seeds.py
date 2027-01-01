"""Extract sub-box certificates from scales.js. Run python3 seeds.py < ../../../scales.js > seeds"""
import json
import sys
data=json.loads(sys.stdin.read().strip().split('=',1)[1].rstrip(';'))
hits={}
for h,a,b in data['second']:
    hits[h]=min(hits.get(h,(3361,0,0)),(max(a,abs(b)),a,b))
for h,c,d,*_ in data['rows']:
    _,a,b=hits.get(h,(0,0,0))
    print(h,c,d,a,b)
