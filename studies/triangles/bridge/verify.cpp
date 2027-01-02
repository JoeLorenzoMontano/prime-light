// g++ -O3 -std=c++17 verify.cpp -o verify && ./verify < minima
// Exact verification by reducing each stretched row to a polynomial
// of the two previous central norms, and trial division through sqrt(n).
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <string>
#include <array>
using namespace std;
using I=long long;
constexpr int bound=50002000;
vector<int> primes;
void require(bool b){if(!b)abort();}
void sieve(){
    vector<bool> composite(bound+1);
    for(int i=2;i<=bound;i++)if(!composite[i]){
        primes.push_back(i);
        if(I(i)*i<=bound)for(int j=i*i;j<=bound;j+=i)composite[j]=true;
    }
}
bool prime(I n){
    if(n<2)return false;
    require(n<I(bound)*bound);
    for(int p:primes){
        if(I(p)*p>n)break;
        if(n%p==0)return false;
    }
    return true;
}
I sq(I n){return n*n;}
int main(int argc, char** argv){
    const bool fresh = argc==2 && std::string(argv[1])=="--fresh";
    require(argc==1||fresh);
    sieve();
    vector<pair<int,int>> results;I largest=0;
    for(int h=fresh?10003:13;h<=(fresh?50000:10000);h+=6){
        if(!prime(h))continue;
        int k,a,b,c,d;
        require(scanf("%d%d%d%d%d",&k,&a,&b,&c,&d)==5);
        require(k==h&&a>0&&a<=1000000&&b>=-1000000&&b<=1000000);
        require(c>=1&&c<=224&&d>=1&&d<=130&&sq(c)+3*sq(d)==h);
        I p=sq(a+3*d)+3*sq(b-c),q=sq(a-3*d)+3*sq(b+c);
        set<I> values{p,q,h};
        for(int i=1;i<=2;i++){
            I x[5]={};
            for(int j=1;j<=4;j++){
                x[j]=5*(5-j)*p+5*j*q-12*h*j*(5-j);
                values.insert(x[j]);
            }
            p=x[2];q=x[3];
        }
        require(values.size()==11);
        for(auto x:values){require(x>7&&prime(x));largest=max(largest,x);}
        results.emplace_back(max(a,abs(b)),h);
        if(h==613)printf("h=613 radius=%d a=%d b=%d c=%d d=%d\n",max(a,abs(b)),a,b,c,d);
    }
    int ch;while((ch=getchar())!=EOF)require(ch==' '||ch=='\n'||ch=='\t'||ch=='\r');
    sort(results.begin(),results.end());
    if(fresh){
        require(results.size()==1945);
        printf("Verified 1945 fresh scales and 19450 norms. Largest %lld. Median %d, max %d at h=%d.\n",
               largest,results[972].first,results.back().first,results.back().second);
        return 0;
    }
    require(results.size()==610);
    printf("Verified 610 scales and 6100 norms. Largest %lld. Median %.1f, max %d at h=%d.\n",largest,(results[304].first+results[305].first)/2.,results.back().first,results.back().second);
}
