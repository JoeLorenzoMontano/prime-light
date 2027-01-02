// Exact small-prime grid count. Input j,h,c,d,R from calibration.py.
#include<iostream>
#include<vector>
#include<cassert>
#include<iomanip>
#include<cmath>
using namespace std;
using LL=long long;
using XY=pair<int,int>;
vector<XY> points(int p,LL c,LL d,bool good){
    c%=p;d%=p;
    vector<XY> xy;
    for(int x=0;x<p;x++) for(int y=0;y<p;y++){
        bool ok=true;
        for(int m:{1,5,25}) for(int t:{1,-1,3,-3}){
            if(m==1&&abs(t)==3)continue;
            int u=7*m*x-3*t*d,v=7*m*y+t*c;
            if((u*u+3*v*v)%p==0){ok=false;break;}
        }
        if(ok==good)xy.emplace_back(x,y);
    }
    return xy;
}
int main(){
LL h,c,d,T;int j;
while(cin>>j>>h>>c>>d>>T){
    assert(h==c*c+3*d*d);
    auto a=points(13,c,d,true),b=points(19,c,d,true),w=points(5,c,d,false);
    assert(a.size()==25&&b.size()==81&&w.size()==2);
    // Seven divides both coordinates. Work in the reduced box.
    int M=T/7; LL count=0;
    constexpr int width=1482;
    // Count lifts in each class modulo 6*13*19 by their class modulo 5.
    // Slot five stores the sum over all five classes.
    LL nx[1482][6]={},ny[1482][6]={};
    for(int i=0;i<width;i++)for(int t=0;t<5;t++){
        int x=i+width*t;
        LL px=(M+width*5-x)/(width*5)-(x==0);
        LL py=px+(M+x)/(width*5)+(x==0);
        nx[i][x%5]=px;ny[i][x%5]=py;
        nx[i][5]+=px;ny[i][5]+=py;
    }
    // Combine the split-prime tests by CRT, impose parity and mod 3,
    // then subtract the two simultaneous forbidden pairs modulo 5.
    for(auto [u,v]:a)for(auto [r,s]:b){
       int x0=(u*19*11+r*13*3)%247, y0=(v*19*11+s*13*3)%247;
       assert(x0%13==u&&x0%19==r);
       for(int x=x0;x<width;x+=247)if(x%3!=0)
       for(int y=y0+((y0+x)%2)*247;y<width;y+=494){
            count+=nx[x][5]*ny[y][5];
            for(auto [fx,fy]:w)count-=nx[x][fx]*ny[y][fy];
       }
    }
    double continuous=2.*T*T/49/3*(23./25)*(25./169)*(81./361);
    cout<<j<<" "<<h<<" "<<count<<" "<<setprecision(12)<<count/continuous-1<<"\n";
}
}
