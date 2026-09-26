\\ Independent oracle: node x-values of h_sym from disc_Y of the implicit equation (PARI, no R~).
default(realprecision,60);
for(r=3,8,{
  my(p=t^r-r*t, P1=t^(r+1)/(r+1)-r*t^2/2, F, D, fa, cusp, node, out=[]);
  F=polresultant(p-X, t*p-P1-Y, t);
  D=poldisc(F,Y);
  fa=factor(D);
  cusp=X^(r-1)-(1-r)^(r-1);
  node=1; ex=[];
  for(i=1,#fa~, my(f=fa[i,1],e=fa[i,2]); ex=concat(ex,[[poldegree(f),e]]);
     if(poldegree(gcd(f,cusp))==0, node*=f^(e\2); if(e%2, print("r=",r," odd exponent non-cusp factor deg ",poldegree(f)))));
  \\ node polynomial: squarefree part with multiplicity e/2
  my(nd=poldegree(node), N=(r-1)*(r+1-3)/2, gc=poldegree(gcd(node,cusp)));
  \\ roots of node (with multiplicity) and ray test
  my(rts=polroots(node), onray=[], atzero=0, nonrealpow=0);
  for(j=1,#rts, my(x=rts[j], z=x^(r-1));
     if(abs(x)<1e-20, atzero++; next);
     if(abs(imag(z))>1e-15*abs(z), nonrealpow++);
     for(k=0,r-2, my(w=x/exp(2*Pi*I*k/(r-1))); if(abs(imag(w))<1e-25 && real(w)>1-r && real(w)<0, onray=concat(onray,[[k,real(w)]]))));
  print("r=",r," factors(deg,exp)=",ex," nodeDeg=",nd," expectedN=",N," nodes_at_x0=",atzero," nonreal x^(r-1)=",nonrealpow," gcd(node,cusp)deg=",gc);
  print("   on rays (k,x/zeta^k): ", apply(v->[v[1],precision(v[2],10)],onray));
});
quit;
