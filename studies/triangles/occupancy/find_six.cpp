// Exploratory search after the frozen experiment. The search is for existence.
// g++ -std=c++17 -O3 -fopenmp find_six.cpp -lgmpxx -lgmp -o find_six
// Use the independent Python check for the returned witness.
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <string>
#include <gmpxx.h>
#include <vector>
using I=int64_t;
#include "roots.hpp"

struct Rule { int l; std::vector<int> banned; };
// Set g=6, s=2a. The target points are a²+12j² for j=1,...,6.
// Six primes above 7 require a=7(6i+w) with w=1 or 5.
std::vector<Rule> rules(int w) {
    std::vector<Rule> out;
    for(auto [l,x]:primes) {
        if(l==7 || (x<0 && l>6)) continue;
        I inv=power(42,l-2,l);
        Rule rule{l,{}};
        for(int j=1;j<=6;j++) {
            if(x<0 && j%l!=0) continue;
            for(int sign:{1,-1}){
                I v=(2LL*j*sign*std::max(x,0)-7*w)*inv;
                rule.banned.push_back(int((v%l+l)%l));
            }
        }
        auto& a=rule.banned;
        std::sort(a.begin(),a.end());
        a.erase(std::unique(a.begin(),a.end()),a.end());
        out.push_back(rule);
    }
    return out;
}

bool probable(const mpz_class& n) {
    return mpz_probab_prime_p(n.get_mpz_t(),20)>0;
}

bool works(I a,bool all) {
    mpz_class base=mpz_class((long)a)*((long)a);
    for(int j=1;j<=6;j++)
        if(!probable(base+12*j*j)) return false;
    for(int j=1;j<=5;j++)
        for(int d=12*j*j+6;d<12*(j+1)*(j+1);d+=6)
            if(probable(base+d)) return false;
    if(all)
        for(int d=16;d<432;d+=6) if(probable(base+d)) return false;
    return true;
}

int main(int argc,char** argv) {
    if(argc>3 || (argc>1 && std::string(argv[1])!="--all")) return 2;
    const bool all=argc>=2;
    const I first_block=argc==3 ? std::stoll(argv[2]):0;
    if(first_block<0 || first_block>=165000) return 2;
    make_roots(15000);
    std::array<std::vector<Rule>,2> table={rules(1),rules(5)};
    constexpr I block=1<<18;
    std::atomic<I> result{0};
    // Stop as soon as one example is found. Thread order may affect the witness.
    #pragma omp parallel for schedule(dynamic)
    for(I part=first_block;part<165000;part++) {
        if(result.load()) continue;
        I start=250000+part*block;  // beyond the forecast window
        std::vector<uint8_t> ok(block);
        for(int w:{1,5}) {
            if(result.load()) break;
            std::fill(ok.begin(),ok.end(),1);
            for(const auto& rule:table[w/5]) {
                int l=rule.l,t=start%l;
                for(int b:rule.banned)
                    for(int j=(b-t+l)%l;j<block;j+=l) ok[j]=0;
            }
            for(int j=0;j<block;j++) if(ok[j]) {
                I a=42*(start+j)+7*w;
                if(works(a,all)) {
                    I prior=0;
                    result.compare_exchange_strong(prior,a);
                    break;
                }
            }
        }
    }
    if(!result) return 1;
    std::printf("a = %lld\n",(long long)result.load());
}
