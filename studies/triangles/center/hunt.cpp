// Guided search for complete central paths 555, 75 or 755. No density estimates.
// g++ -O3 -std=c++17 -march=native -fopenmp hunt.cpp -lgmp -o hunt
#include <array>
#include <algorithm>
#include <cstring>
#include <vector>
#include <cstdio>
#include <atomic>
#include <cmath>
#include <omp.h>
#include <cassert>
#include <gmp.h>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
struct Term{int m,k;};
vector<Term> terms;
constexpr int W=2*3*5*7*13*19;
constexpr int dm=400000000,tm=160000000;
constexpr int words=(tm/W)/64+1;
struct Rule {
    int p;
    vector<uint8_t> ok;
    vector<double> merit;
    vector<int> shift;
    vector<U> bits;
};
vector<Rule> filters;
vector<int> wheel[7*13*19];
bool five,two;
void init(){
    for(int k:{-1,1})terms.push_back({1,k});
    int m=1;
    for(int s:{five?5:7,5,two?1:5}){
        m*=s;
        for(int k=2-s;k<s;k+=2)terms.push_back({m,k});
    }
    for(int p=3;p<1000;p+=2){
        bool prime=true;
        for(int j=3;j*j<=p;j+=2)if(p%j==0)prime=false;
        if(!prime)continue;
        int root=0;
        while(root<p&&(root*root+3)%p)root++;
        if(root==p && p>5)continue;
        if(root==p)root=0;
        Rule r;r.p=p;r.ok.assign(p*p,1);
        for(int a=0;a<p;a++){
            auto row=r.ok.data()+p*a;
            for(auto [M,k]:terms){
                if(M%p==0)continue;
                int inv=1;while(inv*M%p!=1)inv++;
                int x=(a+2*k*inv%p+p)%p*root%p;
                row[x]=row[(p-x)%p]=0;
            }
            int n=count(row,row+p,1);
            r.merit.push_back(n?log(double(n)/p):-1e6);
        }
        if(p<=19){
            for(int j=0;j<7*13*19;j++){
                if(five&&j%7)continue;
                auto &v=wheel[j];
                if(p==3)for(int t=five?7:1;t<W;t+=five?14:2)v.push_back(t);
                v.erase(remove_if(v.begin(),v.end(),[&](int t){return !r.ok[j%p*p+t%p];}),v.end());
            }
        }else if(p<=199){
            int iw=1;while((iw*64*W)%p!=1)iw++;
            r.shift.resize(W);
            for(int i=0;i<W;i++)r.shift[i]=i*iw%p;
            r.bits.resize(p*(p+words));
            for(int j=0;j<p;j++){
                auto row=r.ok.data()+p*j;
                U* dst=r.bits.data()+j*(p+words); U bits=0;
                for(int k=0;k<64;k++)bits|=U(row[k*W%p])<<k;
                for(int k=0;k<p;k++){
                    dst[int64_t(k)*W*iw%p]=bits;
                    bits=bits>>1|U(row[(k+64)*W%p])<<63;
                }
                for(int k=p;k<p+words;k++)dst[k]=dst[k-p];
            }
        }
        filters.push_back(move(r));
    }
}
bool check(int d,int t){
    mpz_t n; mpz_init(n);bool result=true;
    for(auto [M,k]:terms){
        B x=B(M)*t,y=B(M)*d+2*k;B v=(x*x+3*y*y)/4;
        mpz_import(n,1,1,sizeof(B),0,0,&v);
        if(!mpz_probab_prime_p(n,12)){result=false;break;}
    }
    mpz_clear(n);return result;
}
bool run(int d,int& found){
    auto &v=wheel[d%(7*13*19)];
    int n=v.size();
    vector<U> slab(n*words,~U(0));
    int rem[200],a=0;
    for(auto &r:filters){
        int p=r.p,h=d%p;
        rem[a++]=h*p;
        if(p<=19||p>199)continue;
        U* base=r.bits.data()+h*(p+words);
        for(int j=0;j<n;j++){
            auto s=base+r.shift[v[j]],dest=slab.data()+j*words;
            for(int k=0;k<words;k++)dest[k]&=s[k];
        }
    }
    for(int j=0;j<n;j++)for(int k=0;k<words;k++){
        U bits=slab[j*words+k];
        while(bits){
            int t=v[j]+(k*64+__builtin_ctzll(bits))*W;bits&=bits-1;
            if(t>tm)continue;
            int i=0;
            for(auto &r:filters){
                if(r.p>199 && !r.ok[rem[i]+t%r.p])break;
                i++;
            }
            if(i==a&&check(d,t)){found=t;return true;}
        }
    }
    return false;
}
int main(int argc,char**argv){
    if(argc!=2|| (strcmp(argv[1],"555")&&strcmp(argv[1],"755")&&strcmp(argv[1],"75")))return 2;
    five=argv[1][0]=='5';
    two=strcmp(argv[1],"75")==0;
    double start=omp_get_wtime();init();
    vector<pair<double,int>> ds;
    for(int d=five?105:101;d<=(two?5000000:dm);d+=five?14:2){
        if(!five&&d%13!=0)continue;
        if(wheel[d%(7*13*19)].empty())continue;
        double score=0;
        for(auto &r:filters){
            if(r.p>109)break;
            score+=r.merit[d%r.p];
        }
        if(score<-1000)continue;
        score-=0.72*log1p(d/50000000.);
        ds.emplace_back(-score,d);
    }
    sort(ds.begin(),ds.end());
    fprintf(stderr,"%zu gap rows\n",ds.size());
    atomic<int> done{0},hit{0};
    #pragma omp parallel for schedule(dynamic,8)
    for(int i=0;i<int(ds.size());i++){
        if(hit.load())continue;
        int d=ds[i].second,t;
        if(run(d,t)){
            hit=d;
            printf("%s d=%d t=%d\n",argv[1],d,t);fflush(stdout);
        }
        int a=++done;
        if(a%25000==0)fprintf(stderr,"%d checked in %.2fs\n",a,omp_get_wtime()-start);
    }
    fprintf(stderr,"%d completed in %.2fs\n",done.load(),omp_get_wtime()-start);
    return hit.load()?0:1;
}
