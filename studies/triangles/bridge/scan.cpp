// Targeted positive search. Never used to infer a negative result.
// Midpoint (a,b), step (-6d,2c). Squared length ratio h=c^2+3d^2.
// g++ -O3 -march=native -std=c++17 -fopenmp scan.cpp -o scan
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
#include <omp.h>
using namespace std;
using U=uint64_t;
using I=int64_t;
constexpr int stride=494, top=109, maxP=997;
struct Form {int m,k;};
vector<Form> forms={{1,-1},{1,1}};
int rem(int x,int p){x%=p;return x<0?x+p:x;}
int inv(int x,int p){
    for(int i=1;i<=p;i++)if(rem(i*x,p)==1)return i;
    abort();
}
I sq(I x){return x*x;}
bool plausible(U n){
    if(n<2)return false;
    for(U b:{2,3,5}){
        if(n==b)return true;
        U y=1;
        for(U a=b,k=n-1;k;k>>=1){
            if(k&1)y=(__uint128_t)y*a%n;
            a=(__uint128_t)a*a%n;
        }
        if(y!=1)return false;
    }
    return true;
}
struct Filter {
    int p,r;
    vector<int> ratios;
    vector<U> mask;
    Filter(int prime,int root):p(prime),r(root){
        for(auto [m,k]:forms)ratios.push_back(rem(-m*inv(k,p),p));
        if(p>top)return;
        mask.resize(p*2*p);
        for(int z=0;z<p;z++){
            // Norm split in the two coordinates with delta = +/- root.
            // Divide each coordinate by delta. The forbidden c+/-r*d
            // are now the ratios -M/k times the normalized midpoint z.
            vector<int> ok(p,1);
            for(int f:ratios)ok[z*f%p]=0;
            for(int j=0;j<p;j++){
                U w=0;
                for(int bit=0;bit<32;bit++)if(ok[(j+stride*bit)%p])w|=U(1)<<bit;
                mask[(2*z)*p+j]=mask[(2*z+1)*p+j]=w;
            }
        }
    }
};
vector<Filter> filters;
struct Base {int p,r;const U* plus; const U* minus;};
struct Later{int p,r;bool plus[maxP],minus[maxP];};
struct List {int n=0;int items[32];};
void hunt(int a,int b,int hmax,int mode){
    Base early[32];Later later[95];
    int n=0,q=0;
    for(auto& f:filters){
        int p=f.p,r=f.r;
        int pos=rem(a*inv(r,p)+b,p),neg=rem(b-a*inv(r,p),p);
        if(p<=top){
            early[n++]={p,r,f.mask.data()+pos*2*p,f.mask.data()+neg*2*p};
        }else{
            auto& t=later[q++];t.p=p;t.r=r;
            fill_n(t.plus,p,true);fill_n(t.minus,p,true);
            for(int h:f.ratios)t.plus[h*pos%p]=t.minus[h*neg%p]=false;
        }
    }
    // The first wheel uses 13,19. A parity bit makes h odd.
    List l13[13],l19[19];
    for(auto index:{1,2}){
        auto [p,r,x,y]=early[index];
        auto ls=index==1?l13:l19;
        for(int d=0;d<p;d++)for(int c=0;c<p;c++){
            if(x[rem(c+r*d,p)]&y[rem(c-r*d,p)]&1)ls[d].items[ls[d].n++]=c;
        }
    }
    const int end=sqrt((hmax-1)/3.0);
    for(int d=1;d<=end;d++){
        const auto& u=l13[d%13];const auto& v=l19[d%19];
        if(!u.n||!v.n)continue;
        U gap=(U)hmax-3*sq(d);
        const U *plus[32],*minus[32];
        for(int j=0;j<n;j++){
            int p=early[j].p,step=d*early[j].r%p;
            plus[j]=early[j].plus+step;
            minus[j]=early[j].minus+p-step;
        }
        for(int ii=0;ii<u.n;ii++)for(int jj=0;jj<v.n;jj++){
            int s=u.items[ii]+13*rem(3*(v.items[jj]-u.items[ii]),19);
            if(!((s+d)&1))s+=247;
            U bits=plus[0][s%7]&minus[0][s%7];
            for(int j=3;j<n&&bits;j++){
                int pos=s%early[j].p;
                bits&=plus[j][pos]&minus[j][pos];
            }
            while(bits){
                int c=s+stride*__builtin_ctzll(bits);
                bits&=bits-1;
                if((U)sq(c)>gap)break;
                if(c%3==0||gcd(c,d)!=1)continue;
                int j=0;
                for(;j<q;j++){
                    auto& t=later[j];int p=t.p;
                    if(!(t.plus[(c+t.r*d)%p]&&t.minus[rem(c-t.r*d,p)]))break;
                }
                if(j<q)continue;
                I h=sq(c)+3*sq(d);
                if(mode==1&&!plausible(h))continue;
                int pass=0;
                for(auto [m,k]:forms){
                    I num=sq(m*a-3*k*d)+3*sq(m*b+k*c);
                    if(!plausible(num))break;
                    pass++;
                }
                if(pass==18){
                    #pragma omp critical
                    {printf("%lld %d %d %d %d\n",(long long)h,a,b,c,d);fflush(stdout);}
                }
            }
        }
    }
}
int main(int argc,char**argv){
    if(argc!=5){fprintf(stderr,"scan min max max_h mode (0: 7|Z, 1: also prime h, 2: exactly one component zero at 7)\n");return 1;}
    int lo=atoi(argv[1]),hi=atoi(argv[2]),cap=atoi(argv[3]),mode=atoi(argv[4]);
    if(lo<1||lo>hi||hi>50000||cap<3||cap>=sq(stride*32)||mode<0||mode>2)return 1;
    for(int m=5;m<=625;m*=5)for(int k:{-3,-1,1,3})forms.push_back({m,k});
    for(int p=7;p<=maxP;p+=6){
        int f=2;
        for(;f*f<=p&&p%f;f++);
        if(f*f<=p)continue;
        for(int r=1;r<p;r++)if((r*r+3)%p==0){filters.emplace_back(p,r);break;}
    }
    assert(filters[0].p==7&&filters[1].p==13&&filters[2].p==19&&filters.size()<95);
    double start=omp_get_wtime();
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=lo;i<=hi;i++){
        for(int j=i%2;j<=i;j+=2) for(int reverse=0;reverse<=(i!=j);reverse++){
            int x=reverse?j:i,y=reverse?i:j;
            if(x%3==0)continue;
            for(int sign=1;sign>=(y?-1:1);sign-=2){
                int a=7*x,b=sign*7*y;
                if(mode==2){
                    a=2*x-3*sign*y;b=x+2*sign*y;
                    if(!(a%7)&&!(b%7))continue;
                }
                hunt(a,b,cap,mode);
            }
        }
        if(!(i%20))fprintf(stderr,"%d %.3f\n",i,omp_get_wtime()-start);
    }
}
