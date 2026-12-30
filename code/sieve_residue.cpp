// Independent of the OEIS table. All integer arithmetic, 1 thread.
// First check all fundamental d through 4*199^3; then forget squarefreeness
// and prove the stronger existence of a splitting prime <=199 up to 4*10^10.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using u64 = std::uint64_t;
using std::vector;
constexpr int P=199, cut=4*P*P*P;
constexpr u64 hi=40000000000ULL;
bool sp[200][200];
vector<int> primes;
void require(bool ok,const char* tag,u64 d=0){
    if(!ok){printf("FAIL %s %llu\n",tag,(unsigned long long)d);std::exit(1);}
}
int least(u64 d, int after=0){
    for(int p:primes) if(p>after && (p==2?d%8==7:sp[p][d%p])) return p;
    return 0;
}
int main(){
    for(int p=2;p<=P;p++){
        bool prime=true;
        for(int j=2;j*j<=p;j++) if(p%j==0) prime=false;
        if(!prime)continue;
        primes.push_back(p);
        for(int a=1;a<p;a++) sp[p][p-a*a%p]=true;
    }
    require(primes.size()==46,"prime table");
    vector<bool> sf(cut+1,true);
    for(int a=2;a*a<=cut;a++)
        for(int m=a*a;m<=cut;m+=a*a)sf[m]=false;
    int nf=0,n2=0,n3=0,last2=0,last3=0,b2=0,b3=0,mx=0,at=0;
    for(int d=1;d<=cut;d++){
        bool fund=(d%4==3&&sf[d])||((d%16==4||d%16==8)&&sf[d/4]);
        if(!fund)continue;
        ++nf;
        int p=least(d);
        require(p!=0,"unresolved small",d);
        if(p>mx){mx=p;at=d;}
        if(d<=4*p*p){++n2;last2=d;b2=p;require(d<=5460,"square",d);}
        if(d<=4*p*p*p){
            if(4*p*p<d && d<4*p*p*p)++n3;
            last3=d;b3=p;require(d<=1154008,"cube",d);
        }
    }
    printf("small [1,%d] fundamental=%d max_b=%d first_at=%d\n",cut,nf,mx,at);
    printf("4*b^2>=d count=%d last=(%d,%d) 4*b^3>=d last=(%d,%d) A330162 count=%d\n",n2,last2,b2,last3,b3,n3);
    // If d is fundamental and 2 does not split then d mod 16 is 3,4,8 or 11.
    // Lift each surviving residue through successive odd prime moduli.
    vector<u64> r={3,4,8,11};
    u64 M=16;
    for(int p:primes){
        if(p==2||p>23)continue;
        vector<u64> s;
        s.reserve(r.size()*((p+1)/2));
        for(int j=0;j<p;j++)for(u64 t:r)if(!sp[p][(t+j*M)%p])s.push_back(t+j*M);
        require(s.size()==r.size()*((p+1)/2),"CRT volume",p);
        M*=p; r.swap(s);
    }
    printf("CRT modulus=%llu residues=%zu\n",(unsigned long long)M,r.size());
    u64 checked=0,which=0,sum=0; int worst=0;
    for(u64 a=0;a<=hi;a+=M)for(u64 t:r){
        u64 d=a+t;
        if(d<=cut||d>hi)continue;
        ++checked;
        int p=least(d,23);
        require(p!=0,"unresolved large",d);
        if(p>worst){worst=p;which=d;}
        sum+=p;
    }
    printf("large (%d,%llu] after CRT=%llu split_prime_sum=%llu max_b=%d first_at=%llu\n",cut,(unsigned long long)hi,(unsigned long long)checked,(unsigned long long)sum,worst,(unsigned long long)which);
    printf("PASS no counterexamples; 4*46^6=%llu\n",4ULL*46*46*46*46*46*46);
}
