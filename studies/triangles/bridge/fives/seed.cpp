// Starting radii for 10,000 < h <= 50,000. Initially tests all (7x,7y)
// through 3,360. No small-prime exclusions beyond the specified cutoff.
#include <algorithm>
#include <iostream>
#include <cstdint>
using I=long long;
bool prime(I x){
 if(x<2)return false;
 if(!(x%2))return x==2;
 for(I d=3;d*d<=x;d+=2)if(x%d==0)return false;
 return true;
}
I sq(I x){return x*x;}
int main(){
 for(int h=10003;h<=50000;h+=6)if(prime(h)){
  int c=0,d=0;
  for(int i=1;i*i<h;i++)for(int j=1;3*j*j<h;j++)if(i*i+3*j*j==h){if(c)abort();c=i;d=j;}
  if(!c)abort();
  int A=0,B=0,best=481;
  for(int x=1;x<best;x++)if(x%3)for(int y=1-best;y<best;y++)if((x+y)%2==0){
   I v[10]; int n=0;
   for(int m:{1,5,25})for(int k:{-3,-1,1,3})if(m>1||k*k==1){
    I u=sq(7*m*x-3*k*d)+3*sq(7*m*y+k*c);
    if(u<=7||u==h||std::find(v,v+n,u)!=v+n)goto reject;
    for(int p:{13,19,31,37,43,61,67,73,79,97})if(u%p==0&&u!=p)goto reject;
    v[n++]=u;
   }
   for(I u:v)if(!prime(u))goto reject;
   best=std::max(x,std::abs(y));A=7*x;B=7*y;
   reject:;
  }
  std::cout<<h<<" "<<c<<" "<<d<<" "<<A<<" "<<B<<std::endl;
 }
}
