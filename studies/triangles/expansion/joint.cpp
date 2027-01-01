// Search only for an existence example, with d>100 and odd.
// Build g++ -O3 -march=native -std=c++17 -fopenmp joint.cpp -o joint
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <vector>
#include <cstdio>
#include <atomic>
#include <cstdlib>
#include <omp.h>
using namespace std;
using U=uint64_t;
U powmod(U b,U e,U n){
    U z=1;
    while(e){
        if(e&1) z=(__uint128_t)z*b%n;
        b=(__uint128_t)b*b%n;
        e>>=1;
    }
    return z;
}
bool prime(U n){
    for (int p:{2,3,5,7,11,13,17,19,23,29,31,37})if(n%p==0)return n==U(p);
    U d=n-1; int s=__builtin_ctzll(d); d>>=s;
    for(int p:{2,3,5,7,11,13,17,19,23,29,31,37}){
        U a=powmod(p,d,n);
        if(a==1 || a==n-1)continue;
        bool pass=false;
        for(int j=1;j<s;j++) {
           a=(__uint128_t)a*a%n;
           if(a==n-1){pass=true;break;}
        }
        if(!pass)return false;
    }
    return true;
}
using Form=pair<int,int>;
constexpr Form params[]={{1,0},{1,1},{5,1},{5,2},{5,3},{5,4},{7,1},{7,2},{7,3},{7,4},{7,5},{7,6}};
bool check(U d, U t) {
    for(auto [m,i]:params){
       U x=m*t,y=m*(d-2)+4*i;
       U q=(x*x+3*y*y)/4;
       if(!prime(q)) return false;
    }
    return true;
}
// t=14*k+7. For every small split prime p, sieve the
// simultaneous roots, and also remove t divisible by 3 or 5.
constexpr int limit=313;
struct Rule{int p,r,inv64;};
vector<Rule> rules;
void init(){
    for(int p=3;p<=limit;p+=2){
        if(p==7) continue;
        bool ok=true;for(int i=3;i*i<=p;i+=2)if(p%i==0)ok=false;
        if(!ok)continue;
        int r=0;while(r<p && (r*r+3)%p)++r;
        if(r==p && p>5)continue;
        rules.push_back({p,r==p?0:r,int(powmod(64,p-2,p))});
    }
}
bool search(int d,int tmax,vector<U>& work, U& found){
    const int n=tmax/(14*64)+1;
    fill_n(work.begin(),n,~U(0));
    for(auto [p,r,inv64]:rules){
        bool permit[limit+1];
        fill_n(permit,p,true);
        for(auto [m,i]:params){
            if(m%p==0)continue;
            // t == ± sqrt(-3) (d-2+4i/m).
            int off=(d-2+4*i*int(powmod(m,p-2,p)))%p;
            int val=r*off%p;
            int inv=powmod(14,p-2,p);
            permit[(val+3*p-7)*inv%p]=false;
            permit[(3*p-7-val)*inv%p]=false;
        }
        U mask[limit+1],v=0;
        for(int i=0;i<64;i++)v|=U(permit[i%p])<<i;
        int z=0;
        for(int j=0;j<p;j++){
           mask[z]=v;
           z+=inv64;if(z>=p)z-=p;
           v=(v>>1)|(U(permit[(j+64)%p])<<63);
        }
        for(int a=0;a<n;a+=p){
            U *ptr=work.data()+a;
            for(int k=0;k<p;k++)ptr[k]&=mask[k];
        }
    }
    for(int j=0;j<n;j++){
        U bits=work[j];
        while(bits){
            int k=j*64+__builtin_ctzll(bits);
            bits&=bits-1;
            int t=14*k+7;
            if(t<=tmax && check(d,t)){found=t;return true;}
        }
    }
    return false;
}
int main(int argc,char**argv){
    int tmax=argc>1?atoi(argv[1]):30000000;
    int dmax=argc>2?atoi(argv[2]):30000000;
    int dmin=argc>3?atoi(argv[3]):101;
    assert(100<dmin&&dmin<=dmax&&dmax<=200000000&&tmax<=200000000&&tmax>0);
    init();
    vector<int> ds;
    for(int d=273;d<=dmax;d+=182){
       int r=min(d%19,19-d%19);
       if(d>=dmin && r%3==0)ds.push_back(d);
    }
    atomic<int> result{0},done{0};
    double begin=omp_get_wtime();
    fprintf(stderr,"Trying %zu gap parameters\n",ds.size());
    #pragma omp parallel
    {
       vector<U> work(tmax/(14*64)+limit+8);
       #pragma omp for schedule(dynamic,8)
       for(unsigned i=0;i<ds.size();i++) {
          if(result.load())continue;
          int d=ds[i];U t;
          if(search(d,tmax,work,t)){
             printf("d=%d t=%llu\n",d,(unsigned long long)t);
             fflush(stdout);
             result=d;
          }
          int count=++done;
          if(count%2500==0)fprintf(stderr,"%d rows, %.2f s\n",count,omp_get_wtime()-begin);
       }
    }
    fprintf(stderr,"%d completed in %.3f s\n",done.load(),omp_get_wtime()-begin);
    return result.load()?0:1;
}
