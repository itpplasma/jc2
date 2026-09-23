\\ Independent PARI row reduction (Case A) + N=23 oracle at 336b^2+152b+29=0.
default(seriesprecision,40);
Nord(f,g)={my(s=t*sqrt(f/t^2+O(t^34)),T=serreverse(s),sig=subst(T,t,-s),d=subst(g,t,sig)-g); if(d==0,-1,valuation(d,t))};
rows(bb)={my(p=t^2+t^3+bb*t^4,M=matrix(5,3),H,L=[17,19,21,23,25]);
 for(c=1,3, H=p^(c+3); H-= polcoeff(H,15,t)/7*p^7; for(k=8,12,H-=polcoeff(H,2*k,t)*p^k);
   for(r=1,5,M[r,c]=polcoeff(H,L[r],t))); M};
M=rows(b); d3=factor(matdet(M[1..3,]));  print("det(17,19,21) = ",d3);
g=0; forsubset([5,3],S, g=gcd(g,matdet(vecextract(M,Vec(S),[1,2,3])))); print("gcd 3x3 minors rows17..25 = ",factor(g));
B=Mod(w,336*w^2+152*w+29); MB=rows(B); K=matker(vecextract(MB,[1,2,3],[1,2,3])); print("ker dim = ",#K);
h=K[,1]; p=t^2+t^3+B*t^4; H=sum(c=1,3,h[c]*p^(c+3)); H-=polcoeff(H,15,t)/7*p^7;
q=sum(m=0,14,polcoeff(H,m,t)*t^m); print("c14 != 0: ",polcoeff(q,14,t)!=0);
print("N via involution = ",Nord(p,q));
quit;
