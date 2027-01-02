// Summing canonical coordinates produces T. A sieve supplies separate labels.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I = int64_t;
constexpr int limit=1000000000, cap=512, K=8;
constexpr int mods[]={3,5,13,31,127};
constexpr int forms[][2]={{1,-1},{1,1},{5,-3},{5,-1},{5,1},{5,3},
                           {25,-3},{25,-1},{25,1},{25,3}};
const char* names[]={"prime","exact","primitive","mod3","mod5","mod13","mod31","mod127"};
constexpr unsigned all=(1u<<K)-1;
vector<int> tone(limit/6+1);
vector<bool> composite(limit+1);
struct Scale {int h,c,d;};
struct Stats {int hits[K]={},first[K]={},extra[K]={};};
void build(){
    for(int x=1;x*x<=limit;++x) if(x%3){
        int A=x%3==1?x:-x;
        for(int y=1-(x&1);;y+=2){
            int n=x*x+3*y*y;
            if(n>limit)break;
            // At most tau(n) canonical points, hence absolute sum <= 2n.
            I v=I(tone[n/6])+(y?2*A:A);
            assert(-2LL*n<=v && v<=2LL*n);
            tone[n/6]=int(v);
        }
    }
    composite[0]=composite[1]=true;
    for(int i=2;i*i<=limit;++i) if(!composite[i])
        for(int j=i*i;j<=limit;j+=i)composite[j]=true;
}
unsigned label(int x,int y,int n){
    assert(n%6==1 && n<=limit && n>7);
    int A=(x%3==1 || x%3==-2)?x:-x;
    I diff=I(tone[n/6])-2*A;
    unsigned mask=diff==0?2:0;
    if(!(diff%3 && diff%5 && diff%13 && diff%31 && diff%127) && gcd(x,y)==1){
        if(!diff)mask|=4;
        for(int i=0;i<5;++i)if(diff%mods[i]==0)mask|=8u<<i;
    }
    if(!composite[n]){
        assert(mask==all-1);
        mask|=1;
    }
    return mask;
}
void plane(){
    cout<<"limit points";
    for(auto name:names)cout<<" "<<name;
    cout<<"\n";
    I hist[6][K+1]={};
    vector<array<int,3>> fake;
    for(int x=1;x*x<=limit;++x) if(x%3){
        for(int y=1-(x&1);;y+=2){
            int n=x*x+3*y*y;
            if(n>limit)break;
            if(n<=7)continue;
            unsigned mask=label(x,y,n);
            if((mask&4)&&!(mask&1))fake.push_back({n,x,y});
            int j=0;
            for(int d=10000;d<n;d*=10)++j;
            ++hist[j][K];
            for(int i=0;i<K;++i)hist[j][i]+=(mask>>i)&1;
        }
    }
    for(int j=0,d=10000;j<6;++j){
        if(j)for(int i=0;i<=K;++i)hist[j][i]+=hist[j-1][i];
        cout<<d<<" "<<hist[j][K];
        for(int i=0;i<K;++i)cout<<" "<<hist[j][i];
        cout<<"\n";
        if(j<5)d*=10;
    }
    sort(fake.begin(),fake.end());
    cout<<"primitive_composite_matches "<<fake.size()<<"\n";
    cout<<"first_10_n_x_y_T\n";
    for(int i=0;i<min(10,int(fake.size()));++i){
        auto [n,x,y]=fake[i];
        cout<<n<<" "<<x<<" "<<y<<" "<<tone[n/6]<<"\n";
    }
    cout<<flush;
}
Stats box(Scale s){
    Stats st;
    for(int a=1;a<=cap;++a) if(a%3)
    for(int b=-cap+(a&1);b<=cap;b+=2){
        unsigned mask=all;
        int used[11]={s.h}, cnt=1;
        for(auto &f:forms){
            int m=f[0],r=f[1];
            int x=m*a-3*r*s.d, y=m*b+r*s.c, n=x*x+3*y*y;
            if(n<=7 || find(used,used+cnt,n)!=used+cnt){mask=0;break;}
            used[cnt++]=n;
            mask &= label(x,y,n);
            if(!mask)break;
        }
        if(!mask)continue;
        int radius=max(a,abs(b));
        for(int i=0;i<K;++i)if(mask&(1u<<i)){
            if(!(mask&1))++st.extra[i];
            ++st.hits[i];
            if(!st.first[i] || radius<st.first[i])st.first[i]=radius;
        }
    }
    return st;
}
int main(){
    build();
    plane();
    vector<Scale> steps;
    for(int c=1;c<=500;++c)for(int d=1;d<=288;++d){
        int h=c*c+3*d*d;
        if(h<=250000 && h%6==1 && !composite[h])steps.push_back({h,c,d});
    }
    sort(steps.begin(),steps.end(),[](Scale x, Scale y){return x.h<y.h;});
    assert(steps.size()==10996);
    vector<Stats> data(steps.size());
    #pragma omp parallel for schedule(dynamic,8)
    for(int j=0;j<int(steps.size());++j)data[j]=box(steps[j]);
    cout<<"scales "<<steps.size()<<" radius "<<cap<<" starts_per_scale "<<cap*(2*cap+1)<<"\n";
    cout<<"method hits extra covered wrong_first\n";
    for(int i=0;i<K;++i){
        I hits=0,extra=0,covered=0,wrong=0;
        for(auto &st:data){
            assert(st.hits[i]-st.extra[i]==st.hits[0]);
            hits+=st.hits[i]; extra+=st.extra[i]; covered+=(st.first[i]>0);
            wrong+=(st.first[i]!=st.first[0]);
        }
        cout<<names[i]<<" "<<hits<<" "<<extra<<" "<<covered<<" "<<wrong<<"\n";
    }
    cout<<"scale first_radius_if_hit other_first_if_different\n";
    for(int j=0;j<int(steps.size());++j){
        auto &st=data[j];
        if(none_of(begin(st.first),end(st.first),[](int r){return r>0;}))continue;
        cout<<steps[j].h<<" "<<st.first[0];
        for(int i=1;i<K;++i)if(st.first[i]!=st.first[0])cout<<" "<<names[i]<<"="<<st.first[i];
        cout<<"\n";
    }
}
