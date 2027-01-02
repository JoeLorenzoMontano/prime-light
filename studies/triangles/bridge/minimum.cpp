// Search for ten distinct prime norms for each fixed h=c^2+3d^2.
// Build g++ -O3 -march=native -fopenmp -std=c++17 minimum.cpp -o minscan
// Run OMP_NUM_THREADS=5 ./minscan < seeds | sort -n > minima
// Seeds are exact minima <=3360 from scales.js and zero otherwise.
// Verify all hits separately.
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
int mod(int x,int p){int y=x%p;return y<0?y+p:y;}
int inv(int x,int p){for(int a=1;a<p;a++)if(x*a%p==1)return a;abort();}
struct F{int p,r;};
vector<F> primes;
I sq(I x){return x*x;}
// Rejection by a strong probable-prime test is conclusive. The
// surviving witnesses still require exact verification (verify.cpp).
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
struct Job{
    int h,c,d,winA,winB;
    bool hit(int a,int b){
        I nums[10];int n=0;
        for(auto [m,k]:forms){
            I x=sq(m*a-3*k*d)+3*sq(m*b+k*c);
            if(x==h||find(nums,nums+n,x)!=nums+n||!probable(x))return false;
            nums[n++]=x;
        }
        winA=a;winB=b;
        return true;
    }
    bool scan(){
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
                for(auto [m,k]:forms){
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
        // Grow square annuli, removing all points at radii already tested.
        // After finding a hit, continue with every strictly smaller radius.
        int old=3360/7;
        for(int radius=6720; ;radius=min(1000000,radius*2)){
            int limit=radius/7;
            for(int start=0;start<=limit;start+=block)for(int ib=0;ib<=2*limit;ib++){
                int b=(ib%2?-1:1)*((ib+1)/2);
                auto& v=pool[mod(b,W)];
                if(v.empty())continue;
                int shift[32];
                for(int j=2;j<nt;j++)shift[j]=mod(tab[j].r*b,tab[j].p);
                for(int off:v){
                    if(abs(b)>limit)break;
                    int a=start+off;if(a>limit)continue;
                    if(abs(b)<=old && a<=old)a+=((old-a)/W+1)*W;
                    if(a>limit || a>=start+block)continue;
                    // The bit mask starts at the first candidate outside
                    // the previous box, and ends at this block's edge.
                    int length=(min(limit,start+block-1)-a)/W+1;
                    U bits=length>=64?~U(0):(U(1)<<length)-1;
                    for(int j=2;j<nt&&bits;j++){
                        auto& f=tab[j];int p=f.p;
                        bits&=f.bits[0][(a+shift[j])%p]&f.bits[1][(a+p-shift[j])%p];
                    }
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
            if(winA)return true;
            old=limit;
            if(radius==1000000)break;
        }
        return false;
    }
};
int main(){
    for(int p=13;p<1000;p+=6){
        int q=2;for(;q*q<=p;q++)if(!(p%q))break;
        if(q*q<=p)continue;
        int r=1;while((r*r+3)%p)r++;
        primes.push_back({p,r});
    }
    if(primes.size()<2 || primes[0].p!=13 || primes[1].p!=19)abort();
    auto front=count_if(primes.begin(),primes.end(),[](F f){return f.p<=top;});
    if(front>32 || primes.size()-front>100)abort();
    vector<Job> jobs;
    Job t;
    while(scanf("%d%d%d%d%d",&t.h,&t.c,&t.d,&t.winA,&t.winB)==5)jobs.push_back(t);
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=0;i<(int)jobs.size();i++){
        auto& u=jobs[i];
        if(!u.winA&&!u.scan())fprintf(stderr,"missing %d\n",u.h);
        #pragma omp critical
        {printf("%d %d %d %d %d\n",u.h,u.winA,u.winB,u.c,u.d);fflush(stdout);}
    }
}
