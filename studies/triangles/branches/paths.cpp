// Bounded minimum search. Each bit represents one actual t, 1 means keep.
// Build g++ -std=c++17 -O3 -march=native -fopenmp paths.cpp -lgmp -o paths
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <numeric>
#include <omp.h>
#include <gmp.h>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
constexpr int base=12*7*13*19, cycle=base/3, width=14;
constexpr int maxD=10300000,maxT=17700000;
static_assert(width*64*base>=maxT);
struct Form{int m,k;};
struct Filter{
    int p;
    vector<uint8_t> pass;
    vector<int> offsets;
    vector<U> bits;
};
vector<Form> terms;
vector<Filter> rules;
vector<int> starts[cycle];
bool prime(int p){
    for(int k=2;k*k<=p;k++)if(p%k==0)return false;
    return p>=2;
}
void prepare(int mode){
    // 0 = 555, 6 = 755, modes 1..5 = 77 using that interior edge
    terms={{1,-1},{1,1}};
    int M=1,h=0;
    vector<int> scales=mode==0?vector<int>{5,5,5}:mode==6?vector<int>{7,5,5}:vector<int>{7,7};
    for(int m:scales){
        M*=m; h*=m;
        for(int k=2-m;k<m;k+=2)terms.push_back({M,h+k});
        if(M==7&&mode<6)h+=2*(mode-3);
    }
    for(int p=5;p<=997;p+=2){
        if(!prime(p))continue;
        Filter f;f.p=p;f.pass.assign(p*p,1);
        // Invert t^2 = -3(d+2k/M)^2, enumerating roots by trial.
        int root=0;
        while(root<p&&(root*root+3)%p)root++;
        for(auto [m,k]:terms){
            if(m%p==0){assert(k%p);continue;}
            int b=0;
            while((m*b-2*k)%p)b++;
            for(int d=0;d<p;d++){
                int x=(d+b)%p;
                if(root==p&&x)continue;
                int j=x*root%p;
                f.pass[d*p+j]=f.pass[d*p+(p-j)%p]=0;
            }
        }
        if(p==7||p==13||p==19){
            for(int d=0;d<cycle;d++){
                auto& a=starts[d];
                if(p==7)for(int t=1;t<base;t++)
                    if(t%3&&((d%2)?t%2:(t-d)%4==0))a.push_back(t);
                a.erase(remove_if(a.begin(),a.end(),[&](int t){return !f.pass[d%p*p+t%p];}),a.end());
            }
            continue;
        }
        if((p%3==1&&p<=211)||p==5){
            // Slot for first term with residue t is t/(64*base) mod p.
            int inv=1;while((inv*64*base)%p!=1)inv++;
            for(int t=0;t<base;t++)f.offsets.push_back(t*inv%p);
            f.bits.resize(p*(p+width));
            for(int d=0;d<p;d++){
                auto row=f.pass.data()+d*p;
                U *out=f.bits.data()+d*(p+width),v=0;
                for(int i=0;i<64;i++)v|=U(row[(i*base)%p])<<i;
                for(int j=0;j<p;j++){
                    out[U(j)*base*inv%p]=v;
                    v=(v>>1)|(U(row[((j+64)*base)%p])<<63);
                }
                for(int j=0;j<width;j++)out[p+j]=out[j];
            }
        }
        rules.push_back(move(f));
    }
    stable_sort(rules.begin(),rules.end(),[](const Filter& a,const Filter& b){
        return (a.p%3==1)>(b.p%3==1);
    });
}
// Every rejection in this final stage has an explicit base-2 Fermat witness.
// The Python driver checks all survivors separately, including the other rows.
bool fermat(int d,int t,mpz_t n,mpz_t e,mpz_t x){
    for(auto [m,k]:terms){
        B a=B(m)*t,b=B(m)*d+2*k;
        B value=(a*a+3*b*b)/4;
        mpz_import(n,1,1,sizeof(B),0,0,&value);
        mpz_sub_ui(e,n,1);mpz_set_ui(x,2);
        mpz_powm(x,x,e,n);
        if(mpz_cmp_ui(x,1))return false;
    }
    return true;
}
int main(int argc,char**argv){
    if(argc!=4&&argc!=5)return 1;
    int low=argc==5?atoi(argv[4]):3;
    int mode=atoi(argv[1]),dmax=atoi(argv[2]),tmax=atoi(argv[3]);
    assert(low>=3&&low<=dmax);
    assert(mode>=0&&mode<=6&&dmax>=3&&dmax<=maxD&&tmax>0&&tmax<=maxT);
    double ts=omp_get_wtime();prepare(mode);
    const int words=(tmax+64*base-1)/(64*base);
    U after=0,passed=0,sd=0,st=0;
    #pragma omp parallel reduction(+:after,passed,sd,st)
    {
        mpz_t n,e,x;mpz_inits(n,e,x,NULL);
        #pragma omp for schedule(dynamic,256)
        for(int d=low;d<=dmax;d++){
            const auto& a=starts[d%cycle];
            if(a.empty())continue;
            const U *mask[64]; const int *off[64];int count=0;
            for(const auto &f:rules)if(!f.bits.empty()){
                mask[count]=f.bits.data()+(d%f.p)*(f.p+width);
                off[count++]=f.offsets.data();
            }
            assert(count<=64);
            for(int start:a){
                if(start>tmax)break;
                alignas(64) U bits[width];
                auto first=mask[0]+off[0][start];
                copy_n(first,width,bits);
                for(int j=1;j<count;j++){
                    const U* z=mask[j]+off[j][start];
                    for(int k=0;k<width;k++)bits[k]&=z[k];
                    if(j==7||j==13){
                        U any=0;for(auto v:bits)any|=v;
                        if(!any)break;
                    }
                }
                for(int k=0;k<words;k++)while(bits[k]){
                    int t=start+base*(k*64+__builtin_ctzll(bits[k]));
                    bits[k]&=bits[k]-1;
                    if(t>tmax||U(t)*t+3*U(d-2)*(d-2)<=4*997)continue;
                    bool pass=true;
                    for(auto& f:rules){
                        if(!f.bits.empty())continue;
                        if(!f.pass[(d%f.p)*f.p+t%f.p]){pass=false;break;}
                    }
                    if(!pass)continue;
                    ++after;sd+=d;st+=t;
                    if(fermat(d,t,n,e,x)){
                        ++passed;
                        #pragma omp critical
                        {printf("candidate %d %d\n",d,t);fflush(stdout);}
                    }
                }
            }
        }
        mpz_clears(n,e,x,NULL);
    }
    printf("summary %lu %lu %lu %lu\n",after,sd,st,passed);
    fprintf(stderr,"mode %d elapsed %.1fs\n",mode,omp_get_wtime()-ts);
}
