// Build once for each search using -DSOURCE='"../minimum.cpp"' and friends.
#define main original_search_entry
#include SOURCE
#undef main
#include <iostream>
int main() {
    constexpr unsigned N=1000000;
    std::vector<bool> composite(N+1);
    unsigned tested=0,missed=0;
    for (unsigned p=2; p<=N; ++p) if (!composite[p]) {
        if (p<=N/p)
            for(unsigned n=p*p;n<=N;n+=p)composite[n]=true;
        if (p<=7)continue;
        ++tested;
        if(!probable(p))++missed;
    }
    std::cout<<SOURCE<<": tested "<<tested<<" primes above seven through "<<N
             <<", rejected "<<missed<<", accepted 13: "<<probable(13)<<"\n";
    return (tested==78494 && !missed && probable(13)) ? 0 : 1;
}
