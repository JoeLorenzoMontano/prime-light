// Enumerate a fixed set of small triangular-grid prime families.
// g++ -O3 -std=c++17 -fopenmp enumerate.cpp -o enumerate
// The optional --quick covers the earlier run through 1.2 billion.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>
using I = int64_t;
constexpr I lower=240000000, full=100000000000000LL;
constexpr int max_g=100, max_c=max_g+18;
#include "roots.hpp"
struct Pair {int s, length, consecutive;};

// Only used to look for intervening primes. All inputs are 1 mod 6,
// between 240 million and 100,000,000,004,000. The first seven prime
// bases are deterministic throughout this range (Jaeschke).
bool prime_between(I n) {
    assert(n>lower && n<=full+4000 && n%6==1);
    for(auto l:primes) {
        if(l.prime>251) break;
        if(n%l.prime==0) return false;
    }
    I d=n-1;
    int k=0;
    while((d&1)==0) { d>>=1; k++; }
    for(int base:{2,3,5,7,11,13,17}) {
        I a=power(base,d,n);
        if (a==1 || a==n-1) continue;
        bool good=false;
        for(int j=1;j<k;j++) {
            a=(__int128)a*a%n;
            if(a==n-1) { good=true; break; }
            if(a==1) return false;
        }
        if(!good) return false;
    }
    return true;
}

int main(int argc,char**argv) {
    if(argc>2 || (argc==2 && std::string(argv[1])!="--quick")) return 2;
    I high=argc==2?1200000000:full;
    int limit=int(std::sqrt(double(4*high)));
    assert(I(limit)*limit<=4*high && I(limit+1)*(limit+1)>4*high);
    make_roots(int(std::sqrt(double(high+4000)))+1);
    std::vector<std::vector<uint8_t>> col(max_c+1);
    // Sieve every numerator s² + 3 c² for all possible step offsets c.
    // Only query admissible s with integer norms > lower. Thus a zero
    // modulo any of the sieving primes certifies a proper divisor.
    std::vector<std::vector<Pair>> rows(max_g+1);
    // All columns for the same g lie in the same class up to sign.
    // Process even and odd offsets separately to reduce peak memory.
    for(int parity:{0,1}) {
        #pragma omp parallel for schedule(dynamic)
        for(int c=2-parity;c<=max_c;c+=2) {
            auto& row=col[c];
            row.assign(limit+1,1);
            for(auto [l,x]:primes) {
                if(x<0 && c%l!=0) continue;
                int root=x<0?0:(I(c)*x)%l;
                for(int j=root;j<=limit;j+=l) row[j]=0;
                if(root!=0) for(int j=l-root;j<=limit;j+=l) row[j]=0;
            }
        }
        #pragma omp parallel for schedule(dynamic)
        for(int g=2-parity;g<=max_g;g+=2) {
            if(g==2) continue;
            int init=g%2==1 ? 1 : g%4, step=g%2==1 ? 2 : 4;
            for(int s=init;s<=limit;s+=step) {
                if(s%3==0 || !col[std::abs(g-2)][s] || !col[g+2][s]) continue;
                I p=(I(s)*s+3*(g-2)*(g-2))/4;
                if(p<=lower || p>high) continue;
                assert(p%6==1);
                int k=2;
                while(k<6 && col[g-2+4*k][s]) k++;
                int adjacent=1;
                I last=p;
                while(adjacent<k) {
                    I next=last+6*(g+4*(adjacent-1));
                    bool earlier=false;
                    for(I test=last+6;test<next;test+=6) if(prime_between(test)) {
                        earlier=true; break;
                    }
                    if(earlier) break;
                    last=next;
                    adjacent++;
                }
                rows[g].push_back({s,k,adjacent});
            }
        }
        for(auto& row:col) std::vector<uint8_t>().swap(row);
    }
    for(int g=1;g<=max_g;g++) for(auto row:rows[g])
        std::printf("%d %d %d %d\n",g,row.s,row.length,row.consecutive);
}
