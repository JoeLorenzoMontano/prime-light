// Search only for an existence example, with d>100 and odd.
// Build g++ -O3 -march=native -std=c++17 -fopenmp centralwheel.cpp -o centralwheel
// Run OMP_NUM_THREADS=5 ./centralwheel 4 to search the witness class.
// For m=49 indices 22..27 are the interiors from re-expanding
// the central edge between positions 3 and 4 of the first expansion.
// Initial primality screen only. Verify separately with verify_central.py.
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
constexpr Form params[]={{1,0},{1,1},{49,22},{49,23},{49,24},{49,25},{49,26},{49,27},{7,1},{7,2},{7,3},{7,4},{7,5},{7,6}};
bool check(U d, U t) {
    for(auto [m,i]:params){
       U x=m*t,y=m*(d-2)+4*i;
       U q=(x*x+3*y*y)/4;
       if(!prime(q)) return false;
    }
    return true;
}

// Search t using a CRT wheel on 2,3,5,7,13,19. For each residue class
// of selected odd d (0 or ±5 modulo 13), cache per-prime bitmasks.
// An existence search: stop at the first independently verifiable hit.
#include <cmath>
constexpr int wheel=2*3*5*7*13*19;
constexpr int words=13;
constexpr int tmax=42000000, dmax=42000000;
static_assert(wheel*64*words>tmax);
// Ensure all fourfold norms fit in uint64_t before the exact division.
static_assert(4*(__uint128_t)49*49*(dmax+2)*(dmax+2) <= UINT64_MAX);
struct Mask{
   int p;
   vector<U> data;
   vector<unsigned short> shifts;
   vector<unsigned char> permit;
   vector<double> weights;
};
vector<Mask> filters;
array<vector<int>,7*13*19> wheels;
void init(){
    for(int p=3;p<=1200;p+=2){
        bool ok=true;for(int i=3;i*i<=p;i+=2)if(p%i==0)ok=false;
        if(!ok)continue;
        int r=0;while(r<p && (r*r+3)%p)++r;
        if(r==p && p>5)continue;
        if(r==p)r=0;
        Mask f;
        f.p=p;
        f.weights.resize(p);
        f.permit.assign(p*p,1);
        for(int a=0;a<p;a++){
           auto permit=f.permit.data()+a*p;
           for(auto [m,i]:params){
              if(m%p==0)continue;
              int off=(p+a-2+4*i*int(powmod(m,p-2,p)))%p;
              int val=r*off%p;
              permit[val]=permit[(p-val)%p]=false;
           }
           int count=0;
           for(int i=0;i<p;i++)count+=permit[i];
           f.weights[a]=log(double(count)/p);
        }
        if(p<=19){
           for(int d=0;d<7*13*19;d++) if(d%13==0||d%13==5||d%13==8){
               auto& v=wheels[d];
               if(p==3) for(int i=1;i<wheel;i+=2)v.push_back(i);
               v.erase(remove_if(v.begin(),v.end(),[&](int t){return !f.permit[(d%p)*p+t%p];}),v.end());
           }
           continue;
        }
        if(p<=199){
           f.data.resize(p*(p+words));
           int invstep=powmod(wheel*64,p-2,p);
           int inv64=powmod(64,p-2,p);
           f.shifts.resize(wheel);
           for(int t=0;t<wheel;t++)f.shifts[t]=t*invstep%p;
           for(int a=0;a<p;a++){
              U *mask=f.data.data()+a*(p+words);
              auto permit=f.permit.data()+a*p;
              U v=0;
              for(int i=0;i<64;i++)v|=U(permit[(i*wheel)%p])<<i;
              int z=0;
              for(int j=0;j<p;j++){
                 mask[z]=v;
                 z+=inv64;if(z>=p)z-=p;
                 v=(v>>1)|(U(permit[((j+64)*wheel)%p])<<63);
              }
              copy_n(mask,words,mask+p);
           }
        }
        filters.push_back(move(f));
    }
}
bool search(int d,U& found){
    auto& residues=wheels[d%(7*13*19)];
    alignas(64) U work[840][words];
    int n=residues.size();
    assert(n<=840);
    for(int i=0;i<n;i++)fill_n(work[i],words,~U(0));
    int rem[256];int count=0;
    for(auto& f:filters){
       int p=f.p, base=(d%p);
       rem[count++]=base*p;
       if(p>199)continue;
       const U *mask=f.data.data()+base*(p+words);
       for(int i=0;i<n;i++){
           const U *v=mask+f.shifts[residues[i]];
           for(int j=0;j<words;j++)work[i][j]&=v[j];
       }
    }
    for(int i=0;i<n;i++)for(int j=0;j<words;j++){
        U bits=work[i][j];
        while(bits){
            int k=j*64+__builtin_ctzll(bits);
            bits&=bits-1;
            int t=wheel*k+residues[i];
            if(t>tmax)continue;
            bool ok=true;
            for(int a=0;a<count;a++){
                auto& f=filters[a];if(f.p<=199)continue;
                if(!f.permit[rem[a]+t%f.p]){ok=false;break;}
            }
            if(ok && check(d,t)){found=t;return true;}
        }
    }
    return false;
}
int main(int argc,char**argv){
    double begin=omp_get_wtime();init();
    int mode=argc>1?atoi(argv[1]):4;
    vector<pair<double,int>> ds;
    for(int d=101;d<=dmax;d+=2){
       int r=min(d%19,19-d%19), s=min(d%13,13-d%13);
       if(s!=0&&s!=5)continue;
       if(mode==1 && (s||r||d%7==0))continue;
       if(mode==2 && (s||!(r==4||r==6||r==9)))continue;
       if(mode==3 && (s!=5 || r))continue;
       if(mode==4 && (s!=5 || !(r==4||r==6||r==9)))continue;
       if(mode<1||mode>4)return 2;
       double merit=0;
       for(auto& f:filters) if(f.p<=157)merit+=f.weights[d%f.p];
       merit-=1.3*log(double(d+8000000));
       ds.emplace_back(-merit,d);
    }
    sort(ds.begin(),ds.end());
    atomic<int> result{0},done{0};
    fprintf(stderr,"Trying %zu gap parameters\n",ds.size());
    #pragma omp parallel for schedule(dynamic,8)
    for(unsigned i=0;i<ds.size();i++) {
          if(result.load())continue;
          int d=ds[i].second;U t;
          if(search(d,t)){
             printf("d=%d t=%llu\n",d,(unsigned long long)t);
             fflush(stdout);
             result=d;
          }
          int count=++done;
          if(count%25000==0)fprintf(stderr,"%d rows, %.2f s\n",count,omp_get_wtime()-begin);
    }
    fprintf(stderr,"%d completed in %.3f s\n",done.load(),omp_get_wtime()-begin);
    return result.load()?0:1;
}
