// Included inside Job. Only for j=17,20.
using Wide=__uint128_t;
long long hist[2][11]={};

static bool prime(U n){
    // Deterministic in this range, using the first twelve prime bases.
    U d=n-1;
    int e=__builtin_ctzll(d);
    d>>=e;
    for(U b:{2,3,5,7,11,13,17,19,23,29,31,37}){
        U y=1;
        for(U i=d;i;i>>=1){
            if(i&1)y=Wide(y)*b%n;
            b=Wide(b)*b%n;
        }
        if(y==1||y==n-1)continue;
        for(int i=1;i<e && y!=n-1;i++)y=Wide(y)*y%n;
        if(y!=n-1)return false;
    }
    return true;
}
struct Divisor{ U p,inv,bound; };
static const vector<Divisor>& divisors(){
    static const vector<Divisor> table=[](){
        vector<Divisor> out;
        vector<bool> composite(1100001);
        for(U p=3;p<composite.size();p+=2)if(!composite[p]){
            for(U i=p*p;i<composite.size();i+=2*p)composite[i]=true;
            // p divides n iff n times its inverse modulo 2^64
            // is at most floor((2^64-1)/p).
            U x=1;
            for(int t=0;t<6;t++)x*=2-p*x;
            if(p*x!=1)abort();
            out.push_back({p,x,~U(0)/p});
        }
        if(out[149].p>997 || out.back().p<=1000000)abort();
        return out;
    }();
    return table;
}

void rough(int a,int b){
    U nums[10];
    int next[10],D=0;
    const auto& table=divisors();
    for(int i=0;i<10;i++){
        auto [m,r]=forms[i];
        U x=sq(m*a-3*r*d)+3*sq(m*b+r*c);
        if(x>=1000000000000000ULL)abort();
        if(x<=1000000000 || x==U(h) || find(nums,nums+i,x)!=nums+i)return;
        nums[i]=x;
        if(!(x&1))return;
        int l=0;
        for(;l<150;l++)if(x*table[l].inv<=table[l].bound)return;
        if(prime(x)){next[i]=-1;continue;}
        D++;
        for(;;l++){
            auto [p,inv,bound]=table[l];
            if(p*p*p>x)break;
            if(x*inv<=bound)return;
        }
        next[i]=l;
    }
    hist[0][D]++;
    bool both=true;
    for(int i=0;i<10 && both;i++)if(next[i]>=0){
        U n=nums[i];
        for(int l=next[i];;l++){
            auto [p,inv,bound]=table[l];
            if(Wide(p)*p*p*p*p>Wide(n)*n)break;
            if(n*inv<=bound){both=false;break;}
        }
    }
    if(both)hist[1][D]++;
    if(getenv("TRACE_ROUGH")){
        #pragma omp critical
        {fprintf(stderr,"ROW %lld %d %d %d %d\n",h,a,b,D,int(both));}
    }
}
void report(){
    #pragma omp critical
    {
        printf("%d %lld",j0,h);
        for(auto& row:hist)for(auto x:row)printf(" %lld",x);
        puts("");
    }
}
