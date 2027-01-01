// g++ -O3 -std=c++17 -fopenmp scan.cpp -o scan
// Output H d m t for each full success and S d m summary records.
// The summary columns are described in report.py.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>
using I=int64_t;
#include "../occupancy/roots.hpp"

// First twelve prime bases, all tested values below 1.23e17.
// Sorenson & Webster, Strong pseudoprimes to twelve prime bases.
bool prime(I n){
    for (int b:{5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97})
        if (n%b==0) return false;
    int k=__builtin_ctzll(n-1);
    I d=(n-1)>>k;
    for(int b:{2,3,5,7,11,13,17,19,23,29,31,37}){
        I a=power(b,d,n);
        if (a==1 || a==n-1) continue;
        bool ok=false;
        for (int j=1;j<k;j++){
            a=(__int128)a*a%n;
            if(a==n-1){ok=true;break;}
        }
        if(!ok) return false;
    }
    return true;
}
using V=std::vector<uint8_t>;
// Store the number of successive screens passed beyond 3. For parents
// a sixth level indicates both survived a sieve to sqrt(max q).
void sieve(V& a,int d,int m,int lo,int step){
    const int n=int(a.size());
    for (auto [l,x]:primes){
        if (m>1 && l>9973) break;
        if (m==l) continue;
        if (x<0 && l>m*98+4*m) continue;
        int tag=(l>13)+(l>31)+(l>97)+(l>997)+(l>9973);
        I inv=(l+1)/2;
        if(step==4) inv=inv*inv%l;
        I ir=x<0?0:(m==1?x:x*power(m,l-2,l)%l);
        I shift=(lo*inv)%l;
        for(int i=m==1?0:1;i<=(m==1?1:m-1);i++){
            int c=m*(d-2)+4*i;
            if (x<0 && c%l) continue;
            I r=(c*ir%l)*inv%l;
            for(int sign:{1,-1}){
                if(sign==-1 && !r) continue;
                int start=(2LL*l+sign*r-shift)%l;
                for(int j=start;j<n;j+=l)
                    if (a[j]>tag) a[j]=tag;
            }
        }
    }
}
struct Stats {
    I pairs[7]={},prime_screen[6]={},control_screen[6]={},control_hits[6]={};
    std::vector<int> hits;
};
void run(int d,int hi,Stats& st5,Stats& st7){
    int step=(d%2)?2:4;
    int lo=20000001;
    while((lo-d)%step) lo++;
    int n=(hi-lo)/step+1;
    V parents(n,6),inside(n);
    sieve(parents,d,1,lo,step);
    for (int m:{7,5}){
        Stats& z=m==7?st7:st5;
        std::fill(inside.begin(),inside.end(),5);
        sieve(inside,d,m,lo,step);
        for(int j=0;j<n;j++){
            I t=lo+step*j;
            if(t%3==0) continue;
            bool pair=parents[j]==6;
            int level=std::min(parents[j],inside[j]);
            auto& a=pair?z.prime_screen:z.control_screen;
            a[level]++;
            if(!pair && inside[j]<5) continue;
            I p=(t*t+3*(d-2)*(d-2))/4;
            int k=0;
            while(k<m-1){
                I i=k+1;
                if(!prime(m*m*p+6*m*i*(d-2)+12*i*i)) break;
                k++;
            }
            if(pair){
                z.pairs[k]++;
                if(k==m-1){assert(level==5);z.hits.push_back(t);}
            }else if(k==m-1) z.control_hits[level]++;
        }
        for (int i=4;i>=0;i--){
            z.prime_screen[i]+=z.prime_screen[i+1];
            z.control_screen[i]+=z.control_screen[i+1];
            z.control_hits[i]+=z.control_hits[i+1];
        }
        for(int i=m-2;i>=0;i--) z.pairs[i]+=z.pairs[i+1];
        assert(z.pairs[0]==z.prime_screen[0]);
    }
}

int main(int argc,char**argv){
    if(argc>2 || (argc==2 && std::string(argv[1])!="--quick"))return 2;
    bool quick=argc==2;
    int hi=quick?20002000:100000000;
    // The parent sieve is complete even for q at d=100 and t=hi.
    make_roots(hi/2+1);
    Stats st[101][2];
    #pragma omp parallel for schedule(dynamic)
    for(int d=3;d<=100;d++){
        run(d,hi,st[d][0],st[d][1]);
        std::fprintf(stderr,"completed d=%d\n",d);
    }
    for(int d=3;d<=100;d++) for(int m:{5,7}){
        auto& z=st[d][m==7];
        for(int t:z.hits) std::printf("H %d %d %d\n",d,m,t);
        std::printf("S %d %d",d,m);
        for(I a:z.pairs)std::printf(" %lld",(long long)a);
        for(auto a:{z.prime_screen,z.control_screen,z.control_hits})
            for(int i=0;i<6;i++)std::printf(" %lld",(long long)a[i]);
        std::puts("");
    }
}
