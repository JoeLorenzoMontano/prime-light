// Inside Job. R2 flags the separate cutoff-19 run. The usual scanner
// already filters the split primes. Complete the tests at inert primes.
vector<U> groups[3];
set<pair<int,int>> small;
static constexpr int cut[]={19,151,997};
static U key(int a,int b){return sq(a/7)+3*sq(b/7);}

struct Div{U p,x,lim;};
static const vector<Div>& inert(int level){
    static const auto arr=[](){
        array<vector<Div>,3> tab;
        for(U p=5;p<=997;p+=6){
            U i=2;
            for(;i*i<=p;i++)if(p%i==0)break;
            if(i*i<=p)continue;
            U x=1;
            for(int j=0;j<6;j++)x*=2-p*x;
            if(x*p!=1)abort();
            for(int l=0;l<3;l++)if(p<=U(cut[l]))tab[l].push_back({p,x,~U(0)/p});
        }
        return tab;
    }();
    return arr[level];
}

#ifdef ENDPOINT
#include "near.inc"
#endif

void accept(int level,int a,int b,const U* nums){
#ifdef ENDPOINT
    near(nums,a,b);
#else
    groups[level].push_back(key(a,b));
    if(level==2){
        for(int i=0;i<10;i++)if(!probable(nums[i]))return;
        points.emplace(a,b);
    }
#endif
}

void candidate(int level,int a,int b,bool recovery=false){
#ifdef ENDPOINT
    if(level!=2)return;
#endif
    U nums[10];
    const auto& divs=inert(level);
    for(int l=0;l<10;l++){
        auto [m,k]=forms[l];
        U n=sq(m*a-3*k*d)+3*sq(m*b+k*c);
        if(n<=7||n==U(h)||find(nums,nums+l,n)!=nums+l)return;
        if(recovery){
            for(U p=2;p<=U(cut[level])&&p<n;p++)if(n%p==0)return;
        }else{
            if(n<1000)return; // delegated to the exhaustive recovery pass
            for(const auto& z:divs)if(n*z.x<=z.lim)return;
        }
        nums[l]=n;
    }
    accept(level,a,b,nums);
}

void finish(){
    for(auto [a,b]:small)
        for(int l=R2?0:1;l<3;l++)candidate(l,a,b,true);
#ifdef ENDPOINT
    #pragma omp critical
    {printf("%lld %zu\n",h,candidates);}
    return;
#endif
    size_t singles[3]={},realSingles[3]={};
    for(int l=R2?0:1;l<3;l++){
        auto& v=groups[l];
        sort(v.begin(),v.end());
        for(size_t i=0;i<v.size();i++)
            if((!i||v[i-1]!=v[i])&&(i+1==v.size()||v[i]!=v[i+1]))singles[l]++;
        for(auto [a,b]:points){
            auto [lo,hi]=equal_range(v.begin(),v.end(),key(a,b));
            if(lo==hi)abort();
            if(hi-lo==1)realSingles[l]++;
        }
    }
    #pragma omp critical
    {
        printf("%lld %zu",h,points.size());
        for(int l=0;l<3;l++)printf(" %zu %zu %zu",groups[l].size(),singles[l],realSingles[l]);
        for(auto [a,b]:points)printf(" %d %d",a,b);
        puts("");
    }
    for(auto& v:groups)vector<U>().swap(v);
}
