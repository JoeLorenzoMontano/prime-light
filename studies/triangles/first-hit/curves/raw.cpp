// Exact scan of all discrete radius/cap fractions under a monotone interpolated model.
#include <vector>
#include <array>
#include <cstdio>
#include <iostream>
#include <cmath>
#include <random>
#include <algorithm>
#include <cassert>
#include <omp.h>
using namespace std;
struct Scale{
  int g,r,x,first;
  double h,c,d;
  vector<double> lam,f;
};
constexpr array<int,10> m={1,1,5,5,5,5,25,25,25,25};
constexpr array<int,10> k={-1,1,-3,-1,1,3,-3,-1,1,3};
double phi(const Scale& s,double a,double b){
   double den=1;
   for(int i=0;i<10;i++){
      auto X=m[i]*a-3*k[i]*s.d;
      auto Y=m[i]*b+k[i]*s.c;
      den*=log(max(11., X*X+3*Y*Y));
   }
   return 1/den;
}
double at(const vector<double>& arr,int r,int cap){
   if(r==cap)return arr.back();
   double pos=double(r)*r*(arr.size()-1)/cap/cap;
   int i=pos;
   return arr[i]+(pos-i)*(arr[i+1]-arr[i]);
}
struct Break{
    double frac, pre, after;
    int obs;
};
struct Stat{
  double d=0;
  int point=-1,count=0;
};
int main(int argc,char**argv){
   int bins,q,n;double C;
   cin>>bins>>q>>n>>C;
   vector<double> v(q),w(q);
   for(int i=0;i<q;i++)cin>>v[i]>>w[i];
   vector<Scale> src(n);
   array<int,2> R={0,0};
   for(Scale& s:src){
      cin>>s.g>>s.h>>s.c>>s.d>>s.r>>s.x>>s.first;
      s.g-=18;
      assert(s.g==0||s.g==1);
      R[s.g]=s.r;
      assert((s.x==0)==(s.first==0));
   }
   assert(cin && n==3072);
   #pragma omp parallel for
   for(int h=0;h<n;h++){
      auto &s=src[h];
      const double fac=C*0.5*double(s.r)*s.r*(s.h-1)/(s.h-10)/bins;
      s.lam.assign(bins+1,0.);
      for(int b=0;b<bins;b++){
         double r=s.r*sqrt((b+.5)/bins);
         double tot=0.;
         for(int i=0;i<q;i++){
            double z=r*v[i];
            tot+=w[i]*(phi(s,r,z)+phi(s,z,r));
         }
         s.lam[b+1]=s.lam[b]+fac*tot;
      }
   }
   double total=0;
   for(auto& s:src)total+=s.lam.back();
   printf("area cells=%d edge quadrature=%d expected starts=%.8f\n",bins,q,total);fflush(stdout);
   const int B=stoi(argv[1]);
   for(int cond=0;cond<2;cond++){
      array<vector<double>,2> means;
      for(auto& m:means)m.assign(bins+1,0.);
      for(auto& s:src){
         s.f.resize(bins+1);
         for(int i=0;i<=bins;i++){
             double lam=s.lam[i],cap=s.lam[bins];
             double p=cond?(s.x?1-pow(1-lam/cap,s.x):0.):-expm1(-lam);
             s.f[i]=p;
             means[s.g][i]+=p;
         }
      }
      int off[]={0,R[0]};
      vector<Break> table(R[0]+R[1]+1);
      for(int g=0;g<2;g++){
         for(int r=1;r<=R[g];r++){
            long long prod=(long long)r*R[1-g];
            int ix=off[g]+r;
            double pre=at(means[g],r-1,R[g])+at(means[1-g],(prod-1)/R[g],R[1-g]);
            double post=at(means[g],r,R[g])+at(means[1-g],prod/R[g],R[1-g]);
            table[ix]={double(r)/R[g],pre,post,0};
         }
      }
      auto evaluate=[&](vector<int>& xs){
         sort(xs.begin(),xs.end(),[&](int a,int b){return table[a].frac<table[b].frac;});
         Stat best;
         auto assess=[&](int at,int cur,double mean){
           if(fabs(cur-mean)>fabs(best.d))best={cur-mean,at,cur};
         };
         int seen=0;
         while(seen<(int)xs.size()){
            int x=xs[seen];
            assess(x,seen,table[x].pre);
            do { ++seen; } while(seen<(int)xs.size() && table[xs[seen]].frac==table[x].frac);
            assess(x,seen,table[x].after);
         }
         assess(R[0],seen,table[R[0]].after);
         return best;
      };
      vector<int> observed;
      for(auto& s:src)if(s.x)observed.push_back(off[s.g]+s.first);
      Stat ob=evaluate(observed);
      printf("condition=%d max_signed=%.10f fraction=%.10f at radius/cap=%.10f count=%d expected=%.8f\n",cond,ob.d,ob.d/n,table[ob.point].frac,ob.count,ob.count-ob.d);
      for(double f:{0.25,0.50,0.75,1.00}){
          int seen=0;
          for(auto& s:src)seen+=s.first>0&&s.first<=s.r*f;
          printf("radius/cap %.2f %d %.8f\n",f,seen,at(means[0],int(R[0]*f),R[0])+at(means[1],int(R[1]*f),R[1]));
      }
      fflush(stdout);
      if(B==0)continue;
      vector<double> dist(B);
      #pragma omp parallel for
      for(int b=0;b<B;b++){
         mt19937_64 rng(0x7259110000ULL+b+1000000*cond);
         vector<int> sim;sim.reserve(src.size());
         for(auto& s:src){
            double u=(rng()>>11)*0x1.0p-53;
            if(u>=s.f.back())continue;
            int right=upper_bound(s.f.begin(),s.f.end(),u)-s.f.begin();
            double area=((right-1)+(u-s.f[right-1])/(s.f[right]-s.f[right-1]))/bins;
            int r=max(1,(int)ceil(s.r*sqrt(area)));
            assert(r<=s.r);
            sim.push_back(off[s.g]+r);
         }
         dist[b]=fabs(evaluate(sim).d);
      }
      sort(dist.begin(),dist.end());
      int exceed=dist.end()-lower_bound(dist.begin(),dist.end(),fabs(ob.d)-1e-9);
      printf("reps %d exceed %d p %.8f 95pct_fraction %.8f\n",B,exceed,(exceed+1.)/(B+1.),dist[(int)ceil(.95*B)-1]/n);
      fflush(stdout);
   }
}
