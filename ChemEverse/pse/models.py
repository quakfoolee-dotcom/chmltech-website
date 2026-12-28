from math import exp,sin,cos,sqrt,log
def model(i,a,b,c):
    # Four series per row, the last is the comparison reference.
    rows=[]
    u=0
    v=0
    w=0
    x=0
    y=0
    p=1
    q=1
    r=1
    for k in range(101):
        t=k/10
        noise=sin(2.3*k)+0.5*cos(0.67*k)
        if i==1:
            x=a*(1-exp(-t/b))
            y=x+c
            u=u+0.24*(y-u)
            row=[y,u,a*(1-exp(-t/2)),x]
        if i==2:
            f=1+0.1*k
            x=a*(1-exp(-b/f))
            row=[c+min(a,a*b/f),c+a*b/(b+f),c+a*(1-exp(-0.8*b/f)),c+x]
        if i==3:
            z=0.1+k/125
            m=a+z*b+c*a
            row=[(m-a)/b,min(1,max(0,(m-a)/b)),(m-a)/(b+0.02),z]
        if i==4:
            if k==0:
                x=c
                u=c
                v=c
                w=c
            else:
                u=u+0.1*(a-b*sqrt(max(0,u)))
                v=((sqrt((0.1*b)**2+4*(v+0.1*a))-0.1*b)/2)**2
                w=w+0.1*(a-b*sqrt(c))
                for j in range(20):
                    x=x+0.005*(a-b*sqrt(x))
            row=[u,v,w,x]
        if i==5:
            if k>0:
                x=x+0.1*(a-x)/b
                y=y+0.1*(x-y)/c
                u=u+0.1*(y-u)/1.5
            row=[x,y,u,a*(1-exp(-t/(b+c+1.5)))]
        if i==6:
            row=[u,v,w,a/(1-b)]
            u=a+b*u
            v=v+c*(a+b*v-v)
            w=w+0.5*(a+b*w-w)
        if i==7:
            x=20+2*sin(t)
            y=x+a+0.6*sin(k)
            z=x+0.25*cos(k)
            row=[y,(y+z)/2,(c*c*y+b*b*z)/(b*b+c*c),x]
        if i==8:
            g=exp(-a*t)
            y=b*g+c*noise
            u=u+g*y
            v=v+g*g
            row=[y/g,u/v,u/(v+0.5),b]
        if i==9:
            x=3+0.7*sin(0.6*t)
            y=x*x+c*noise
            if k==0:
                u=a
                v=a
                p=b
                q=b
            else:
                delta=0.7*(sin(0.6*t)-sin(0.6*(t-0.1)))
                u=u+delta
                v=v+delta
                p=p+0.01
                q=q+0.01
            h=2*u
            gain=p*h/(h*h*p+c*c)
            p=p*c*c/(h*h*p+c*c)
            u=u+gain*(y-u*u)
            S=4*v*v*q+2*q*q+c*c
            K=2*v*q/S
            old=v
            v=v+K*(y-v*v-q)
            q=max(0,q-2*K*old*q)
            row=[u,v,sqrt(max(0,y)),x]
        if i==10:
            x=4
            if k>=45:
                x=4+a
            y=x+b*noise
            u=u+y
            v=0
            n=min(k+1,12)
            for j in range(n):
                z=4
                if k-j>=45:
                    z=4+a
                v=v+z+b*(sin(2.3*(k-j))+0.5*cos(0.67*(k-j)))
            row=[y,u/(k+1),max(0,(v+c*4)/(n+c)),x]
        if i==11:
            h=0.5+0.4*sin(t)
            z=h+c*noise
            x=1+a*h+b*h*h
            row=[1+a*z,1-b*0.21+(a+b)*z,1+a*z+b*z*z,x]
        if i==12:
            f=0.1+1.4*k/100
            x=a*f/(1+b*f)
            # Fit missing saturation term at f=0.5 using one biased assay.
            m=0.5*a/(1+0.5*b)+c
            d=2*(0.5*a/m-1)
            row=[a*f,2*m*f,a*f/(1+d*f),x]
        if i==13:
            x=50+3*sin(t)
            y=x+a+b*t+c*noise
            if k%20==0:
                u=y-x
            row=[y,y-a,y-u,x]
        if i==14:
            z=c*noise
            if k>=50:
                z=z+a
            u=max(0,u+z-b)
            v=max(0,v+z-0.5)
            row=[u,v,max(0,z),5]
        if i==15:
            f=0.1+k*0.049
            row=[a*log(1+f)-b*f,a*log(1+f)-b*f-c*f*f,a*log(1+f)-b*f-1.3*c*f*f,0]
        if i==16:
            # Store energy. Competing one- and two-move policies.
            if k==0:
                u=2
                v=2
                w=2
            price=1+a*(1+sin(0.35*k))
            nxt=1+a*(1+sin(0.35*(k+1)))
            best=1e9
            mv=0
            for j in range(21):
                f=j/10
                h=u+f-b
                if h>=-1e-10 and h<=4+1e-10:
                    for l in range(21):
                        g=l/10
                        m=h+g-b
                        cost=price*f+nxt*g+c*(m-2)**2
                        if m>=-1e-10 and m<=4+1e-10 and cost<best-1e-10:
                            best=cost
                            mv=f
            u=min(4,max(0,u+mv-b))
            v=v+min(2,max(0,min(4+b-v,max(b-v,b+2-v-price/(2*c)))))-b
            w=w+min(2,max(0,min(4+b-w,max(b-w,b+2-w-price/(4*c)))))-b
            v=min(4,max(0,v))
            w=min(4,max(0,w))
            row=[u,v,w,2]
        if i==17:
            x=1+a*k/100
            h=1+0.4*sin(t)
            y=x*h+c*noise
            u=b*u+h*y
            v=b*v+h*h
            w=w+h*y
            r=r+h*h
            row=[y/h,u/v,(1+w)/r,x]
        if i==18:
            x=40+a*sin(b*t)
            if k%10==0:
                u=x
                v=x+a*b*c*cos(b*t)
            age=(k%10)/10
            row=[u,v,40+a*sin(b*(t-c)),x]
        if i==19:
            x=30+2*sin(t)
            y=0
            if k>=60:
                y=a*(k-59)/41
            row=[x+y+c*noise,x+b+c*noise/2,x+0.3*y+b/2,x]
        if i==20:
            # Synthetic 1 minute records, volume-normalized rates.
            if k==0:
                x=1
                y=1
                z=0.3
                u=1
                v=1
                w=0.3
                h=1
                m=1
                d=0.3
                rate=0.08
            feed=1.8+0.3*sin(k*0.17)
            temp=1+0.2*cos(k*0.14)
            fault=0
            if k>=60:
                fault=b
            if k>0:
                x=x+0.2*(feed-x)-a*temp*x
                y=y+0.3*(x-y)
                z=z+0.25*(0.8*y-z)
                u=u+0.2*(feed-u)-0.08*temp*u
                v=v+0.3*(u-v)
                w=w+0.25*(0.8*v-w)
                h=h+0.2*(feed-h)-rate*temp*h
                m=m+0.3*(h-m)
                d=d+0.25*(0.8*m-d)
            reading=z+fault+c*noise
            if k<40:
                rate=min(0.2,max(0.01,rate+0.015*(d-reading)))
            row=[reading,w,d,z]
        rows.append(row)
    return rows
