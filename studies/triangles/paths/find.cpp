// Exploratory, positive hits only. Check any candidates separately by trial division.
#include <cstdio>
#include <algorithm>
#include <cstdint>
#include <cmath>
#include <vector>
#include <string>
#include <array>
#include <numeric>
#include <omp.h>
using namespace std;
using U=uint64_t;
using I=int64_t;
struct F {int p,r;};
struct Dot{int m,k;};
vector<Dot> forms;
vector<F> filters;
bool requireScale;
constexpr int wheel=2*13*19, W=2, N=wheel*W*64, TOP=151;
int mod(int x,int p){x%=p;return x<0?x+p:x;}
int inv(int x,int p){for(int i=1;i<p;i++)if(mod(x*i,p)==1)return i;abort();}
I sq(I x){return x*x;}
bool test(U x){
    if(x<2)return false;
    if(x%2==0)return x==2;
    U k=x-1;int s=__builtin_ctzll(k);k>>=s;
    for(U b:{2,3,5}){
        if(x==b)return true;
        U y=1,a=b;
        for(U z=k;z;z>>=1){
            if(z&1)y=__uint128_t(y)*a%x;
            a=__uint128_t(a)*a%x;
        }
        if(y==1||y==x-1)continue;
        int i=1;
        for(;i<s&&y!=x-1;i++)y=__uint128_t(y)*y%x;
        if(y!=x-1)return false;
    }
    return true;
}
struct Table {
    int p,r;U m[2][TOP][W];
    void build(int a,int b,F f){
        p=f.p;r=f.r;
        for(int i=0;i<2;i++){
            int t=i?-r:r;
            bool ok[TOP];fill_n(ok,p,true);
            if(requireScale)ok[0]=false;
            for(auto [M,k]:forms)ok[mod(-M*mod(a+t*b,p)*inv(k*t,p),p)]=false;
            for(int j=0;j<p;j++){
                U *v=m[i][j];fill_n(v,W,0ULL);
                for(int l=0,u=j;l<W*64;l++,u=(u+wheel)%p)
                    if(ok[u])v[l/64]|=U(1)<<(l%64);
            }
        }
    }
};
struct Tail{int p,r;bool ok[2][1000];};
struct Options{
    int n=0;int c[wheel];
};
void hunt(int a,int b,int wanted){
    Table tab[32];int l=0;
    Tail rest[95];int q=0;
    for(auto f:filters){
        if(f.p<=TOP){tab[l++].build(a,b,f);continue;}
        Tail& row=rest[q++];row.p=f.p;row.r=f.r;
        int p=f.p;
        for(int i=0;i<2;i++){
            int r=i?-f.r:f.r;
            fill_n(row.ok[i],p,true);
            if(requireScale)row.ok[i][0]=false;
            for(auto [M,k]:forms)row.ok[i][mod(-M*mod(a+r*b,p)*inv(k*r,p),p)]=false;
        }
    }
    // Pre-sieve the 494-square jointly by 2,13,19.
    Options pool[wheel];
    for(int d=0;d<wheel;d++){
        for(int c=1-((a+b+d)&1);c<wheel;c+=2){
            int j=0;
            for(;j<2;j++){
                const auto& u=tab[j];
                if(!(u.m[0][mod(c+u.r*d,u.p)][0]&u.m[1][mod(c-u.r*d,u.p)][0]&1))break;
            }
            if(j==2)pool[d].c[pool[d].n++]=c;
        }
    }
    for(int d=0;d<N;d++){
        auto& opt=pool[d%wheel];if(!opt.n)continue;
        int shift[32];
        for(int j=2;j<l;j++)shift[j]=(tab[j].r*d)%tab[j].p;
        for(int i=0;i<opt.n;i++){
            int s=opt.c[i];U mask[W];fill_n(mask,W,~U(0));
            for(int j=2;j<l;j++){
                auto& t=tab[j];
                auto left=t.m[0][(s+shift[j])%t.p],right=t.m[1][(s+t.p-shift[j])%t.p];
                for(int j2=0;j2<W;j2++)mask[j2]&=left[j2]&right[j2];
                if(!(mask[0]|mask[1]))break;
            }
            for(int j=0;j<W;j++)while(mask[j]){
                int c=s+wheel*(j*64+__builtin_ctzll(mask[j]));
                mask[j]&=mask[j]-1;
                if((requireScale && c%3==0)||(sq(c)+3*sq(d))%7==0)continue;
                int h=0;
                for(;h<q;h++){
                    auto& t=rest[h];int v=(d*t.r)%t.p;
                    if(!(t.ok[0][(c+v)%t.p]&&t.ok[1][(c+t.p-v)%t.p]))break;
                }
                if(h<q)continue;
                U norm[18];int got=0;
                for(auto [M,k]:forms){
                    U x=sq(M*a-3*k*d)+3*sq(M*b+k*c);
                    if(!test(x))break;
                    norm[got++]=x;
                }
                if(got<wanted||(requireScale&&!test(sq(c)+3*sq(d))))continue;
                sort(norm,norm+got);
                if(adjacent_find(norm,norm+got)!=norm+got)continue;
                #pragma omp critical
                {printf("%d %d %d %d %d\n",a,b,c,d,got);fflush(stdout);}
            }
        }
    }
}
int main(int argc,char**argv){
    // The two windows are exploratory. We use no negative inference from this scan.
    requireScale=argc>1&&string(argv[1])=="prime";
    int start=requireScale?65:1,stop=requireScale?189:64;
    int need=18;
    if(argc==3){
        start=stop=atoi(argv[2]);
        if(start<1||stop>189)return 1;
    }
    forms={{1,-1},{1,1}};
    for(int M=5;M<=625;M*=5)for(int k:{-3,-1,1,3})forms.push_back({M,k});
    for(int p=13;p<1000;p+=6){
        int h=2;while(h*h<=p&&p%h)h++;if(h*h<=p)continue;
        for(int r=1;r<p;r++)if((r*r+3)%p==0){filters.push_back({p,r});break;}
    }
    if(filters.size()>95||filters[0].p!=13||filters[1].p!=19||count_if(filters.begin(),filters.end(),[](F f){return f.p<=TOP;})>32)return 2;
    double t=omp_get_wtime();
    #pragma omp parallel for schedule(dynamic,1)
    for(int n=start;n<=stop;n++){
        for(int m=0;m<=n;m++){
            for(int z=0;z<(m==n?1:2);z++){
                int x=z?m:n,y=z?n:m;
                if((requireScale&&(!(x&1)||!(y&1)))||x%3==0||gcd(x,y)>1)continue;
                hunt(7*x,7*y,need);
                if(y)hunt(7*x,-7*y,need);
            }
        }
        fprintf(stderr,"%d %.2f\n",n,omp_get_wtime()-t);
    }
}
