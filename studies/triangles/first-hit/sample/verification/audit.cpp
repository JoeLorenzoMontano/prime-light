// Independent re-enumeration of the first productive radius. No roots modulo p.
// Adapted from PrimeLight-Joint/test/negative.cpp.  Build using run.sh.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
#include <cassert>
#include <omp.h>
using namespace std;
using U = uint64_t;
using I = int64_t;
#ifdef NDEBUG
#error Compile with assertions enabled
#endif
constexpr int D = 2*3*13*19, group = 8*D;
constexpr int primes[] = {31,37,43,61,67,73,79,97,103,109,127,139,151};
constexpr int countP = size(primes);
constexpr int M[]={1,1,5,5,5,5,25,25,25,25};
constexpr int R[]={-1,1,-3,-1,1,3,-3,-1,1,3};
constexpr int mod(int a, int p){return (a%p+p)%p;}
struct Pattern {
    int j;
    I h,c,d;
    int k,cap,x0,y0;
    int best=0,a=0,b=0;
    U exception_tests=0, exception_hits=0;
    U value(int x,int y,int i) const {
        I s=I(M[i])*x-3*R[i]*d, t=I(M[i])*y+R[i]*c;
        return U(s*s)+3*U(t*t);
    }
    // A failure is conclusive. No claim of primality from this predicate.
    static bool maybe(U n) {
        if(n<=7)return false;
        for(U p:{2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97})
            if(n%p==0)return n==p;
        for(U b:{2,3,5,7,11}){
            U v=1,base=b;
            for(U e=n-1;e;e>>=1){
                if(e&1) v=__uint128_t(v)*base%n;
                base=__uint128_t(base)*base%n;
            }
            if(v!=1)return false;
        }
        return true;
    }
    bool viable(int x,int y) const {
        U seen[10];
        for(int i=0;i<k;i++) {
            U v=value(x,y,i);
            if(v==U(h)||find(seen,seen+i,v)!=seen+i||!maybe(v))return false;
            seen[i]=v;
        }
        return true;
    }
    void test(int x,int y,bool exceptional=false){
        int radius=max(x,abs(y));
        if(radius>best)return;
        if(exceptional)exception_tests++;
        if(viable(x,y)) {
            if(exceptional)exception_hits++;
            if(radius<best)best=radius,a=x,b=y;
        }
    }
    // Revisit any point for which a reading divisible by a filter prime might
    // equal that prime. This pass ignores every residue filter, including 7.
    void exceptions(int limit){
        for(int i=0;i<k;i++)for(I u=-12;u<=12;u++)for(I v=-7;v<=7;v++){
            if(u*u+3*v*v>151)continue;
            I x=u+3*R[i]*d, y=v-R[i]*c;
            if(x<=0||x%M[i]||y%M[i])continue;
            x/=M[i];y/=M[i];
            if(x<=limit&&abs(y)<=limit)test(x,y,true);
        }
    }
    vector<unsigned char> allowed(int p) const{
        vector<unsigned char> ok(p*p,1);
        for(int x=0;x<p;x++)for(int y=0;y<p;y++)
            for(int i=0;i<k;i++)if(value(7*x,7*y,i)%p==0){ok[p*x+y]=0;break;}
        return ok;
    }
    void six(int T){
        auto s=allowed(13),t=allowed(19),r=allowed(31),u=allowed(37),v=allowed(43);
        // No modular roots required. Enumerate all allowed lifts in both axes.
        for(int a1=1;a1<=min(T,247);a1++){
            for(int b1=-T;b1<=min(T,-T+246);b1++){
                if(!s[13*(a1%13)+mod(b1,13)]||!t[19*(a1%19)+mod(b1,19)])continue;
                for(int x=a1;x<=T;x+=247)if(x%3){
                    for(int y=b1+mod(x-b1,2)*247;y<=T;y+=494){
                        if(!r[31*(x%31)+mod(y,31)]||!u[37*(x%37)+mod(y,37)]||!v[43*(x%43)+mod(y,43)])continue;
                        test(7*x,7*y);
                    }
                }
            }
        }
    }
    void check();
};
struct Tiles {
    vector<pair<int,int>> offsets;
    array<vector<U>,countP> masks;

