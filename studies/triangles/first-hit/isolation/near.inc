// Included inside Job in pool.cpp with ENDPOINT defined.
using Wide=__uint128_t;
size_t candidates=0;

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
        vector<bool> composite(19000001);
        for(U p=3;p<composite.size();p+=2)if(!composite[p]){
            for(U i=p*p;i<composite.size();i+=2*p)composite[i]=true;
            // p divides n iff n times its inverse modulo 2^64
            // is at most floor((2^64-1)/p).
            U x=1;
            for(int t=0;t<6;t++)x*=2-p*x;
            if(p*x!=1)abort();
            out.push_back({p,x,~U(0)/p});
        }
        if(out[149].p>997 || out.back().p<=18000000)abort();
        return out;
    }();
    return table;
}

// Every input already passed all primes up to 997, permitting equality.
void near(U const *nums,int a,int b){
    const auto& table=divisors();
    candidates++;
    U factors[10]={};
    for(int i=0;i<10;i++){
        U n=nums[i];
        if(n>=19000000ULL*19000000ULL)abort();
        if(n<=997)continue;
        if(!(n&1))abort();
        size_t j=167; // 168 primes through 997, omitting 2
        if(table[j].p!=1009)abort();
        for(;;j++){
            auto [p,x,bound]=table[j];
            if(p*p*p>n)break;
            if(n*x<=bound)return;
        }
        if(n>=1009ULL*1009ULL && !prime(n))factors[i]=j;
    }
    // Only prime or semiprime values remain. Record the least factors.
    for(int i=0;i<10;i++)if(factors[i]){
        for(size_t j=factors[i];;j++){
            auto [p,x,bound]=table[j];
            if(p*p>nums[i])abort();
            if(nums[i]*x<=bound){factors[i]=p;break;}
        }
    }
    #pragma omp critical
    {
        printf("%lld %d %d",h,a,b);
        for(auto f:factors)printf(" %llu",(unsigned long long)f);
        puts("");
    }
}
