#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <windows.h>
typedef uint64_t u64;
static u64 now(void){LARGE_INTEGER f,c;QueryPerformanceFrequency(&f);QueryPerformanceCounter(&c);return (u64)((double)c.QuadPart*1e6/f.QuadPart);}
static u64 next(u64 x){return (x*1103515245u+12345u)&0x7FFFFFFFu;}
static double nbody(u64 steps){
 double px[5]={0,4.84143144246472090,8.34336671824457987,12.8943695621391310,15.3796971148509165},py[5]={0,-1.16032004402742839,4.12479856412430479,-15.1111514016986312,-25.9193146099879641},pz[5]={0,-0.103622044471123109,-0.403523417114321381,-0.223307578892655734,0.179258772950371181};
 double vx[5]={0,0.606326392995832,-1.01077434617879236,1.08279100644153536,0.979090732243897976},vy[5]={0,2.81198684491626016,1.82566237123041186,0.868713018169608219,0.594698998647676060},vz[5]={0,-0.0252183616598876288,0.00841576137658415351,-0.0108326374013636358,-0.0347559555040781037};
 double m[5]={39.47841760435743,0.03769367487038949,0.011286326131968767,0.0017237240570597112,0.0020336868699246304};
 for(u64 s=0;s<steps;s++){for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){double dx=px[i]-px[j],dy=py[i]-py[j],dz=pz[i]-pz[j],d2=dx*dx+dy*dy+dz*dz,mag=0.01/(d2*sqrt(d2));
  vx[i]-=dx*m[j]*mag;vy[i]-=dy*m[j]*mag;vz[i]-=dz*m[j]*mag;vx[j]+=dx*m[i]*mag;vy[j]+=dy*m[i]*mag;vz[j]+=dz*m[i]*mag;}
  for(int i=0;i<5;i++){px[i]+=0.01*vx[i];py[i]+=0.01*vy[i];pz[i]+=0.01*vz[i];}}
 return px[0]+py[1]+pz[2];}
static u64 sieve(u64 n){unsigned char*a=malloc(n+1);memset(a,1,n+1);for(u64 i=2;i*i<=n;i++)if(a[i]==1)for(u64 j=i*i;j<=n;j+=i)a[j]=0;u64 c=0;for(u64 k=2;k<=n;k++)if(a[k]==1)c++;free(a);return c;}
static double matmul(u64 n){double*a=malloc(n*n*8),*b=malloc(n*n*8),*c=calloc(n*n,8);for(u64 i=0;i<n*n;i++){a[i]=(double)(i%7);b[i]=(double)(i%11);}
 for(u64 i=0;i<n;i++)for(u64 k=0;k<n;k++){double x=a[i*n+k];for(u64 j=0;j<n;j++)c[i*n+j]+=x*b[k*n+j];}double r=c[n+1]+c[n*n-1];free(a);free(b);free(c);return r;}
static void sift(u64*a,u64 root,u64 end){while(root*2+1<end){u64 ch=root*2+1;if(ch+1<end&&a[ch]<a[ch+1])ch++;if(a[root]>=a[ch])return;u64 t=a[root];a[root]=a[ch];a[ch]=t;root=ch;}}
static u64 heapsort_(u64 n){u64*a=malloc(n*8),x=42;for(u64 i=0;i<n;i++){x=next(x);a[i]=x;}u64 s=n/2;while(s>0){s--;sift(a,s,n);}u64 e=n;while(e>1){e--;u64 t=a[0];a[0]=a[e];a[e]=t;sift(a,0,e);}u64 r=a[0]+a[n/2]+a[n-1];free(a);return r;}
typedef struct N{struct N*l,*r;}N;
static N*make(u64 d){N*n=malloc(sizeof(N));if(!d){n->l=n->r=0;}else{n->l=make(d-1);n->r=make(d-1);}return n;}
static u64 count(N*n){return 1+(n->l?count(n->l):0)+(n->r?count(n->r):0);}
static void drop(N*n){if(!n)return;drop(n->l);drop(n->r);free(n);}
static u64 trees(u64 d,u64 t){u64 c=0;while(t--){N*n=make(d);c+=count(n);drop(n);}return c;}
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(void){const char*nm[]={"nbody","sieve","matmul","heapsort","trees"};for(int k=0;k<5;k++){u64 t[7];long long r=0;for(int i=0;i<7;i++){u64 s=now();r=k==0?(long long)(nbody(2000000)*1e6):k==1?(long long)sieve(20000000):k==2?(long long)matmul(500):k==3?(long long)heapsort_(1000000):(long long)trees(18,4);t[i]=now()-s;}qsort(t,7,8,cmp);printf("%s %llu %llu %lld\n",nm[k],t[0],t[3],r);}return 0;}
