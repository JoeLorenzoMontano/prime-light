// Rigorous CDF enclosure helper. Inputs and outputs in units of 2^-62.
#include <iostream>
#include <vector>
#include <cstdint>
#include <cassert>
using I=int64_t;
using Z=__int128;
constexpr int bits=62;
constexpr I B=I(1)<<bits;
int main(){
  int n,c;
  I q,a,b;
  std::cin>>n>>c>>q>>a>>b;
  assert(n==2048 && c==231 && q>0 && q<B && a>0 && b>0 && b<a && a<B/32);
  std::vector<I> last(n*(c-1)+1), row(last.size());
  last[0]=B;
  for(int h=0;h<=n;h++){
    int m;
    std::cin>>m;
    const int length=h*(c-1)+1;
    if(h){
      I carry=0;
      for(int k=0;k<length;k++){
        Z v=Z(carry)*q+Z(a)*last[k]-(k>=c?Z(b)*last[k-c]:0);
        I next=v>=0?I((v+B/2)>>bits):-I((B/2-v)>>bits);
        assert(next>-B-B/2 && next<B+B/2);
        row[k]=carry=next;
      }
      row.swap(last);
    }
    Z l1=0,prefix=0;
    for(int k=0;k<length;k++){
      I v=last[k];
      if(k<=m)prefix+=v;
      l1+=v>=0?v:-v;
    }
    assert(l1<B+B/2);
    std::cout<<I(prefix)<<'\n';
  }
}
