// C++17 exact replay of all scale counts, including the first-witness tie rule.
// From studies/triangles/bridge:
// c++ -std=c++17 -O3 scales.cpp -o /tmp/check-scales
// /tmp/check-scales < ../../../scales.js
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <iterator>
#include <sstream>
#include <tuple>
#include <vector>
using namespace std;

constexpr array<int,7> caps{70,140,280,560,1120,2240,3360};
constexpr int radius=caps.back();
constexpr int norm(int x,int y){return x*x+3*y*y;}
constexpr int top=norm(5*radius+9*58,5*radius+3*100);

// Every norm prime above 7 is 1 mod 6. A prime factor p>3 can
// strike precisely p^2 + 6kp among such numbers at or above p^2.
vector<bool> composite(top/6+1);
void sieve(){
    composite[0]=true;
    for(int p=5;p*p<=top;p+=2){
        bool prime=true;
        for(int t=3;t*t<=p;t+=2)if(p%t==0){prime=false;break;}
        if(prime)for(int j=p*p/6;j<=top/6;j+=p)composite[j]=true;
    }
}
bool accepted(int n){
    if(n>top || n<0)abort();
    return n>7 && n%6==1 && !composite[n/6];
}

int main(){
    sieve();
    ostringstream out;
    out<<"const scaleData={\"limits\":[";
    for(unsigned i=0;i<caps.size();++i)out<<(i?",":"")<<caps[i];
    out<<"],\"rows\":[";
    vector<tuple<int,int,int>> records;
    int found=0;
    array<int,7> total{},coverage{},fewest{},most{};
    fewest.fill(1000000000);
    tuple<int,int> last{};
    for(int h=13;h<=10000;h+=6){
        if(!accepted(h))continue;
        int c=0,d=0;
        for(int x=1;x*x<h;x++)for(int y=1;3*y*y<h;y++)
            if(norm(x,y)==h){
                if(c!=0)abort();
                c=x;d=y;
            }
        if(!c)abort();
        // Generate every admissible residue from the two parent values
        // and the distance |W|^2=12h. Along the fivefold stretch the
        // j-th interior norm is 5(5-j)p+5jq-12h*j(5-j).
        auto parents=[&](int a,int b){
            int mid=norm(a,b)+3*h, delta=6*(b*c-a*d);
            return pair<int,int>(mid-delta,mid+delta);
        };
        auto child=[&](int p,int q,int j){
            return 5*(5-j)*p+5*j*q-12*h*j*(5-j);
        };
        array<int,7> counts{};
        tuple<int,int,int> best{radius+1,0,0};
        auto local=[](int n){return n%6==1&&n%7!=0;};
        for(int u=1;u<=42;u++)for(int v=0;v<42;v++){
            auto [x,y]=parents(u,v);
            if(!local(x)||!local(y))continue;
            bool pass=true;
            for(int j=1;j<=4;j++)if(!local(child(x,y,j)))pass=false;
            if(!pass)continue;
            // The lower bound -radius is itself divisible by 42.
            static_assert(radius%42==0);
            for(int a=u;a<=radius;a+=42)for(int b=v-radius;b<=radius;b+=42){
                auto [p,q]=parents(a,b);
                if(p==h||q==h||p==q||!accepted(p)||!accepted(q))continue;
                array<int,6> nums{p,q};
                int i=1;
                for(;i<=4;i++){
                    int z=child(p,q,i);
                    if(z==h||!accepted(z))break;
                    nums[i+1]=z;
                }
                if(i<=4)continue;
                sort(nums.begin(),nums.end());
                if(adjacent_find(nums.begin(),nums.end())!=nums.end())continue;
                // Test the second row using fresh coordinates and exact odd trial division.
                vector<long long> ten(nums.begin(),nums.end());
                for(int k:{-3,-1,1,3}){
                    long long X=25*a-3*k*d,Y=25*b+k*c;
                    long long n=X*X+3*Y*Y;
                    if(n<=7||n%2==0||n==h||find(ten.begin(),ten.end(),n)!=ten.end())break;
                    long long divisor=3;
                    while(divisor*divisor<=n && n%divisor)divisor+=2;
                    if(divisor*divisor<=n)break;
                    ten.push_back(n);
                }
                if(ten.size()==10)records.emplace_back(h,b,a);
                int r=max(a,abs(b));
                best=min(best,make_tuple(r,b,a));
                for(unsigned j=0;j<caps.size();j++)counts[j]+=(r<=caps[j]);
            }
        }
        auto [r,b,a]=best;
        if(r<=radius)last=max(last,make_tuple(r,h));
        out<<(found++?",":"")<<"["<<h<<","<<c<<","<<d<<",[";
        for(unsigned j=0;j<caps.size();j++){
            total[j]+=counts[j];
            coverage[j]+=(counts[j]>0);
            fewest[j]=min(fewest[j],counts[j]);
            most[j]=max(most[j],counts[j]);
            out<<(j?",":"")<<counts[j];
        }
        out<<"],[";
        if(r<=radius)out<<a<<","<<b;
        out<<"]]";
    }
    out<<"],\"second\":[";
    sort(records.begin(),records.end());
    for(unsigned i=0;i<records.size();i++){
        auto [h,b,a]=records[i];
        out<<(i?",":"")<<"["<<h<<","<<a<<","<<b<<"]";
    }
    cout<<records.size()<<" runs through the second stretch.\n";
    out<<"]};\n";
    string saved((istreambuf_iterator<char>(cin)),istreambuf_iterator<char>());
    if(saved!=out.str()){
        cerr<<"The recomputed file differs from scales.js.\n";
        return 1;
    }
    cout<<"Exact match for "<<found<<" scales and "<<found*caps.size()<<" counts.\n";
    cout<<"radius covered total min max\n";
    for(unsigned i=0;i<caps.size();i++)
        cout<<caps[i]<<" "<<coverage[i]<<" "<<total[i]<<" "<<fewest[i]<<" "<<most[i]<<"\n";
    cout<<"Latest first witness at radius "<<get<0>(last)<<" for h="<<get<1>(last)<<"\n";
}
