// Independent check of the final three columns of density.csv.
// c++ -O3 -std=c++17 forward.cpp -o forward && ./forward < density.csv
// Enumerate starting pairs by t,d from ../center/README.md, never by the
// residue of the final prime dot. Test primality by exact trial division.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using I = long long;
const I cap=1000000000;

vector<int> primes;
bool prime(I n) {
    if(n<=7) return false;
    for(int p:primes){
        if(I(p)*p>n) return true;
        if(n%p==0) return false;
    }
    abort(); // The trial table must cover the entire square root.
}

struct Count {
    int position=0, sieve=0, complete=0, rows=0;
    I first=cap+1, firstFull=cap+1;
} result[4][4];

void scan(int r, int M) {
    // Order parents, permitting d=0 for the first two tests. A prime
    // interior has 3 not dividing t. The screen at 7 forces 7 | d,t.
    // d,t have the same parity. Every such pair is realized. If even,
    // use W=(0,2), X=(t/2,d/2-1). If odd, choose s=+t or -t congruent
    // to d-2 mod 4 and use W=(3,1), X=((3(d-2)+s)/4,(d-2-s)/4).
    auto sq=[](I n){ return n*n; };
    for(I d=0; 3*sq(M*d-6)<=4*cap; d+=7){
        I nearest=d?M*d-6:2;
        for(I t=d%2?7:14; sq(M*t)+3*sq(nearest)<=4*cap; t+=14) {
            if(t%3==0) continue;
            // For d=0, norms repeat in pairs, so keep positive k only.
            auto f=[=](int m,int k){ return (sq(m*t)+3*sq(m*d+2*k))/4; };
            bool ok=true, full=d>0;
            auto test=[&](I n) {
                for(int p:{5,11,13,17,19}) if(n%p==0) ok=false;
                full=full&&prime(n);
            };
            test(f(1,-1)); test(f(1,1));
            for(int m=5; m<=M; m*=5)
                for(int k:{-3,-1,1,3}) test(f(m,k));
            for(int k:{-3,-1,1,3}){
                if(!d&&k<0) continue;
                I p=f(M,k);
                if(p>cap||!prime(p)) continue;
                I bound=1000000;
                for(int j=0;j<4;j++,bound*=10) if(p<=bound) {
                    auto &c=result[r][j];
                    c.position++; c.sieve+=ok; c.complete+=full;
                    // One row contributes its least interior here.
                    c.rows+=full&&k==-3;
                    c.first=min(c.first,p);
                    if(full) c.firstFull=min(c.firstFull,p);
                }
            }
        }
    }
}

int main(){
    for(int n=2;n<=33000;n++){
        int f=2;
        while(f*f<=n&&n%f) ++f;
        if(f*f>n) primes.push_back(n);
    }
    // Positions count distinct prime values by the unique reverse
    // step in RAYS.md and uniqueness of the positive representation.
    scan(1,5); scan(2,25); scan(3,125);
    string header; getline(cin,header);
    for(I j=0,bound=1000000; j<4;j++,bound*=10) for(int r=1;r<=3;r++){
        Count c=result[r][j];
        cout<<bound<<" depth "<<r<<" position "<<c.position<<" sieve "<<c.sieve
            <<" complete "<<c.complete<<" rows "<<c.rows;
        if(c.first<=cap) cout<<" first "<<c.first;
        if(c.firstFull<=cap) cout<<" first complete "<<c.firstFull;
        cout<<'\n';
        I x,d,split,norm,a,b,z; char comma;
        if(!(cin>>x>>comma>>d>>comma>>split>>comma>>norm>>comma>>a>>comma>>b>>comma>>z)
           ||x!=bound||d!=r||a!=c.position||b!=c.sieve||z!=c.complete) return 1;
    }
}
