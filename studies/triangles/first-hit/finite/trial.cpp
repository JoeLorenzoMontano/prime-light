// Verify every ten-prime start using trial division and the central-pair recurrence.
// Read rows h a b c d. Use only on the ten-reading extension.
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
using namespace std;
using I=int64_t;
constexpr I B=50003000;
vector<int> primes;
I sq(I x){return x*x;}
bool prime(I n){
    if(n<=7||n>=sq(B))return false;
    for(int p:primes){if(sq(p)>n)break; if(!(n%p))return false;}
    return true;
}
struct Row{I h,a,b,c,d;};
bool valid(Row s){
    auto [h,a,b,c,d]=s;
    if(h<=50000||h>250000||h%6!=1||a<1||a>1000000||b< -1000000||b>1000000||c<1||d<1||c>500||d>289||sq(c)+3*sq(d)!=h)return false;
    I x[11]={h,sq(a+3*d)+3*sq(b-c),sq(a-3*d)+3*sq(b+c)};
    I p=x[1],q=x[2];
    for(int i=3;i<=7;i+=4){
        for(int j=1;j<=4;j++)x[i+j-1]=5*(5-j)*p+5*j*q-12*h*j*(5-j);
        p=x[i+1];q=x[i+2];
    }
    sort(x,x+11);
    return adjacent_find(x,x+11)==x+11 && all_of(x,x+11,prime);
}
int main(){
    vector<bool> comp(B+1);
    for(I i=2;i<=B;i++)if(!comp[i]){
        primes.push_back(i);
        for(I j=i*i;j<=B;j+=i)comp[j]=true;
    }
    vector<Row> rows;
    int h,a,b,c,d,n;
    while((n=scanf("%d%d%d%d%d",&h,&a,&b,&c,&d))==5)rows.push_back({h,a,b,c,d});
    if(n!=EOF||rows.empty())abort();
    #pragma omp parallel for schedule(dynamic,8)
    for(int i=0;i<(int)rows.size();i++)if(!valid(rows[i]))abort();
    printf("Trial division and recurrence passed for %zu ten-reading starts.\n",rows.size());
}
