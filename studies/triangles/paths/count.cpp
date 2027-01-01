// Independent direct count of route words. No template table or automata.
// c++ -O3 -std=c++17 count.cpp -o /tmp/pl-count && /tmp/pl-count >counts.csv
#include <array>
#include <vector>
#include <cstdio>
#include <cassert>
using namespace std;

constexpr int depth=306;
constexpr int bound=2+6*depth;
struct Ring{
    int p, size=0;
    int inv5=1,inv7=1;
    int x[depth+1]{},step[depth+1]{};
    int count[bound+1]{};
    void update(int z,int dir){
        if(!count[z])size++;
        count[z]+=dir;
        if(!count[z])size--;
    }
};
vector<Ring> rings;
int seven[depth+1],all[depth+1],one[depth+1],two[depth+1];

// Insert all interiors using their rational positions on the original edge.
// Choices are counted with orientation and an empty final choice.
void visit(int level,int digit,int m,int sevens){
    assert(0<=sevens && sevens<=level && level>=1 && level<=depth);
    int k=0;
    bool good=true;
    for(auto& r:rings){
        int p=r.p;
        int start=(r.x[level-1]+digit*r.step[level-1])%p;
        int len=r.step[level-1]*(m==5?r.inv5:r.inv7)%p;
        r.x[level]=start;
        r.step[level]=len;
        for(int i=1;i<m;i++)r.update((start+i*len)%p,+1);
        k++;
        if(r.size==p){good=false;break;}
    }
    if(good){
        all[level]++;
        if(m==7)seven[level]++;
        if(level==sevens+1)one[sevens]++;
        if(level==sevens+2)two[sevens]++;
        if(level<depth){
            if(m==7)for(int i=1;i<=5;i++)visit(level+1,i,7,sevens+1);
            visit(level+1,(m-1)/2,5,sevens);
        }
    }
    for(int j=0;j<k;j++){
        auto& r=rings[j];
        for(int i=1;i<m;i++)r.update((r.x[level]+i*r.step[level])%r.p,-1);
    }
}
int main(){
    for(int p=13;p<=bound;p+=6){
        int d=2;while(d*d<=p&&p%d)d++;
        if(d*d<=p)continue;
        Ring r{};r.p=p;r.step[0]=1;
        while(5*r.inv5%p!=1)++r.inv5;
        while(7*r.inv7%p!=1)++r.inv7;
        r.update(0,1);r.update(1,1);rings.push_back(r);
    }
    visit(1,0,5,0);visit(1,0,7,1);
    puts("rounds,pure_sevens,all_routes");
    for(int L=1;L<=depth;L++){
        if(L>=119){
            int cycle[]={27,25,23};
            int shift[]={17,21,19};
            assert(seven[L]==cycle[(L-1)%3]);
            assert(all[L]==5*L+shift[L%3]+2*(L<=301));
        }
        if(L>=41&&L+1<=depth)assert(one[L]==5+2*(L<=300));
        if(L>=41&&L+2<=depth)assert(two[L]==5);
        printf("%d,%d,%d\n",L,seven[L],all[L]);
    }
}
