// Independent conditional simulation of ranks at the cube-root screen.
// Input rows group, A (survivors), x (hits), K (first rank, 0 for x=0).
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <map>
#include <random>
#include <string>
#include <vector>
#include <omp.h>
using namespace std;
struct Ratio{
    int k,a;
    bool operator<(Ratio v)const{return int64_t(k)*v.a<int64_t(v.k)*a;}
};
struct Row{int a,x,k;};
using Stats=array<double,6>;
using Count=array<long long,6>;
struct Sweep{
    int n=0;
    map<Ratio,int> idx;
    vector<Row> rows;
    vector<vector<int>> loc;
    vector<vector<int>> percent;
    vector<double> before,after;
    double on_grid[101]={},expect=0,var=0;

    void prepare(){
        map<pair<int,int>,int> groups;
        int bound=0;
        for(auto r:rows){groups[{r.a,r.x}]++;bound=max(bound,r.a);}
        loc.resize(bound+1);
        percent.resize(bound+1);
        for(auto entry:groups){
            int a=entry.first.first;
            if(loc[a].size())continue;
            loc[a].resize(a+1);
            percent[a].resize(a+1);
            for(int k=1;k<=a;k++)idx[{k,a}]=0;
        }
        int d=0;
        for(auto& [r,j]:idx)j=d++;
        for(int a=1;a<=bound;a++)if(loc[a].size()){
            for(int k=1;k<=a;k++){
                loc[a][k]=idx.at({k,a});
                percent[a][k]=(100*k+a-1)/a;
            }
        }
        vector<long double> pmf(d);
        long double grid[101]={};
        for(auto [ax,num]:groups){
            auto [a,x]=ax;
            long double w=(long double)num*x/a;
            for(int k=1;k<=a-x+1;k++){
                pmf[loc[a][k]]+=w;
                grid[percent[a][k]]+=w;
                if(k<a)w*=(long double)(a-k-x+1)/(a-k);
            }
            expect+=double(num)*(a+1)/(x+1)/a;
            var+=double(num)*x*(a+1)*(a-x)/(double(a)*a*(x+1)*(x+1)*(x+2));
        }
        long double total=0;
        for(auto w:pmf){
            before.push_back(total);
            total+=w;
            after.push_back(total);
        }
        assert(fabsl(total-rows.size())<1e-9);
        for(int j=1;j<=100;j++)on_grid[j]=on_grid[j-1]+grid[j];
    }
    Stats one(uint64_t replicate)const{
        mt19937_64 rng(0x81a973f45b2ULL+replicate);
        int grid[101]={};
        double area=expect,up=0,down=0,gu=0,gd=0;
        vector<int> where;
        where.reserve(rows.size());
        for(auto [a,x,k]:rows){
            if(replicate){
                k=a;
                for(int l=a-x+1;l<=a;l++) k=min(k,uniform_int_distribution<int>(1,l)(rng));
            }
            where.push_back(loc[a][k]);
            grid[percent[a][k]]++;
            area-=double(k)/a;
        }
        sort(where.begin(),where.end());
        int seen=0;
        for(int j:where){
            down=max(down,before[j]-seen);
            seen++;
            up=max(up,seen-after[j]);
        }
        seen=0;
        for(int j=1;j<=100;j++){
            seen+=grid[j];
            gu=max(gu,seen-on_grid[j]);
            gd=max(gd,on_grid[j]-seen);
        }
        return {up,max(up,down),gu,max(gu,gd),area,fabs(area)};
    }
};
int main(int argc,char **argv){
    string group=argv[1];int B=stoi(argv[2]);
    Sweep s;
    char mark;
    int a,x,k;
    while(cin>>mark>>a>>x>>k){
        if(group.find(mark)==string::npos)continue;
        assert((x==0&&k==0)||(x>0&&k>0&&k<=a-x+1));
        s.n++;
        if(x)s.rows.push_back({a,x,k});
    }
    s.prepare();
    auto obs=s.one(0);
    Count worse={};
    #pragma omp parallel
    {
        Count local={};
        #pragma omp for schedule(static)
        for(int b=1;b<=B;b++){
            auto comp=s.one(b);
            for(int i=0;i<6;i++)local[i]+=comp[i]+1e-9>=obs[i];
        }
        #pragma omp critical
        for(int i=0;i<6;i++)worse[i]+=local[i];
    }
    cout<<group<<" n="<<s.n<<" covered="<<s.rows.size()<<" B="<<B<<" z="<<obs[4]/sqrt(s.var)<<endl;
    const char* names[]={"full+","fullAbs","grid+","gridAbs","area+","areaAbs"};
    for(int i=0;i<6;i++)printf("%-8s gap=%.9f fraction=%.9f worse=%lld p=%.6f\n",names[i],obs[i],obs[i]/s.n,worse[i],(worse[i]+1.0)/(B+1.0));
}
