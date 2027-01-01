// Exhaust new pairs outside the previous 100-million square, in a norm shell.
// Reuse only the original wheel and prime masks. Encode a failing Fermat
// witness for every survivor, using the independent middle-pair recurrence.
#include "wheel.hpp"

constexpr int WMAX=240;
constexpr int old_side=100000000;
constexpr U million=1000000;
constexpr U limit=22500*million*million;
static_assert(WMAX*64*base>300000000);
static_assert(3ULL*180000000*180000000>4*limit);
inline U initial(int d,int t) {
    return (U(t)*t+3*U(d-2)*(d-2))/4;
}
struct Fermat {
    mpz_t n,ex,res;
    Fermat(){mpz_inits(n,ex,res,nullptr);}
    ~Fermat(){mpz_clears(n,ex,res,nullptr);}
    bool pass(B a) {
        mpz_import(n,1,-1,sizeof(a),0,0,&a);
        mpz_sub_ui(ex,n,1);
        mpz_set_ui(res,2);
        mpz_powm(res,res,ex,n);
        return mpz_cmp_ui(res,1)==0;
    }
    int first_failure(int d,int t) {
        B p=initial(d,t), q=p+6*d;
        if(!pass(p))return 0;
        if(!pass(q))return 1;
        for(int j=0;j<4;j++) {
            B r[4];
            for(int i=1;i<=4;i++){
                r[i-1]=25*p+5*i*(q-p-12)+12*i*i;
                if(!pass(r[i-1]))return 2+4*j+i-1;
            }
            p=r[1];q=r[2];
        }
        return 18;
    }
};
// Largest t with 4*initial <= 4*n for integral p. Guard sqrt rounding.
int tmax(U n,int d) {
    const U q=3*U(d-2)*(d-2);
    if (4*n<=q)return 0;
    U m=4*n-q;
    U t=sqrt(double(m));
    while(t*t>m)t--;
    while((t+1)*(t+1)<=m)t++;
    return int(t);
}
int main(int argc,char** argv){
    assert(argc==5);
    int low=atoi(argv[1]),high=atoi(argv[2]);
    U p0=strtoull(argv[3],nullptr,10),p1=strtoull(argv[4],nullptr,10);
    assert(7<=low && low%7==0 && low<=high && high<=180000000 && p0<p1 && p1<=limit);
    prepare<WMAX>();
    vector<Filter*> early,late;
    for(auto& f:filter) (f.mask.empty()?late:early).push_back(&f);
    assert(early.size()==18);
    double start=omp_get_wtime();
    U got=0,raw=0,scanned=0;
    #pragma omp parallel reduction(+:got,raw,scanned)
    {
        Fermat test;
        #pragma omp for schedule(dynamic,256)
        for(int d=low;d<=high;d+=7) {
            auto& choices=residues[d%cycle];
            if(choices.empty())continue;
            int tlo=max((d<=old_side?old_side:0),tmax(p0,d)),thi=tmax(p1,d);
            if(tlo>=thi)continue;
            const U *tab[18];
            const int *off[18];
            // 16-word blocks. An extra partial range on each end is clipped below.
            constexpr int block=16;
            int first=(tlo/(64*base*block))*block;
            int end=((thi/(64*base*block))+1)*block;
            assert(end<=WMAX);
            for(int h=0;h<18;h++){
                Filter& f=*early[h];
                tab[h]=f.mask.data()+(d%f.p)*(f.p+WMAX)+first;
                off[h]=f.shift.data();
            }
            for(int t:choices) {
                alignas(64) U bits[WMAX];
                int len=end-first;
                auto a=tab[0]+off[0][t], b=tab[1]+off[1][t];
                for(int i=0;i<len;i++)bits[i]=a[i]&b[i];
                for(int h=2;h<18;h+=2) {
                    a=tab[h]+off[h][t]; b=tab[h+1]+off[h+1][t];
                    for(int i=0;i<len;i++)bits[i]&=a[i]&b[i];
                }
                scanned+=len;
                for(int i=0;i<len;i++)while(bits[i]){
                    int T=t+(64*(i+first)+__builtin_ctzll(bits[i]))*base;
                    bits[i]&=bits[i]-1;
                    if(T<=tlo||T>thi)continue;
                    ++raw;
                    bool ok=true;
                    for(auto f:late){
                        int p=f->p;
                        if(!f->pass[(d%p)*p+T%p]){ok=false;break;}
                    }
                    if(!ok)continue;
                    int j=test.first_failure(d,T);
                    ++got;
                    #pragma omp critical
                    {printf("%d %d %d\n",d,T,j);}
                }
            }
            if(d%3500000==0)fprintf(stderr,"%d %.2fs\n",d,omp_get_wtime()-start);
        }
    }
    fprintf(stderr,"words=%lu early=%lu tested=%lu time=%.3fs\n",scanned,raw,got,omp_get_wtime()-start);
    return 0;
}
