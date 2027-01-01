// Forward replication, 5x only. Output one "d t" row per full success.
// g++ -std=c++17 -O3 -fopenmp replicate.cpp -o replicate
// ./replicate [low_exclusive high_inclusive]
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>

using I = std::int64_t;
using U = std::uint64_t;

static U multiply(U a, U b, U n) {
    return static_cast<U>(static_cast<__uint128_t>(a) * b % n);
}

// Strong probable prime test for the first 12 prime bases, deterministic
// here (Sorenson and Webster, Strong pseudoprimes to twelve prime bases).
// All inputs are odd, greater than 37 and smaller than 6.26e18.
static bool prime(U n) {
    assert(n > 37 && n % 2 && n < 6260000000000000000ULL);
    U exponent = n - 1;
    int s = 0;
    while (exponent % 2 == 0) { exponent /= 2; ++s; }
    for (U base : {2,3,5,7,11,13,17,19,23,29,31,37}) {
        U x = 1;
        for (U e = exponent; e; e >>= 1) {
            if (e & 1) x = multiply(x, base, n);
            base = multiply(base, base, n);
        }
        if (x == 1 || x == n - 1) continue;
        for (int j = 1; j < s && x != n - 1; ++j) x = multiply(x, x, n);
        if (x != n - 1) return false;
    }
    return true;
}

static bool success(I d, I t) {
    const I p = (t*t + 3*(d-2)*(d-2)) / 4;
    assert(p % 6 == 1 && t % 7 == 0 && d % 7 == 0);
    if (!prime(p) || !prime(p + 6*d)) return false;
    // The direct square (5*t)^2 can overflow. Expand from p instead.
    for (I i = 1; i <= 4; ++i)
        if (!prime(25*p + 30*i*(d-2) + 12*i*i)) return false;
    return true;
}

struct Rule { int period, offset; };

// Sieve in j, where t = first + step*j. All factors are proper since
// the smallest parent exceeds 10^14. Use the original parent numerators
// and four interior numerators, so 5 remains a valid sieve prime.
static std::vector<Rule> rules(int d, I first, int step) {
    constexpr int limit = 3000;
    std::array<bool, limit+1> composite{};
    std::vector<Rule> result;
    const I a = d - 2;
    for (int l = 3; l <= limit; l += 2) {
        if (composite[l]) continue;
        for (int j = l*l; j <= limit; j += 2*l) composite[j] = true;
        for (int j = 0; j < l; ++j) {
            const I r = (first + step*j) % l;
            const I u = r*r + 3*a*a;
            bool bad = (u % l == 0) || ((u + 24*d) % l == 0);
            for (int i = 1; i <= 4 && !bad; ++i) {
                const I c = 5*a + 4*i;
                bad = (25*r*r + 3*c*c) % l == 0;
            }
            if (bad) result.push_back({l,j});
        }
    }
    return result;
}

static std::vector<I> scan(int d, I low, I high) {
    // Six positions at 5x (including the two scaled parents) avoid 7.
    // Both linear factors of the norm must vanish at the remaining index 6.
    // Thus 5*t and 5*(d-2)+4*6 both vanish mod 7, forcing t=d=0 mod 7.
    // For odd d require odd t, for even d require t=d mod 4.
    // The sieve at 3 handles t != 0 mod 3.
    const int step = d % 2 ? 14 : 28;
    const int residue = d % 2 ? 7 : 7*((4 - d%4)%4);
    const I first = low + 1 + (residue + step - (low+1)%step) % step;
    if (first > high) return {};
    const int count = int((high-first)/step + 1);
    auto sieve = rules(d, first, step);
    constexpr int block = 1 << 17;
    std::vector<unsigned char> ok(block);
    std::vector<I> hits;
    for (int start = 0; start < count; start += block) {
        const int n = std::min(block, count-start);
        std::fill_n(ok.begin(), n, 1);
        for (auto &rule : sieve) {
            int j = rule.offset;
            for (; j < n; j += rule.period) ok[j] = 0;
            rule.offset = j - n;
        }
        for (int j = 0; j < n; ++j) if (ok[j]) {
            const I t = first + I(step)*(start+j);
            if (success(d,t)) hits.push_back(t);
        }
    }
    return hits;
}

static I parse(const char *s) {
    std::size_t end = 0;
    I value = std::stoll(s,&end);
    return s[end] ? -1 : value;
}

int main(int argc, char **argv) {
    I low = 100000000, high = 1000000000;
    if (argc != 1 && argc != 3) return 2;
    if (argc == 3) {
        try { low = parse(argv[1]); high = parse(argv[2]); }
        catch (...) { return 2; }
    }
    if (low < 20000000 || high > 1000000000 || low >= high) return 2;
    std::array<std::vector<I>, 101> results;
    #pragma omp parallel for schedule(dynamic)
    for (int d = 7; d <= 100; d += 7) results[d] = scan(d, low, high);
    for (int d = 7; d <= 100; d += 7)
        for (I t : results[d]) std::printf("%d %lld\n",d,(long long)t);
}
