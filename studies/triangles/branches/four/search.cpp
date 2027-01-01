// Exhaustive sieve of repeated central fivefold expansions.
// Build g++ -O3 -march=native -fopenmp -std=c++17 search.cpp -lgmp -o search
// Run OMP_NUM_THREADS=4 ./search 100000000 100000000 >pairs.txt 2>log
// stdout rows: d t probable_prefix. All survivors are emitted, regardless
// of prefix, for deterministic verification by check.cpp. The Python
// audit checks separately the cases whose least value is <=997.
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <omp.h>
#include <gmp.h>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
struct Form {int a,k;};
vector<Form> forms;
constexpr int base=4*3*7*13*19;
constexpr int cycle=4*7*13*19;
constexpr int cutoff=199,final_cut=997;
vector<int> residues[cycle];
struct Filter{
    int p;
    vector<unsigned char> pass;
    vector<U> mask;
    vector<int> shift;
};
vector<Filter> filter;
constexpr int L=4;
int modpow(int x,int k,int p){
    int v=1;
    while(k){if(k&1)v=v*x%p; x=x*x%p;k>>=1;}
    return v;
}
bool hit(int p,int d,int t,int a,int k){
    int x=a*t%p,y=(a*d+2*k)%p;
    return (x*x+3*y*y)%p==0;
}
template<int W>void prepare(){
    forms={{1,-1},{1,1}};
    for(int r=1,a=5;r<=L;r++,a*=5)for(int k=-3;k<=3;k+=2)forms.push_back({a,k});
    // An admissible t is nonzero modulo 3, odd for d odd and equal to d
    // modulo 4 otherwise. Avoiding 7 forces 7 | d and t. A multiple
    // of 5 for t is allowed, subject to the two tests at the parents.
    for(int d=0;d<cycle;d++){
        if(d%7) continue;
        for(int t=0;t<base;t++){
            if((d&1)?!(t&1):((d-t)%4!=0))continue;
            if(t%3==0)continue;
            if(t%7)continue;
            bool ok=true;
            for(int p:{7,13,19})for(auto [a,k]:forms) if(hit(p,d,t,a,k)){ok=false;break;}
            if(ok)residues[d].push_back(t);
        }
    }
    // Split primes have two linear factors. For the others only zero
    // simultaneously in both coordinates can make a multiple.
    for(int p=5;p<=final_cut;p+=2){
        if(base%p==0)continue;
        bool isprime=true;
        for(int b=3;b*b<=p;b+=2)if(p%b==0)isprime=false;
        if(!isprime)continue;
        Filter f;
        f.p=p;
        f.pass.assign(p*p,1);
        int r=0;
        while(r<p&&(r*r+3)%p)r++;
        for(int d=0;d<p;d++){
            auto pass=f.pass.data()+d*p;
            for(auto [a,k]:forms){
                if(a%p==0){assert(p==5 && k%5);continue;}
                int b=(d+2*k*modpow(a,p-2,p)+p*20)%p;
                if(r==p){if(!b)pass[0]=false;continue;}
                int y=r*b%p;
                pass[y]=pass[(p-y)%p]=false;
            }
        }
        // Each word screens 64 consecutive wheel periods. A cyclic
        // shift changes the starting residue without resieving.
        if(p<=cutoff && p%3==1){
            f.mask.resize(p*(p+W));
            int inv=modpow((base*64)%p,p-2,p);
            int inv64=modpow(64,p-2,p);
            f.shift.resize(base);
            for(int t=0;t<base;t++) f.shift[t]=t*inv%p;
            for(int d=0;d<p;d++){
                const auto pass=f.pass.data()+d*p;
                auto mask=f.mask.data()+d*(p+W);
                U v=0;
                for(int i=0;i<64;i++)v|=U(pass[(i*base)%p])<<i;
                for(int j=0,z=0;j<p;j++){
                    mask[z]=v;
                    z+=inv64;if(z>=p)z-=p;
                    v=(v>>1)|(U(pass[((j+64)*base)%p])<<63);
                }
                for(int j=0;j<W;j++)mask[p+j]=mask[j];
            }
        }
        filter.push_back(move(f));
    }
    // order by small split primes, then remaining primes
    stable_sort(filter.begin(),filter.end(),[](const Filter& x,const Filter& y){
        return (x.p%3==1?0:1)<(y.p%3==1?0:1);
    });
}
struct Scores{U visited=0,survived=0,hist[19]{},rows=0;};
inline int score(int d,int t,mpz_t v){
    int got=0;
    for(auto [a,k]:forms){
        U x=U(a)*t, y=U(a)*d+2*k;
        B n=(B(x)*x+3*B(y)*y)/4;
        mpz_import(v,1,-1,sizeof(n),0,0,&n);
        if(!mpz_probab_prime_p(v,2))break;
        ++got;
    }
    return got;
}
template<int W>void scan(int low,int high,int tmax){
    prepare<W>();
    double start=omp_get_wtime();
    Scores total;
    int complete=0;
    #pragma omp parallel
    {
        Scores local;
        mpz_t v;mpz_init(v);
        #pragma omp for schedule(dynamic,128)
        for(int z=low;z<=high;z+=7){
            const int d=z;
            auto& choices=residues[d%cycle];
            if(!choices.size())continue;
            local.rows++;
            const U *tab[64];const int *off[64];
            int n=0;
            for(auto& f:filter){
                int p=f.p,a=d%p;
                if(p<=cutoff && p%3==1){
                    tab[n]=f.mask.data()+a*(p+W);
                    off[n++]=f.shift.data();
                }
            }
            for(int t:choices){
                alignas(64) U bits[W];
                const U* row=tab[0]+off[0][t];
                for(int i=0;i<W;i++)bits[i]=row[i];
                for(int j=1;j<8;j++){
                    row=tab[j]+off[j][t];
                    for(int i=0;i<W;i++)bits[i]&=row[i];
                }
                for(int j=8;j<n;j++){
                    row=tab[j]+off[j][t];
                    for(int i=0;i<W;i++)bits[i]&=row[i];
                }
                for(int i=0;i<W;i++)while(bits[i]){
                    int T=t+(64*i+__builtin_ctzll(bits[i]))*base;
                    bits[i]&=bits[i]-1;
                    if(T>tmax)continue;
                    local.visited++;
                    bool ok=true;
                    for(auto& f:filter){
                        int p=f.p;if(p<=cutoff && p%3==1)continue;
                        if(!f.pass[(d%p)*p+T%p]){ok=false;break;}
                    }
                    if(!ok)continue;
                    ++local.survived;
                    int k=score(d,T,v);
                    local.hist[k]++;
                    #pragma omp critical
                    {printf("%d %d %d\n",d,T,k);}
                }
            }
            int nn=__atomic_add_fetch(&complete,1,__ATOMIC_RELAXED);
            if(nn%100000==0)fprintf(stderr,"d=%d rows=%d %.3fs\n",d,nn,omp_get_wtime()-start);
        }
        mpz_clear(v);
        #pragma omp critical
        {
            total.rows+=local.rows;total.visited+=local.visited;total.survived+=local.survived;
            for(int k=0;k<=18;k++)total.hist[k]+=local.hist[k];
        }
    }
    fprintf(stderr,"d=[%d,%d] tmax=%d rows=%lu candidates=%lu survivors=%lu elapsed=%.3fs\n",low,high,tmax,total.rows,total.visited,total.survived,omp_get_wtime()-start);
    for(int i=0;i<=18;i++)fprintf(stderr,"%d %lu\n",i,total.hist[i]);
}
int main(int argc,char**argv){
    static_assert(80*64*base>=100000000);
    int high=argc>1?atoi(argv[1]):100000000;
    int tmax=argc>2?atoi(argv[2]):100000000;
    int low=argc>3?atoi(argv[3]):7; // d=7 and above
    assert(low>=7&&low%7==0&&high<=100000000&&high>=low);
    assert(tmax>0&&tmax<=100000000);
    if(tmax<=base*64*16)scan<16>(low,high,tmax);
    else if(tmax<=base*64*32)scan<32>(low,high,tmax);
    else scan<80>(low,high,tmax);
}
