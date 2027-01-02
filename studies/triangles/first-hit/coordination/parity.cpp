// Combine parity of the primitive grid count with the signed coefficient.
// Build both first. A separate sieve supplies validation labels only.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
constexpr int N=1000000000, B=512;
vector<unsigned char> parity(N/6+1);
vector<int> signed_sum(N/6+1);
vector<bool> sieve(N/6+1,true);
struct Step{int c,d,h,hits=0,first=0,extra=0,first_all=0;};

int canonical(int x){
    int r=x%3;
    assert(r);
    return r==1 || r==-2 ? x : -x;
}
bool both(int n,int x){
    return parity[n/6] && signed_sum[n/6]==2*canonical(x);
}
void coefficients(){
    for(int x=1;x*x<=N;++x)if(x%3)
        for(int y=1-(x&1); x*x+3*y*y<=N; y+=2){
            int slot=(x*x+3*y*y)/6;
            signed_sum[slot]+=(y?2:1)*canonical(x);
            if(y && gcd(x,y)==1)parity[slot]^=1;
        }
}
void validate(){
    sieve[0]=false;
    for(int64_t p=5;p*p<=N;p+=2)if(p%3){
        // Include all odd divisors here. Repeated marks are harmless.
        int64_t j=p*p;
        for(;j<=N;j+=6*p)sieve[j/6]=false;
    }
    vector<bool> expected(N/6+1);
    for(int64_t p=7;p*p<=N;p+=6)if(sieve[p/6])
        for(int64_t v=p*p;v<=N;v*=p)expected[v/6]=true;
    int64_t tests=0, primes=0,powers=0;
    for(int n=7;n<=N;n+=6){
        int i=n/6;
        ++tests;
        assert(bool(parity[i])==(sieve[i]||expected[i]));

        primes+=sieve[i];
        powers+=expected[i];
    }
    int64_t points=0, joint=0;
    for(int x=1;x*x<=N;++x)if(x%3)
        for(int y=1-(x&1); x*x+3*y*y<=N; y+=2){
            int n=x*x+3*y*y;
            if(n<=1)continue;
            ++points;
            assert(both(n,x)==sieve[n/6]);
            joint+=both(n,x);
        }
    assert(joint==primes);
    cout<<"limit values_1_mod_6_above_1 primes split_higher_powers points combined_hits mismatches\n"
        <<N<<" "<<tests<<" "<<primes<<" "<<powers<<" "<<points<<" "<<joint<<" 0\n"<<flush;
}
void search(Step& s){
    // All starts with a divisible by 3 or different parities fail at stage 1.
    for(int b=-B;b<=B;++b)for(int a=(b%2?1:2);a<=B;a+=2)if(a%3){
        int values[11]={s.h},size=1;
        bool incomplete=false;
        const int z=a*a+3*b*b;
        const int w=b*s.c-a*s.d;
        for(int m: {1,5,25}){
            for(int r: {1,-1,3,-3}){
                if(m==1 && abs(r)==3)continue;
                int n=m*m*z+3*r*r*s.h+6*m*r*w;
                assert(n>=0 && n<=N && n%6==1);
                if(n<=7||!parity[n/6]||find(values,values+size,n)!=values+size)goto stop;
                incomplete|=!both(n,m*a-3*r*s.d);
                values[size++]=n;
            }
        }
        {
            assert(size==11);
            int R=max(a,abs(b));
            if(s.first_all==0||R<s.first_all)s.first_all=R;
            if(incomplete)++s.extra;
            else{
                ++s.hits;
                if(!s.first||R<s.first)s.first=R;
            }
        }
        stop: ;
    }
}
int main(){
    coefficients();
    validate();
    vector<Step> steps;
    for(int d=1;3*d*d<=250000;++d)
        for(int c=1;c*c+3*d*d<=250000;++c){
            int h=c*c+3*d*d;
            if(h%6==1 && both(h,c))steps.push_back({c,d,h});
        }
    sort(steps.begin(),steps.end(),[](auto x,auto y){return x.h<y.h;});
    assert(steps.size()==10996);
    #pragma omp parallel for schedule(dynamic, 8)
    for(int i=0;i<int(steps.size());++i)search(steps[i]);
    int covered=0,wrong=0,hits=0,extra=0;
    for(auto &s:steps){
        hits+=s.hits; extra+=s.extra;
        covered+=(s.first!=0); wrong+=(s.first!=s.first_all);
    }
    cout<<"scales combined_hits combined_covered parity_extra_hits parity_wrong_first\n"
        <<steps.size()<<" "<<hits<<" "<<covered<<" "<<extra<<" "<<wrong<<"\n";
    cout<<"scale combined_first parity_first\n";
    for(auto &s:steps)if(s.first_all)cout<<s.h<<" "<<s.first<<" "<<s.first_all<<"\n";
}
