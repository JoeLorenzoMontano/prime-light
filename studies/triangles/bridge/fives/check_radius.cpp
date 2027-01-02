// Independent bounded minimum search for a *single* centered-five scale.
// g++ -O3 -std=c++17 check_radius.cpp -o check_radius
// ./check_radius H MAX_RADIUS        e.g. ./check_radius 19 51989
// No input witness or output of the other search is needed.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;
using U = uint64_t;

constexpr int D = 2*3*13*19;    // side of one periodic tile
constexpr int group = 8*D;      // 8x8 tiles per block
constexpr int small = 64;
constexpr int primes[] = {31,37,43,61,67,73,79,97,103,109,127,139,151};
constexpr int countP = size(primes);

struct Pattern {
    int h, c, d;
    explicit Pattern(int scale) : h(scale), c(0), d(0) {
        if (h <= 7 || h > 50000 || h % 6 != 1 || !trial(h))
            throw invalid_argument("expected a prime h = 1 mod 6, 7 < h <= 50000");
        for (int i=1; i*i<h; i++)
            for (int j=1; 3*j*j<h; j++)
                if (i*i + 3*j*j == h) { c=i; d=j; }
        if (!c) throw runtime_error("missing scale representation");
    }

    // Compute the actual norms. Called on both full and residue coordinates.
    array<U,10> values(int x, int y) const {
        array<U,10> a{};
        int k = 0;
        for (int m : {1,5,25}) for (int r : {-3,-1,1,3}) {
            if (m == 1 && abs(r) == 3) continue;
            int64_t s = 7*m*x - 3*r*d, t = 7*m*y + r*c;
            a[k++] = U(s*s + 3*t*t);
        }
        return a;
    }

    static bool trial(U n) {
        if (n < 2 || n % 2 == 0) return n == 2;
        for (U d=3; d*d<=n; d+=2) if (n%d == 0) return false;
        return true;
    }

    // Filter only by Fermat's little theorem. Final acceptance always uses
    // exact trial division, even if a composite passes this base-2 check.
    static bool fermat(U n) {
        U v=1, base=2;
        for (U e=n-1; e; e>>=1) {
            if (e&1) v = (__uint128_t(v)*base)%n;
            base = (__uint128_t(base)*base)%n;
        }
        return v == 1;
    }

    bool success(int x,int y) const {
        auto a = values(x,y);
        for (int i=0;i<10;i++) {
            if (a[i]<=7 || a[i]==U(h)) return false;
            for (int j=0;j<i;j++) if (a[i]==a[j]) return false;
        }
        return all_of(a.begin(), a.end(), fermat) && all_of(a.begin(), a.end(), trial);
    }

    // Direct table for each (x,y) mod p. No root finding, modular inverses,
    // or assumptions that the scale is nonzero modulo p.
    vector<unsigned char> allowed(int p) const {
        vector<unsigned char> ok(p*p,1);
        for (int x=0;x<p;x++) for (int y=0;y<p;y++)
            for (U n: values(x,y)) if (n%p==0) { ok[p*x+y]=0; break; }
        return ok;
    }
};

struct Tiles {
    vector<pair<int,int>> offsets;
    array<vector<U>,countP> masks;

    explicit Tiles(const Pattern& pat) {
        auto p13=pat.allowed(13), p19=pat.allowed(19);
        // x=1..D, y=0..D-1 are periodic offsets. Parity and x % 3 != 0 follow
        // by reducing the norm modulo 2 and 3 respectively.
        for (int x=1;x<=D;x++) if (x%3)
            for (int y=x%2;y<D;y+=2)
                if (p13[13*(x%13)+y%13] && p19[19*(x%19)+y%19])
                    offsets.emplace_back(x,y);
        for (int k=0;k<countP;k++) {
            int p=primes[k];
            auto ok=pat.allowed(p);
            masks[k].resize(p*p);
            for (int i=0;i<p;i++) for (int j=0;j<p;j++) {
                U m=0;
                for (int t=0;t<64;t++) {
                    int x=(i+(t%8)*D)%p, y=(j+(t/8)*D)%p;
                    m |= U(ok[p*x+y]) << t;
                }
                masks[k][p*i+j]=m;
            }
        }
    }

    // All 64 copies of an offset inside a block, one bit per tile.
    U survivors(int x,int y) const {
        U m=~U(0);
        for (int k=0;k<countP && m;k++) {
            int p=primes[k];
            // y can be negative.
            m &= masks[k][p*(x%p) + ((y%p+p)%p)];
        }
        return m;
    }
};

int main(int argc, char** argv) try {
    if (argc!=3) throw invalid_argument("usage: check_radius H MAX_RADIUS");
    Pattern pat(stoi(argv[1]));
    int cap=stoi(argv[2]);
    if (cap<1 || cap>1000000) throw invalid_argument("radius must be in 1..1000000");
    // h>7. Modulo 7 both linear coordinates must be zero because
    // the required offsets exhaust all six nonzero residues, so a=7x, b=7y.
    int limit=cap/7, best=limit+1, X=0,Y=0;
    auto test = [&](int x,int y) {
        int r=max(x,abs(y));
        if (r<best && pat.success(x,y)) {best=r; X=x; Y=y;}
    };
    // A sieving prime may equal a reading. Check all such exceptions first:
    // n<=151 implies |7mx-3rd|<=12 and |7my+rc|<=7. Since d<=129,
    // c<=223 and |r|<=m, both |x| and |y| are <=64.
    int edge=min(small,limit);
    for (int x=1;x<=edge;x++) for (int y=-edge;y<=edge;y++) test(x,y);
    if (best>small+1 && limit>small) {
        Tiles tiles(pat);
        for (int bx=0; bx+1<best; bx+=group) {
            for (int by=-((limit+group-1)/group)*group; by<best; by+=group) {
                if (by+group-1<=-best) continue;
                for (auto [u,v]:tiles.offsets) {
                    int x=bx+u, y=by+v;
                    if (x>=best || y>=best) continue;
                    U mask=tiles.survivors(x,y);
                    while (mask) {
                        int t=__builtin_ctzll(mask);
                        test(x+(t%8)*D, y+(t/8)*D);
                        mask &= mask-1;
                    }
                }
            }
        }
    }
    if (!X) {cout << "No success for h=" << pat.h << " through " << cap << '\n'; return 1;}
    cout << "h=" << pat.h << " min=" << 7*best << " a=" << 7*X << " b=" << 7*Y
         << " c=" << pat.c << " d=" << pat.d << '\n';
    return 0;
} catch (const exception& e) { cerr << e.what() << '\n'; return 2; }
