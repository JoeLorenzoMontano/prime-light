"""Generate a second walk over the first four boxes or compare its trace."""
from pathlib import Path
from sys import argv

def source():
    s=Path('../isolation/direct.cpp').read_text()
    s=s.replace('assert(j==19','assert(j==18')
    s=s.replace('array<vector<U>,3> groups;', 'vector<U> trial;')
    s=s[:s.index('        U key=')] + '''        if(level<2)return;
        for(auto x:n)for(auto p:trial){
            if(p*p*p>x)break;
            if(x%p==0)return;
        }
        cout<<h<<' '<<a<<' '<<b<<' '<<ten_primes(n)<<'\\n';
    }
''' + s[s.index('    void run(){'):]
    s=s.replace('groups[0].reserve(30000000);','for(U p=1009;p<=100000;p+=2)if(prime(p))trial.push_back(p);')
    s=s[:s.index('        for(int i=0;i<3;i++){')] + s[s.index('        cout.flush();'):]
    return s.replace('    cout<<"h cutoff survivors isolated hits isolated_hits\\n";','')


if __name__=="__main__":
    if len(argv)==1:
        print(source())
    else:
        hs={int(s.split()[1]) for s in Path(argv[1]).read_text().splitlines()[:4]}
        target=set()
        with open(argv[2]) as f:
            for line in f:
                col=line.split()
                if len(col)==13 and int(col[0]) in hs:
                    h,a,b,*p=map(int,col)
                    target.add((h,a,b,int(not any(p))))
        alt=[tuple(map(int,s.split())) for s in Path(argv[3]).read_text().splitlines()]
        assert len(hs)==4 and {x[0] for x in alt}==hs
        assert len(alt)==len(target) and set(alt)==target
        print('Independent enumeration matched',len(alt),'cube-root starts and',
              sum(x[-1] for x in alt),'genuine starts on four scales.')
