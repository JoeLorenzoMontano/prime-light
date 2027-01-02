// A bounded first-hit search, with the exceptional small norms checked separately.
// Input columns j,h,c,d,bound2,bound6,bound10. No prior hits used.
#include <algorithm>
#include <array>
#include <vector>
#include <cstdlib>
#include <cstdint>
#include <cstdio>
#include <omp.h>
using namespace std;
using I=int64_t;
using U=uint64_t;
struct Form{int m,k;};
constexpr Form forms[]={{1,-1},{1,1},{5,-3},{5,-1},{5,1},{5,3},{25,-3},{25,-1},{25,1},{25,3}};
constexpr int W=2*3*13*19, top=151;
constexpr int block=W*64;
int mod(I x,int p){int y=x%p;return y<0?y+p:y;}
int inv(int x,int p){for(int a=1;a<p;a++)if(x*a%p==1)return a;abort();}
struct F{int p,r;};
vector<F> primes;
I sq(I x){return x*x;}
// Rejection by a strong probable-prime test is conclusive. The
// surviving witnesses are verified separately in analyze.py.
bool probable(U x){
    if(x<=7||!(x&1))return false;
    U k=x-1;int s=__builtin_ctzll(k);k>>=s;
    for(U b:{2,3,5}){
        U y=1,a=b;
        for(U z=k;z;z>>=1){
            if(z&1)y=__uint128_t(y)*a%x;
            a=__uint128_t(a)*a%x;
        }
        if(y==1||y==x-1)continue;
        int i=1;
        for(;i<s&&y!=x-1;i++)y=__uint128_t(y)*y%x;
        if(y!=x-1)return false; // The last allowed square may reach -1.
    }
    return true;
}
// Inline remainders at small fixed primes. Each mask bit represents
// x=a+W*k for a fixed b, i.e. actual midpoint (7x,7b).
template<int P, class Table>
inline U applyMask(const Table& f,int a,int b){
    const int q=(f.r*b+P*210000)%P;
    return f.bits[0][(a+q)%P]&f.bits[1][(a+P-q)%P];
}
struct Job{
    long long h,c,d;
    int j0,R2,R6,R10,winA=0,winB=0,cap,k0;
    void record(){
        #pragma omp critical
        {printf("%d %lld %d %d %d %d\n",j0,h,k0,cap,winA,winB);}
    }
    bool hit(int a,int b){
        I nums[10];int n=0;
        for(int l=0;l<k0;l++){ auto [m,k]=forms[l];
            I x=sq(m*a-3*k*d)+3*sq(m*b+k*c);
            if(x==h||find(nums,nums+n,x)!=nums+n||!probable(x))return false;
            nums[n++]=x;
        }
        winA=a;winB=b;
        return true;
    }
    void run(){
        for(int k:{2,6,10}){
            winA=winB=0;k0=k;
            cap=k==2?R2:(k==6?R6:R10);
            int best=cap;
            if(k==2){
                for(int a=1;a<=best;a++)for(int b=-best;b<=best&&a<=best;b++)
                    if(hit(a,b))best=max(a,abs(b))-1;
            }else{
                // Any excluded prime >7 below 1000 must have a representation
                // x^2 + 3y^2 with |x|<=31, |y|<=18. Recover possible starts.
                for(int l=0;l<k;l++){
                    auto [m,r]=forms[l];
                    if(3*abs(r)*d>m*cap+31||abs(r)*c>m*cap+18)continue;
                    for(int x=-31;x<=31;x++)for(int y=-18;y<=18;y++){
                        I A=x+3*r*d,B=y-r*c;
                        if(A<=0||A%m||B%m||A>m*best||abs(B)>m*best)continue;
                        int a=A/m,b=B/m;
                        if(a%7||b%7||!hit(a,b))continue;
                        best=max(a,abs(b))-1;
                    }
                }
                if(best>=7)scan(best/7);
            }
            record();
        }
    }
    void scan(int limit){
        struct Table{int p,r;U bits[2][top];};
        struct Tail{int p,r;bool ok[2][1000];};
        Table tab[32]; Tail rest[100];int nt=0,nr=0;
        // With actual midpoint (7x,7y), split a norm modulo p using
        // roots t = +/-r of -3. A linear factor vanishes precisely at
        // x + t y = k(3d - tc)/(7m). Store allowed residues.
        for(auto [p,r]:primes){
            bool ok[2][1000];
            for(int sign=0;sign<2;sign++){
                fill_n(ok[sign],p,true);
                int t=sign?-r:r;
                for(int l=0;l<k0;l++){ auto [m,k]=forms[l];
                    int off=mod(k*(3*d-t*c),p)*inv(7*m,p)%p;
                    ok[sign][off]=false;
                }
            }
            if(p>top){
                auto& f=rest[nr++];f.p=p;f.r=r;
                for(int i=0;i<2;i++)copy_n(ok[i],p,f.ok[i]);
            }else{
                auto& f=tab[nt++];f.p=p;f.r=r;
                for(int i=0;i<2;i++)for(int j=0;j<p;j++){
                    U val=0;
                    for(int k=0;k<64;k++)if(ok[i][(j+W*k)%p])val|=U(1)<<k;
                    f.bits[i][j]=val;
                }
            }
        }
        // The wheel holds x modulo W for each y modulo W.
        // Tables 0 and 1 correspond to p = 13 and 19.
        vector<int> pool[W];
        for(int b=0;b<W;b++)for(int a=b%2;a<W;a+=2){
            if(a%3==0)continue;
            int j=0;
            for(;j<2;j++){
                auto& f=tab[j];int p=f.p;
                if(!(f.bits[0][mod(a+f.r*b,p)]&f.bits[1][mod(a-f.r*b,p)]&1))break;
            }
            if(j==2)pool[b].push_back(a);
        }
        // Exhaust the box while shrinking the maximum following a hit.

        {
            for(int start=0;start<=limit;start+=block)for(int ib=0;ib<=2*limit;ib++){
                int b=(ib%2?-1:1)*((ib+1)/2);
                auto& v=pool[mod(b,W)];
                if(v.empty())continue;
                for(int off:v){
                    if(abs(b)>limit)break;
                    int a=start+off;if(a>limit)continue;

                    if(a>limit || a>=start+block)continue;
                    // Mask ends at the current block or the best radius.

                    int length=(min(limit,start+block-1)-a)/W+1;
                    U bits=length>=64?~U(0):(U(1)<<length)-1;
                bits &= applyMask<31>(tab[2],a,b);
                bits &= applyMask<37>(tab[3],a,b);
                bits &= applyMask<43>(tab[4],a,b);
                if(!bits)continue;
                bits &= applyMask<61>(tab[5],a,b);
                bits &= applyMask<67>(tab[6],a,b);
                if(!bits)continue;
                bits &= applyMask<73>(tab[7],a,b);
                bits &= applyMask<79>(tab[8],a,b);
                bits &= applyMask<97>(tab[9],a,b);
                if(!bits)continue;
                bits &= applyMask<103>(tab[10],a,b);
                bits &= applyMask<109>(tab[11],a,b);
                bits &= applyMask<127>(tab[12],a,b);
                bits &= applyMask<139>(tab[13],a,b);
                bits &= applyMask<151>(tab[14],a,b);
                    while(bits){
                        int x=a+W*__builtin_ctzll(bits);bits&=bits-1;
                        if(x>limit)break;
                        int j=0;
                        for(;j<nr;j++){
                            auto& f=rest[j];int p=f.p;
                            int u=mod(f.r*b,p);
                            if(!(f.ok[0][(x+u)%p]&&f.ok[1][(x+p-u)%p]))break;
                        }
                        if(j==nr&&hit(7*x,7*b)){
                            limit=max(x,abs(b))-1;
                            if(abs(b)>limit)break;
                        }
                    }
                }
            }
        }
    }
};
int main(){
    for(int p=13;p<1000;p+=6){
        int q=2;for(;q*q<=p;q++)if(!(p%q))break;
        if(q*q<=p)continue;
        int r=1;while((r*r+3)%p)r++;
        primes.push_back({p,r});
    }
    const int small[]={13,19,31,37,43,61,67,73,79,97,103,109,127,139,151};
    if(primes.size()<15||primes.size()>115)abort();
    for(int i=0;i<15;i++)if(primes[i].p!=small[i])abort();
    vector<Job> jobs;
    Job t;
    int n;
    while((n=scanf("%d%lld%lld%lld%d%d%d",&t.j0,&t.h,&t.c,&t.d,&t.R2,&t.R6,&t.R10))==7){
        if(t.h<=1000000||t.h>1LL<<58||t.c<=0||t.d<=0||t.R2>30||t.R6>18000||t.R10>1350000||
           t.c>536870912||t.d>310000000||sq(t.c)+3*sq(t.d)!=t.h)abort();
        jobs.push_back(t);
    }
    if(n!=EOF||jobs.empty())abort();
    int done=0;
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=0;i<(int)jobs.size();i++){
        jobs[i].run();
        #pragma omp critical
        {if(++done%128==0||done==(int)jobs.size()){fprintf(stderr,"Finished %d scales\n",done);fflush(stdout);}}
    }
}
