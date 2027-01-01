#pragma once
// Small-prime residue table shared by the two standalone scans.
struct Root {int prime, root;};  // root of -3, or -1 for nonsplit primes
std::vector<Root> primes;

I power(I x,I k,I n) {
    I a=1;
    while(k) {
        if (k&1) a=(__int128)a*x%n;
        x=(__int128)x*x%n;
        k>>=1;
    }
    return a;
}

void make_roots(int bound) {
    std::vector<bool> ok(bound+1,true);
    for (int j=2;j*j<=bound;j++) if(ok[j])
        for (int k=j*j;k<=bound;k+=j) ok[k]=false;
    // For a split prime l = a² + 3 b², a/b gives a root.
    std::vector<int> roots(bound+1,-1);
    for (int b=1;3*b*b<=bound;b++) {
        for (int a=1;a*a+3*b*b<=bound;a++) {
            int l=a*a+3*b*b;
            if(l>=5 && ok[l]) roots[l]=a*power(b,l-2,l)%l;
        }
    }
    for(int l=5;l<=bound;l++) if(ok[l]) {
        int r=roots[l];
        assert((r>=0)==(l%3==1));
        if (r>=0) assert((I(r)*r+3)%l==0);
        primes.push_back({l,r});
    }
}
