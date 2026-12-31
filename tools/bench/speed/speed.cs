using System;using System.Collections.Generic;using System.Diagnostics;using System.Text;
static class P{
static ulong Next(ulong x){return (x*1103515245UL+12345UL)&0x7FFFFFFFUL;}
static double nbody(ulong steps){
 double[] px={0,4.84143144246472090,8.34336671824457987,12.8943695621391310,15.3796971148509165},py={0,-1.16032004402742839,4.12479856412430479,-15.1111514016986312,-25.9193146099879641},pz={0,-0.103622044471123109,-0.403523417114321381,-0.223307578892655734,0.179258772950371181};
 double[] vx={0,0.606326392995832,-1.01077434617879236,1.08279100644153536,0.979090732243897976},vy={0,2.81198684491626016,1.82566237123041186,0.868713018169608219,0.594698998647676060},vz={0,-0.0252183616598876288,0.00841576137658415351,-0.0108326374013636358,-0.0347559555040781037};
 double[] m={39.47841760435743,0.03769367487038949,0.011286326131968767,0.0017237240570597112,0.0020336868699246304};
 for(ulong s=0;s<steps;s++){for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){double dx=px[i]-px[j],dy=py[i]-py[j],dz=pz[i]-pz[j],d2=dx*dx+dy*dy+dz*dz,mag=0.01/(d2*Math.Sqrt(d2));
  vx[i]-=dx*m[j]*mag;vy[i]-=dy*m[j]*mag;vz[i]-=dz*m[j]*mag;vx[j]+=dx*m[i]*mag;vy[j]+=dy*m[i]*mag;vz[j]+=dz*m[i]*mag;}
  for(int i=0;i<5;i++){px[i]+=0.01*vx[i];py[i]+=0.01*vy[i];pz[i]+=0.01*vz[i];}}
 return px[0]+py[1]+pz[2];}

static long Sieve(int n){var a=new byte[n+1];for(int i=0;i<a.Length;i++)a[i]=1;for(int i=2;(long)i*i<=n;i++)if(a[i]==1)for(int j=i*i;j<=n;j+=i)a[j]=0;long c=0;for(int k=2;k<a.Length;k++)if(a[k]==1)c++;return c;}
static double Matmul(int n){var a=new double[n*n];var b=new double[n*n];var c=new double[n*n];for(int i=0;i<n*n;i++){a[i]=i%7;b[i]=i%11;}
for(int i=0;i<n;i++)for(int k=0;k<n;k++){double x=a[i*n+k];for(int j=0;j<n;j++)c[i*n+j]+=x*b[k*n+j];}return c[n+1]+c[n*n-1];}
static void Sift(ulong[] a,int root,int end){while(root*2+1<end){int ch=root*2+1;if(ch+1<end&&a[ch]<a[ch+1])ch++;if(a[root]>=a[ch])return;ulong t=a[root];a[root]=a[ch];a[ch]=t;root=ch;}}
static long Heapsort(int n){var l=new List<ulong>(n);ulong x=42;for(int i=0;i<n;i++){x=Next(x);l.Add(x);}var a=l.ToArray();int s=n/2;while(s>0){s--;Sift(a,s,n);}int e=n;while(e>1){e--;ulong t=a[0];a[0]=a[e];a[e]=t;Sift(a,0,e);}return (long)(a[0]+a[n/2]+a[n-1]);}
sealed class N{public N l,r;}
static N Make(int d){var n=new N();if(d>0){n.l=Make(d-1);n.r=Make(d-1);}return n;}
static long Count(N n){return 1+(n.l!=null?Count(n.l):0)+(n.r!=null?Count(n.r):0);}
static long Trees(int d,int t){long c=0;while(t-->0)c+=Count(Make(d));return c;}
static long Mapping(int n){var m=new Dictionary<ulong,ulong>();ulong x=7;for(int i=0;i<n;i++){x=Next(x);m[x]=(ulong)i;}long c=0;x=7;for(int i=0;i<n*2;i++){x=Next(x);if(m.ContainsKey(x))c++;}return c+m.Count;}
static long Words(int n){var b=new StringBuilder();ulong x=3;for(int i=0;i<n;i++){x=Next(x);b.Append('w').Append((x>>8)%5000).Append(' ');}var m=new Dictionary<string,ulong>();foreach(var w in b.ToString().Split(' ')){if(w.Length==0)continue;ulong c;m.TryGetValue(w,out c);m[w]=c+1;}return m.Count*1000000L+(long)m["w17"];}
static void Main(){var nm=new[]{"nbody","sieve","matmul","heapsort","trees","map","words"};for(int k=0;k<7;k++){var t=new long[7];long r=0;for(int i=0;i<7;i++){var s=Stopwatch.StartNew();r=k==0?(long)(nbody(2000000)*1e6):k==1?Sieve(20000000):k==2?(long)Matmul(500):k==3?Heapsort(1000000):k==4?Trees(18,4):k==5?Mapping(1000000):Words(1000000);t[i]=s.ElapsedTicks*1000000/Stopwatch.Frequency;}Array.Sort(t);Console.WriteLine(nm[k]+" "+t[0]+" "+t[3]+" "+r);}}}
