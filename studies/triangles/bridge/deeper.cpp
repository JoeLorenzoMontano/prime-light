// Trial division for both independent third-round hits and all eight final entries.
// c++ -std=c++17 -O3 deeper.cpp -o /tmp/deeper && /tmp/deeper < deeper.txt
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <set>
using namespace std;
using I=long long;
I sq(I x){return x*x;}
void require(bool ok){if(!ok)abort();}
bool prime(I n){
    if(n<3||n%2==0)return n==2;
    for(I p=3;p*p<=n;p+=2)if(n%p==0)return false;
    return true;
}
int main(){
    for(int run=0;run<2;run++){
        I a,b,c,d,h;
        require(scanf("%lld%lld%lld%lld%lld",&h,&a,&b,&c,&d)==5);
        require(h==(run?7129:4051)&&c>0&&d>0&&h==sq(c)+3*sq(d)&&prime(h));
        require(a>0&&a<=331968&&abs(b)<=331968);
        set<I> seen{h};
        I p=sq(a+3*d)+3*sq(b-c), q=sq(a-3*d)+3*sq(b+c);
        require(min(p,q)>7&&prime(p)&&prime(q));
        seen.insert(p);seen.insert(q);
        int count=2;
        for(int m=5;m<=625;m*=5){
            array<I,5> row{};
            for(int j=1;j<=4;j++){
                I k=2*j-5;
                I n=sq(m*a-3*k*d)+3*sq(m*b+k*c);
                require(n>7&&n==5*(5-j)*p+5*j*q-12*h*j*(5-j));
                seen.insert(n);
                row[j]=n;
                bool success=prime(n);
                require(success==(m<625||(run&&j>=2&&j<=3)));
                if(success)count++;
                if(m==625)printf("%lld %lld %s\n",h,n,success?"prime":"composite");
            }
            p=row[2];q=row[3];
        }
        require(seen.size()==19&&count==(run?16:14));
        printf("Verified %d primes at h=%lld.\n",count,h);
    }
    int x;
    require(scanf("%d",&x)==EOF);
}
