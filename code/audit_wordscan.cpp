// Second proof of the finite range. One thread, independent of sieve.cpp.
// Scan d = 4n, 4n-1. Bit j in word w stands for n=64w+j.
// Apply Euler's criterion, and only test squarefreeness if all primes fail.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
using U=unsigned long long;
static_assert(sizeof(U)==8);
constexpr U H=40000000000ULL;
constexpr int LAST=251;
U bad=0, survivors=0, first=0, last=0, high=0, total=0;
bool fund(U d){
    U m=d;
    if(d%4==0){
        m=d/4;
        if(m%4!=1 && m%4!=2)return false;
    }else if(d%4!=3)return false;
    for(U a=2;a*a<=m;a++) if(m%(a*a)==0)return false;
    return true;
}
bool pass(int p,U d){
    if(p==2)return d%8==7;
    int z=(p-d%p)%p, a=1;
    for(int i=0;i<(p-1)/2;i++)a=a*z%p;
    return a==1;
}
struct Period {int p; std::vector<U> mask;};
void run(int sub,int e,U lo,U hi){
    // lo < d <= hi, d=4*n-sub, hence (lo+sub)/4 < n <= (hi+sub)/4
    const U start=(lo+sub)/4+1,end=(hi+sub)/4;
    total+=end-start+1;
    std::vector<Period> v;
    bool composite[LAST+1]={};
    for(int p=2;p<=LAST;p++)if(!composite[p]){
        for(int k=2*p;k<=LAST;k+=p)composite[k]=true;
        Period t{p,{}};
        for(int w=0;w<p;w++){
            U a=0;
            for(int j=0;j<64;j++){
                // offset p words gives positive d while preserving residue (including 2)
                U d=4ULL*(64*(w+p)+j)-sub;
                if(!pass(p,d))a|=1ULL<<j;
            }
            t.mask.push_back(a);
        }
        v.push_back(t);
    }
    // Prefix: individual computation handles the changing threshold directly.
    U edge=4ULL*LAST*LAST*(e==3?LAST:1);
    U n=start;
    auto check=[&](U d){
        ++survivors;
        if(!first)first=d;
        last=d;
        if(d>high)high=d;
        if(fund(d)){printf("UNRESOLVED d=%llu exponent=%d\n",d,e);++bad;}
    };
    for(;n<=end && (4*n-sub<=edge||n%64);n++){
        U d=4*n-sub;
        bool ok=false;
        for(auto &t:v){
            U p=t.p;
            if(4*p*p*(e==3?p:1)>=d)break;
            if(pass(p,d)){ok=true;break;}
        }
        if(!ok)check(d);
    }
    // After edge all listed primes satisfy 4*p^e < d.
    for(U w=n/64;n<=end && w<=end/64;w++){
        U a=~0ULL;
        if(w==end/64 && end%64!=63)a=(1ULL<<(end%64+1))-1;
        for(auto &t:v){
            a&=t.mask[w%t.p];
            if(!a)break;
        }
        while(a){
            unsigned j=__builtin_ctzll(a);
            check(4*(64*w+j)-sub);
            a&=a-1;
        }
    }
    printf("d=4n-%d e=%d (%llu,%llu] tested=%llu no_witness=%llu first=%llu last=%llu fundamental_fail=%llu\n",sub,e,lo,hi,end-start+1,survivors,first,last,bad);
    first=last=survivors=0;
}
int main(){
    for(int sub:{0,1}){
        run(sub,2,5460,1154008);
        run(sub,3,1154008,H);
    }
    printf("all candidates=%llu largest nonfundamental exception=%llu unresolved=%llu\n",total,high,bad);
    if(bad||total!=(H-5460)/2)return 1;
    puts("PASS");
}
