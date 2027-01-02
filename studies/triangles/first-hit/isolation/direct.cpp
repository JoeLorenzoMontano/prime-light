// Independent full-box check. Standard C++17 plus unsigned __int128.
// Input: plan.py jobs, one scale per line. See direct.md.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <utility>
#include <vector>
using namespace std;
using I=int64_t;
using U=uint64_t;
using Pair=pair<int,int>;
using Readings=array<U,10>;
constexpr array<Pair,10> forms={{
    {1,-1},{1,1},{5,-3},{5,-1},{5,1},{5,3},
    {25,-3},{25,-1},{25,1},{25,3}
}};
constexpr int W=2*3*7*13*19;
constexpr array<int,3> cut={19,151,997};
I norm(I x,I y){return x*x+3*y*y;}

bool prime(U n){
    if(n<2 || n%2==0)return n==2;
    for(U t=3;t*t<=n;t+=2) if(n%t==0)return false;
    return true;
}
bool ten_primes(const Readings& n){
    // All readings at this point are odd and > 7.
    // Fermat only rejects. Trial division proves all positive results.
    for(U v:n){
        U t=1, x=2;
        for(U e=v-1;e;e>>=1){
            if(e&1)t=(__uint128_t)t*x%v;
            x=(__uint128_t)x*x%v;
        }
        if(t!=1)return false;
    }
    return all_of(n.begin(),n.end(),prime);
}
struct Scale{
    I h,c,d;
    int R;
    array<vector<U>,3> groups;
    array<vector<U>,2> primes;
    Readings values(I a,I b)const{
        Readings out{};
        int i=0;
        for(auto [m,r]:forms)out[i++]=norm(m*a-3*r*d,m*b+r*c);
        return out;
    }
    vector<Pair> wheel()const{
        vector<Pair> residues={{0,0}};
        for(int p:{2,3,7,13,19}){
            vector<Pair> next;
            int w=W/p;
            while(w%p!=1)w+=W/p;
            for(int i=0;i<p;i++)for(int j=0;j<p;j++){
                bool good=true;
                for(U n:values(i,j))if(n%p==0)good=false;
                if(good)for(auto [x,y]:residues)
                    next.emplace_back((x+w*i)%W,(y+w*j)%W);
            }
            residues.swap(next);
        }
        return residues;
    }
    set<Pair> exceptions()const{
        // A proper hit of a wheel prime p is missed iff n=p for a
        // wheel prime > 7. Invert each form at every such (x,y).
        set<Pair> extra;
        for(int x=-4;x<=4;x++)for(int y=-2;y<=2;y++){
            if(norm(x,y)!=13 && norm(x,y)!=19)continue;
            for(auto [m,r]:forms){
                I s=x+3*r*d,t=y-r*c;
                if(s%m || t%m || s<=0 || s>m*R || t < -m*R || t>m*R)continue;
                extra.emplace(s/m,t/m);
            }
        }
        return extra;
    }
    void check(int a,int b,bool extra){
        auto n=values(a,b);
        if(extra)for(U v:n)for(U p:{2,3,7,13,19})
            if(v!=p && v%p==0)return;
        for(int i=0;i<10;i++){
            U v=n[i];
            if(v<=7 || v==U(h) || v%5==0 || (v!=11 && v%11==0)
               || (v!=17 && v%17==0))return;
            for(int k=0;k<i;k++)if(v==n[k])return;
        }
        int level=0;
        for(const auto& block:primes){
            bool ok=true;
            for(U p:block){
                for(U v:n)if(v!=p && v%p==0){ok=false;break;}
                if(!ok)break;
            }
            if(!ok)break;
            ++level;
        }
        U key=2*U(norm(a,b))+(level==2 && ten_primes(n));
        for(int i=0;i<=level;i++)groups[i].push_back(key);
    }
    void run(){
        assert(0<c && c<=1048576 && 0<d && d<=1048576 && h==norm(c,d));
        assert(0<R && R<=252000);
        for(int mod:{1,2})for(int p=23;p<=997;p++)
            if(p%3==mod && prime(p))primes[p>151].push_back(p);
        groups[0].reserve(30000000);
        for(auto [x,y]:wheel())
            for(int a=x?x:W;a<=R;a+=W)
                for(int b=(y+R)%W-R;b<=R;b+=W)check(a,b,false);
        for(auto [a,b]:exceptions())check(a,b,true);
        for(int i=0;i<3;i++){
            auto& vals=groups[i];
            sort(vals.begin(),vals.end());
            U single=0, hits=0, alone=0;
            for(size_t j=0;j<vals.size();j++){
                U q=vals[j]/2;
                bool only=(j==0 || vals[j-1]/2!=q) &&
                          (j+1==vals.size() || vals[j+1]/2!=q);
                single+=only;
                hits+=vals[j]%2;
                alone+=only && vals[j]%2;
            }
            cout<<h<<' '<<cut[i]<<' '<<vals.size()<<' '<<single
                <<' '<<hits<<' '<<alone<<'\n';
        }
        cout.flush();
    }
};
int main(){
    cout<<"h cutoff survivors isolated hits isolated_hits\n";
    int j,flag,lower;
    for(int k=0;k<4;k++){
        Scale job{};
        if(!(cin>>j>>job.h>>job.c>>job.d>>flag>>lower>>job.R))return 1;
        assert(j==19 && lower==0);
        job.run();
    }
    // Drain the generator if all 1024 rows were supplied in a pipeline.
    I value;
    while(cin>>value){}
}
