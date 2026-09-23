\\ Fresh PARI/GP oracle (reviewer): Prop U arithmetic, control (b) series, Lemma S, Morrow and C x C*.
\\ Run: timeout 120 gp -q oracle.gp
ok(s,b)=print(if(b,"PASS ","FAIL "),s);
tmpvars=[f,u,a2,a1,a0,b3,b2,b1,b0];

\\ ---- U.1: NQ twig data, v_N-degree bounds, and the W window (single monomial attaining (p3,pN)) ----
data(h)=my(L=List());for(m1=0,h,for(m2=0,h,my(m3=h-3-7*m1-4*m2);if(m3>=0,listput(L,[m1,m2,m3]))));Vec(L);
p3of(m)=2+4*m[1]+2*m[2];
\\ W: exists (i,j)>=0 integers with 4i-19j=-2h and i-5j=-p3  <=>  j=4p3-2h>=0, i=19p3-10h>=0
Wok(h,m)=my(p3=p3of(m));(4*p3-2*h>=0)&&(19*p3-10*h>=0);
\\ direct check of the relations p2=p1+z1, p3=2p2-p1+z2, pN=4p3-p2+z3 with z=2m, p1=2
pN(m)=my(p1=2,p2=p1+2*m[1],p3=2*p2-p1+2*m[2]);[p3,4*p3-p2+2*m[3]];
okrel=1;for(h=3,40,foreach(data(h),m,my(v=pN(m));if(v[1]!=p3of(m)||v[2]!=2*h,okrel=0)));
ok("U.1 twig relations give p3=2+4m1+2m2, pN=2h for h<=40",okrel);
alive=[];for(h=19,28,my(s=select(m->Wok(h,m),data(h)));if(#s,alive=concat(alive,[h])));
print("h in 19..28 with a W-surviving datum: ",alive);
ok("U.1 W kills every datum at h=20,23,27 and no other h in 19..28",alive==[19,21,22,24,25,26,28]);
s19=select(m->Wok(19,m),data(19));print("h=19 W survivors: ",s19);
ok("U.1 h=19 survivors are (0,4,0),(1,2,1),(2,0,2), all p3=10",Set(s19)==Set([[0,4,0],[1,2,1],[2,0,2]])&&vecmax(apply(p3of,s19))==10&&vecmin(apply(p3of,s19))==10);
\\ L0 degree bounds from v_N monomiality: u^j (i=0) in P needs 19j<=2h, in Q needs 19j<=3h
dP=vector(10,k,(2*(18+k))\19);dQ=vector(10,k,(3*(18+k))\19);
print("h=19..28 max deg P(0,u): ",dP,"  max deg Q(0,u): ",dQ);
ok("U.1 deg P(0,u)<=2, deg Q(0,u)<=4 for 19<=h<=28; P reaches 3 at h=29",vecmax(dP)==2&&vecmax(dQ)==4&&(2*29)\19==3);
\\ h=19 with E3 support i>=5j-p3 at i=0: P j<=2, Q j<=3
ok("U.1 h=19 E3 at i=0: deg P0<=2, deg Q0<=3",10\5==2&&15\5==3);
\\ which h in 19..28 allow deg Q0=4 (quadratic A in step 3)
print("h with deg Q(0,u)=4 allowed by v_N alone: ",select(h->(3*h)\19>=4,[19..28]));

\\ ---- U.2: normalisation of a generic restriction (deg 2, deg<=3) to (u^2, uB(u^2)) ----
P0=a2*u^2+a1*u+a0; Q0=b3*u^3+b2*u^2+b1*u+b0;
sh=-a1/(2*a2); Pn=(subst(P0,u,u+sh)-subst(P0,u,sh))/a2;
ok("U.2 P0 -> u^2 after translation and affine x",Pn==u^2);
Qt=subst(Q0,u,u+sh); \\ split into even/odd parts: Q=A(u^2)+uB(u^2)
Qodd=(Qt-subst(Qt,u,-u))/2; Qev=(Qt+subst(Qt,u,-u))/2;
ok("U.2 even part is affine in u^2 (removed by affine y-change)",poldegree(Qev,u)<=2);
Bpol=Qodd/u; B0=subst(Bpol,u,0);
\\ immersion at u=0 of (u^2, Qodd) iff B0!=0 ; compare with the Jacobian-free quantity
ok("U.2 d/du Qodd at 0 = B(0)",subst(deriv(Qodd,u),u,0)==B0);

\\ ---- C: control (b) series ----
default(seriesprecision,25);
c=-2/3*sqrt(1+3*f+O(f^25));
ok("C0 c^2=4/9+4f/3, c(0)=-2/3",c^2==4/9+4*f/3+O(f^25)&&polcoef(c,0,f)==-2/3);
ok("C1 J_(f,u)=(3/2)c c'=1 to O(f^24)",3/2*c*deriv(c,f)==1+O(f^24));
rr=vector(8,k,abs(polcoef(c,15+k,f)/polcoef(c,16+k,f)));print("C radius ratios |c_k/c_(k+1)|, k=16..23: ",apply(x->precision(x*1.,10),rr));
\\ formal H: g(P,Q)/f with eta=-1, x1=P+2/3; H(0,u)=-(u^2-1); H has nonzero f^k-coefficients for all k checked
Pb=u^2+c; Qb=u^3+3/2*c*u; x1=Pb+2/3; gb=Qb^2-x1*(x1-1)^2;
Hb=gb/f;
ok("D4' formal H(0,u)=-(u^2-1)",polcoef(Hb,0,f)==-(u^2-1));
nz=vector(15,k,polcoef(Hb,k,f)!=0);ok("formal H is not polynomial in f: coefficients f^1..f^15 all nonzero",vecmin(nz)==1);

\\ ---- S: skeleton with random polynomial a,b,e of degree<=6 fails; formal a=c(f) solves ----
Jsk(a,b,e)=deriv(a,f)*(3*u^2+b)-2*u*(deriv(b,f)*u+deriv(e,f));
setrand(7);bad=0;
for(tr=1,200,my(m=random(6)+1,a=sum(k=0,m,(random(21)-10)/(random(5)+1)*f^k),bt=random(9)-4,b=3/2*a+bt,e=random(5),J=Jsk(a,b,e));if(poldegree(J,f)<=0&&poldegree(J,u)<=0&&J!=0,bad++));
ok("S random polynomial skeletons with b'=(3/2)a', e'=0 never give constant nonzero J (200 trials)",bad==0);
ok("S formal skeleton a=c(f)-c0... J=1 for a=c, b=(3/2)c, e=0",Jsk(c,3/2*c,0)==1+O(f^24));

\\ ---- controls: Morrow and C x C* ----
gm=u+f+f^2*u;Pm=gm^2;Qm=gm^3;Jm=deriv(Pm,f)*deriv(Qm,u)-deriv(Pm,u)*deriv(Qm,f);
ok("Morrow P=g^2,Q=g^3: J=0, restriction (u^2,u^3): eta=0",Jm==0&&subst(Pm,f,0)==u^2&&subst(Qm,f,0)==u^3);
lam=5;Pc=u^2;Qc=u^3+lam*f/u;Jc=deriv(Pc,f)*deriv(Qc,u)-deriv(Pc,u)*deriv(Qc,f);
ok("C x C*: J=-2 lam, restriction the cusp (u^2,u^3), Q not polynomial",Jc==-2*lam&&subst(Qc,f,0)==u^3&&type(subst(Qc,f,1))=="t_RFRAC");
quit;