    explicit Tiles(const Pattern& pat) {
        auto p13=pat.allowed(13), p19=pat.allowed(19);
        // x=1..D, y=0..D-1 are periodic offsets. Parity and x % 3 != 0 follow
        // by reducing the norm modulo 2 and 3 respectively.
        for (int x=1;x<=D;x++) if (x%3)
            for (int y=x%2;y<D;y+=2)
                if (p13[13*(x%13)+y%13] && p19[19*(x%19)+y%19])
                    offsets.emplace_back(x,y);
        for (int k=0;k<countP;k++) {
            int p=primes[k];
            auto ok=pat.allowed(p);
            masks[k].resize(p*p);
            for (int i=0;i<p;i++) for (int j=0;j<p;j++) {
                U m=0;
                for (int t=0;t<64;t++) {
                    int x=(i+(t%8)*D)%p, y=(j+(t/8)*D)%p;
                    m |= U(ok[p*x+y]) << t;
                }
                masks[k][p*i+j]=m;
            }
        }
    }

    // All 64 copies of an offset inside a block, one bit per tile.
    U survivors(int x,int y) const {
        U m=~U(0);
        for (int k=0;k<countP && m;k++) {
            int p=primes[k];
            // y can be negative.
            m &= masks[k][p*(x%p) + ((y%p+p)%p)];
        }
        return m;
    }
};
void Pattern::check() {
    assert(j==10||j==16||j==22||j==28);
    assert(h>1000000&&h<=(1LL<<58)&&h%7&&h%2&&h%3&&c>0&&d>0&&c<=536870912&&d<=310000000&&c*c+3*d*d==h);
    assert(k==2||k==6||k==10);
    assert(cap>0&&cap<=(k==2?30:k==6?18000:1350000));
    assert((!x0&&!y0)||(x0>0&&x0<=cap&&abs(y0)<=cap&&viable(x0,y0)));
    // Scan through the reported boundary, or through the cap if censored.
    int limit=x0?max(x0,abs(y0)):cap;
    best=limit+1;
    if(k==2){
        for(int x=1;x<=limit;x++)for(int y=-limit;y<=limit;y++)test(x,y);
        return;
    }
    // Prove directly for this H that the six or ten tests modulo seven
    // permit only the zero pair for the unscaled start.
    for(int x=0;x<7;x++)for(int y=0;y<7;y++){
        bool passes=true;
        for(int i=0;i<k;i++)if(value(x,y,i)%7==0)passes=false;
        assert(passes==(x==0&&y==0));
    }
    int T=limit/7;
    if(k==6)six(T);
    if(k==10){
        Tiles tiles(*this);
        for(int bx=0;bx<T;bx+=group)for(int by=-((T+group-1)/group)*group;by<=T;by+=group){
            assert(bx%D==0&&by%D==0);
            for(auto [u,v]:tiles.offsets){
                int x=bx+u,y=by+v;
                if(x>T||y>T)continue;
                U mask=tiles.survivors(x,y);
                while(mask){
                    int t=__builtin_ctzll(mask); mask&=mask-1;
                    int X=x+(t%8)*D,Y=y+(t/8)*D;
                    if(X<=T&&abs(Y)<=T)test(7*X,7*Y);
                }
            }
        }
    }
    exceptions(limit);
}
int main(){
    vector<Pattern> jobs;
    Pattern x;
    while(cin>>x.j>>x.h>>x.c>>x.d>>x.k>>x.cap>>x.x0>>x.y0)jobs.push_back(x);
    assert(cin.eof()&&(jobs.size()==6048||jobs.size()==1508));
    sort(jobs.begin(),jobs.end(),[](const Pattern& a,const Pattern& b){return a.cap>b.cap;});
    #pragma omp parallel for num_threads(8) schedule(dynamic,1)
    for(int i=0;i<(int)jobs.size();i++) jobs[i].check();
    map<pair<int,int>,array<U,4>> totals;
    for(auto& p:jobs){
        int expected=p.x0?max(p.x0,abs(p.y0)):p.cap+1;
        if(expected!=p.best){
            cerr<<"Review: h="<<p.h<<" k="<<p.k<<" expected="<<expected<<" observed="<<p.best<<" witness=("<<p.a<<","<<p.b<<")\n";
            return 1;
        }
        auto& v=totals[{p.j,p.k}];
        v[0]++;v[1]+=!p.x0;v[2]+=p.exception_tests;v[3]+=p.exception_hits;
    }
    cout<<"j k checked censored small_norm_retests small_norm_hits\n";
    for(auto [key,v]:totals)cout<<key.first<<" "<<key.second<<" "<<v[0]<<" "<<v[1]<<" "<<v[2]<<" "<<v[3]<<"\n";
    cout<<"PASS. All "<<jobs.size()<<" first-hit radii or exclusion decisions agree. Exclusion check only.\n";
}
