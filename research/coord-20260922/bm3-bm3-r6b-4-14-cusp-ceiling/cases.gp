\\ Engine 2 (PARI/gp): N by deck involution, j by Puiseux inversion at infinity.
default(seriesprecision,40);
Nord(f,g)={my(s=t*sqrt(f/t^2+O(t^30)),T=serreverse(s),sig=subst(T,t,-s),d=subst(g,t,sig)-g); if(d==0,-1,valuation(d,t))};
jlev(p,q)={my(Q=subst(q,t,1/u)*u^14,Pp=subst(p,t,1/u)*u^4,v=u*(Q+O(u^30))^(-1/14),U=serreverse(v),A=subst(Pp*(Q+O(u^30))^(-4/14),u,U)); for(i=1,27,if(i%2==1&&polcoeff(A,i,u)!=0,return(i)));-1};
setrand(7); R()=(random(19)-9)/(1+random(5));
nz()=my(x=0);while(x==0,x=R());x;
{foreach([[3,13],[5,11],[3,5],[7,9],[9,9],[11,13],[13,13],[5,5]],K,
  my(b=nz(),p=t^2+b*t^4,q=t^14+sum(m=1,6,R()*t^(2*m))+sum(m=K[1],K[2],if(m%2,nz()*t^m,0)));
  print("A0 kmin=",K[1]," kmax=",K[2]," N=",Nord(p,q)," j=",jlev(p,q)," 14-kmax=",14-K[2]))};
{foreach([[3,13],[5,11],[3,3],[7,9],[11,11],[13,13]],K,
  my(p=t^4,q=t^14+t^2+sum(m=2,6,R()*t^(2*m))+sum(m=K[1],K[2],if(m%2,nz()*t^m,0)));
  print("C  kmin=",K[1]," kmax=",K[2]," N=",Nord(q,p)," j=",jlev(p,q)," 14-kmax=",14-K[2]))};
{my(p=t^3+2*t^4,q=t^2+t^5+3*t^14); print("B N=",Nord(q,p))};
quit;
