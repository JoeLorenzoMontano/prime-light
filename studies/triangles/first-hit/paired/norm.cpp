// Enumerate competitors of each archived hit at exactly the same start norm.
// Input: j,h,c,d,cap,a,b. All searched bands fit signed 64-bit arithmetic.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
#include <set>
using namespace std;
using I=int64_t;
#ifdef NDEBUG
#error "Enable checks"
#endif
vector<int> primes;
I square(I x){return x*x;}
I root(I n){
    I r=sqrt(double(n));
    while(square(r)>n)--r;
    while(square(r+1)<=n)++r;
    return r;
}
struct Probe{
    int j;
    I h,c,d,cap,a,b;
    I cutoff[5]={7,0,0,0,0};
    int count[5]={};
    int firstfactor(I x,I y){
        I labels[10];int n=0;
        for(int m:{1,5,25})for(int r:{-1,1,-3,3}){
            if(m==1&&abs(r)==3)continue;
            I val=square(m*x-3*r*d)+3*square(m*y+r*c);
            assert(val==m*m*(x*x+3*y*y)+3*r*r*h+6*m*r*(c*y-d*x));
            if(val<=7||val==h||find(labels,labels+n,val)!=labels+n)return 0;
            labels[n++]=val;
        }
        assert(n==10);
        for(int p:primes){
            if(p>cutoff[4])break;
            for(I val:labels)if(val!=p&&val%p==0)return p;
        }
        return cutoff[4]+1;
    }
    void run(){
        assert(12<=j&&j<=27&&c>0&&d>0&&h==c*c+3*d*d&&h%7&&h<=(I(1)<<56));
        assert(0<a&&a<=cap&&abs(b)<=cap&&cap<1300000&&a%7==0&&b%7==0);
        const double L=2*j*log(2.);
        cutoff[1]=I(L);cutoff[2]=I(L*L);cutoff[3]=997;cutoff[4]=I(L*L*L);
        assert(cutoff[4]<60000);
        I A=a/7,B=b/7,q=square(A)+3*square(B);
        int self=0;
        // All competitors passing 7 have coordinates divisible by 7.
        I hi=min(cap/7,root((q-1)/3));
        for(I y=0;y<=hi;y++){
            I n=q-3*square(y),x=root(n);
            if(square(x)!=n||x>cap/7)continue;
            for(I Y:{7*y,-7*y}){
                if(7*x==a&&Y==b){self++;}
                else {
                    int p=firstfactor(7*x,Y);
                    for(int k=0;k<5;k++)count[k]+=(p>cutoff[k]);
                }
                if(!y)break;
            }
        }
        assert(self==1);
        cout<<j<<" "<<h<<" "<<a<<" "<<b;
        for(int k=0;k<5;k++)cout<<" "<<count[k];
        cout<<"\n";
    }
};
int main(){
    vector<bool> composite(60001);
    for(int p=2;p<=60000;p++)if(!composite[p]){
        primes.push_back(p);
        if(p<=245)for(int k=p*p;k<=60000;k+=p)composite[k]=true;
    }
    Probe job;
    while(cin>>job.j>>job.h>>job.c>>job.d>>job.cap>>job.a>>job.b){
        Probe probe=job;
        probe.run();
    }
    assert(cin.eof());
}
