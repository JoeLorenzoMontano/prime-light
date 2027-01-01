// Independently grade every pair emitted by search.cpp. Use g++ -O3
// -std=c++17 check.cpp -lgmp -o check; ./check < pairs.txt > masks.txt
// Deterministic within the first 12 prime bases bound of Sorenson & Webster,
// Strong pseudoprimes to twelve prime bases, Theorem 1.1.
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <cstdint>
#include <gmp.h>
using U=uint64_t;
using B=__uint128_t;
bool prime(B num){
    assert(num>997&&num%6==1&&num<B(1200)*1000000000000000000ULL);
    mpz_t n,a,d;
    mpz_inits(n,a,d,NULL);
    mpz_import(n,1,-1,sizeof(num),0,0,&num);
    mpz_sub_ui(d,n,1);
    unsigned s=mpz_scan1(d,0);
    mpz_fdiv_q_2exp(d,d,s);
    bool passed=true;
    const int bases[]={2,3,5,7,11,13,17,19,23,29,31,37};
    for(int b:bases){
        mpz_set_ui(a,b);
        mpz_powm(a,a,d,n);
        if(mpz_cmp_ui(a,1)==0)continue;
        passed=false;
        for(unsigned i=0;i<s;i++){
            mpz_add_ui(a,a,1);
            if(mpz_cmp(a,n)==0){passed=true;break;}
            mpz_sub_ui(a,a,1);
            mpz_mul(a,a,a);
            mpz_mod(a,a,n);
        }
        if(!passed)break;
    }
    mpz_clears(n,a,d,NULL);
    return passed;
}
int main(){
    U d,t;int screened;
    while(scanf("%lu%lu%d",&d,&t,&screened)==3){
        assert(d>=3&&d<=100000000&&t>0&&t<=100000000);
        B p=(t*t+3*(d-2)*(d-2))/4;
        B q=p+6*d;
        unsigned mask=prime(p)+2*prime(q);
        for(int r=0;r<3;r++){
            B row[6];
            for(int i=1;i<=6;i++){
                B n=49*p+7*i*(q-p-12)+12*i*i;
                row[i-1]=n;
                if(prime(n))mask|=1u<<(1+6*r+i);
            }
            p=row[2];q=row[3];
        }
        assert(__builtin_ctz(~mask)==screened);
        printf("%lu %lu %u\n",d,t,mask);
    }
}
