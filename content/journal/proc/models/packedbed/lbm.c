/* Resolved flow through a periodic cubic cell of touching spheres: D3Q19 two-relaxation-time lattice Boltzmann, halfway
   bounce-back. Independent check on the Ergun equation. args: N(cells per cell edge) lattice(1 SC,2 BCC,4 FCC) force nu maxit */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define Q 19
static const int c[Q][3]={{0,0,0},{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1},{1,1,0},{-1,-1,0},{1,-1,0},{-1,1,0},{1,0,1},{-1,0,-1},{1,0,-1},{-1,0,1},{0,1,1},{0,-1,-1},{0,1,-1},{0,-1,1}};
static const int op[Q]={0,2,1,4,3,6,5,8,7,10,9,12,11,14,13,16,15,18,17};
int main(int a,char**v){int N=atoi(v[1]),ty=atoi(v[2]);double g=atof(v[3]),nu=atof(v[4]);int mx=atoi(v[5]);long n=(long)N*N*N;
 double w[Q];for(int q=0;q<Q;q++){int s=abs(c[q][0])+abs(c[q][1])+abs(c[q][2]);w[q]=s==0?1./3:s==1?1./18:1./36;}
 double A=N,rad=ty==1?A/2:ty==2?A*sqrt(3)/4:A*sqrt(2)/4;double C[4][3]={{0,0,0},{.5,.5,.5},{0,0,0},{0,0,0}};int ns=ty;
 if(ty==4){double t[4][3]={{0,0,0},{.5,.5,0},{.5,0,.5},{0,.5,.5}};memcpy(C,t,sizeof t);}
 char*S=calloc(n,1);long nf=0;for(int z=0;z<N;z++)for(int y=0;y<N;y++)for(int x=0;x<N;x++){int in=0;for(int s=0;s<ns;s++){double d[3]={x+.5-C[s][0]*A,y+.5-C[s][1]*A,z+.5-C[s][2]*A},r=0;for(int k=0;k<3;k++){d[k]-=A*round(d[k]/A);r+=d[k]*d[k];}if(r<rad*rad)in=1;}S[(long)(z*N+y)*N+x]=in;nf+=!in;}
 float*f=malloc(n*Q*sizeof(float)),*h=malloc(n*Q*sizeof(float));for(long i=0;i<n;i++)for(int q=0;q<Q;q++)f[i*Q+q]=0; /* deviation from w */
 double tp=3*nu+.5,tm=.5+(3./16)/(tp-.5),op_=1/tp,om=1/tm,last=0,um=0;int it;
 for(it=1;it<=mx;it++){um=0;
  #pragma omp parallel for reduction(+:um) schedule(static)
  for(int z=0;z<N;z++)for(int y=0;y<N;y++)for(int x=0;x<N;x++){long i=(long)(z*N+y)*N+x;if(S[i])continue;double F[Q],r=0,u=0,vv=0,ww=0;
   for(int q=0;q<Q;q++){int X=x-c[q][0],Y=y-c[q][1],Z=z-c[q][2];X+=X<0?N:X>=N?-N:0;Y+=Y<0?N:Y>=N?-N:0;Z+=Z<0?N:Z>=N?-N:0;long j=(long)(Z*N+Y)*N+X;
    F[q]=S[j]?f[i*Q+op[q]]:f[j*Q+q];r+=F[q];u+=F[q]*c[q][0];vv+=F[q]*c[q][1];ww+=F[q]*c[q][2];}
   double R=1+r;u=(u+g/2)/R;vv/=R;ww/=R;um+=u;double uu=1.5*(u*u+vv*vv+ww*ww),E[Q],G[Q];
   for(int q=0;q<Q;q++){double cu=3*(c[q][0]*u+c[q][1]*vv+c[q][2]*ww);E[q]=w[q]*(R*(1+cu+.5*cu*cu-uu)-1);G[q]=w[q]*3*c[q][0]*g;}
   for(int q=0;q<Q;q++){int o=op[q];double fp=.5*(F[q]+F[o]),fm=.5*(F[q]-F[o]),ep=.5*(E[q]+E[o]),em=.5*(E[q]-E[o]);
    h[i*Q+q]=F[q]-op_*(fp-ep)-om*(fm-em)+(1-.5*om)*G[q];}
  }
  float*t=f;f=h;h=t;um/=n;
  if(it%200==0){if(fabs(um-last)<1e-6*fabs(um)*1.)break;last=um;}
 }
 double eps=(double)nf/n,phi=1-eps,dp=2*rad,Re=um*dp/nu;/* body force g on the fluid stands for the mean pressure gradient */
 double phit=ty*M_PI/6*pow(dp/A,3);
 printf("{\"N\":%d,\"type\":%d,\"it\":%d,\"eps_vox\":%.6f,\"phi\":%.6f,\"U\":%.6e,\"Re\":%.5g,\"fv\":%.6g,\"K\":%.5g}\n",N,ty,it,eps,phit,um,Re,g*dp*dp/(nu*um),g*dp*dp/(nu*um)/(18*phit));}
