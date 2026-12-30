function model(n,v,i=0,state=0){
const {sqrt,exp,abs,min,max,round,sin,PI,log10}=Math,[a,b,c,d,e,f,g]=v;
let y,h,k,m,q,t,z,j,l,r,x,p,w,u;
switch(n){
case 1:return [d*a*a,b*c,12-b*c]
case 2:return [a,b-a,3-c-d-e]
case 3:return [a*b+c+d*e,a,2*e]
case 4:y=4.18*a*b;u=y*Math.hypot(e/100,c*sqrt(2*(1-d))/a);return [y,u,2*u]
case 5:return [20+c*sin(2*PI*a*i/b+d*PI/180),abs(a-round(a/b)*b),b/2]
case 6:u=d/sqrt(c);return [a+b,u,b/u]
case 7:y=d+b*a;return [y+c*a*a,y,c*a*a]
case 8:y=65+6*a+3*b;return [y+c*a*b+d*(a*a+b*b),y,c*a*b]
case 9:m=b/1000;q=4*a/60000/(PI*m*m);r=998*q*m/.001;j=min(1,max(0,(r-2300)/1700));k=(1-j)*64/r+j/(-1.8*log10((d/b/3.7)**1.11+6.9/r))**2;return [k*c/m*499*q*q,r,k]
case 10:k=[0,.98,.61,0][c];q=c===3?a*2.2:k*PI*(.025*b)**2/4*sqrt(2*a/(1-b**4))*60000;return [q,q*d/60,k]
case 11:r=b/3000;return [24*r*r-.003*a*a,100*(.78-.00024*(a/r-38)**2),c+d*a*a]
case 12:m=b/1000;y=d*(150*.000018*(1-c)**2*a/m**2+1.75*1.2*(1-c)*a*a/m)/c**3;w=(2500-1.2)*9.81*(1-c)*d;return [min(y,w),w,y]
case 13:y=a*(b/1000/c+d);return [y,a*b/1000/y,a*d]
case 14:j=.023*a**.8*b**.4;h=j*600/c;return [d/h,j,h]
case 15:{
let C=4.18*c,D=4.18*d,M=min(C,D),R=M/max(C,D),N=g/M,Z=exp(-N*(1-R)),E=e?(R===1?N/(1+N):(1-Z)/(1-R*Z)):(1-exp(-N*(1+R)))/(1+R);
q=E*M*(a-b);k=(1-f/100)*q;return [k,q,200*abs(q-k)/(q+k),a-q/C,b+k/D,b+q/D]}
case 16:l=c*.001;t=3600000*l/b;return [20+60*exp(-a/t),b*l/d,t]
case 17:k=.12*b*d/c;y=5*(1-exp(-a*k));return [y,10-y,k]
case 18:k=.02*(b/300)**1.2*sqrt(c/4);z=(d-1)*exp(-k*a);return [d-z,k,z]
case 19:z=a*b/(1+(b-1)*a);return [d+c*(z-d),z,(e*a+.95)/(e+1)]
case 20:k=.03*exp(1000*e/8.314*(1/300-1/b));y=d===1?c*exp(-k*a):c/(1+k*c*a);return [y,k,100*(1-y/c)]
case 21:l=c/b;y=l**c*a**(c-1)*exp(-l*a)/[1,1,2,6,24,120][c-1];return [(1-d)*y+2*d*exp(-2*a),y,(1-d)*b+.5*d]
case 22:t=max(0,a-e);h=d*(3+sqrt(5))/2;k=3*d-h;return [b*c*(1-(h*exp(-t/h)-k*exp(-t/k))/(h-k)),b*c*(1-exp(-t/(3*d))),b*c]
case 23:z=d*d+2*e*e;return [-c,sqrt(z),c*d*d/z,a,a*b+c,a*(1-b)]
case 24:m=a/2400*sqrt(18/(100+350*e));h=350*e*m*m;u=(d===1?.6:.85)*(state===1&&d===1?.66:1);q=4.18*m*u*(b-c)/(u+4.18*m);return [q,m*(state===2?1.12:1),h,m,b-q/(4.18*m),c+q/(4.18*m)]
}}
function random(seed){let z=seed>>>0;return ()=>((z=(Math.imul(z,1664525)+1013904223)>>>0)+.5)/4294967296}
function normal(r){return Math.sqrt(-2*Math.log(r()))*Math.cos(2*Math.PI*r())}
if(typeof module!=='undefined')module.exports={model,random,normal};
