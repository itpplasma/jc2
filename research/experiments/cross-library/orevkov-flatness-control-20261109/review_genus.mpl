# Reviewer check: genus, irreducibility, and places at infinity of rho=c,
# with each place identified by its edge (initial) polynomial at E6 or E17.
with(algcurves):
for A in [[2,5,3/7],[-3,1/2,-2],[0,5,3/7],[0,0,3/7],[2,0,5],[0,-1,-1/3],[-1,1,3/7],[-4,2,-2]] do
 a2:=A[1]: a3:=A[2]: c:=A[3]:
 uu:=x^2*y-a2*x-a3: tau:=x*uu-1:
 sig:=uu^3-2*x*y*uu+y+2*a2*uu+a3*x*y-a2*a3:
 f:=expand(sig^2*tau^3-c):
 fl:=factors(f)[2]:
 printf("alpha=(%a,%a) c=%a: #factors=%a mult=%a deg=%a genus=%a\n",a2,a3,c,nops(fl),fl[1][2],degree(f,{x,y}),genus(f,x,y)):
 # E6 chart: x=1/t, y=a2 t+a3 t^2+u t^2; weight v(t)=3,v(u)=1
 g:=expand(subs({x=1/t,y=a2*t+a3*t^2+u*t^2},f)):
 terms:=[op(g)]:
 wts:=map(m->3*(ldegree(m,t))+ldegree(m,u),terms):
 wmin:=min(op(wts)):
 ini:=add(`if`(3*ldegree(m,t)+ldegree(m,u)=wmin,m,0),m in terms):
 # initial form as polynomial in s=u^3/t: substitute u=(s*t)^(1/3) symbolic via t=u^3/s
 inis:=simplify(subs(t=u^3/s,ini)):
 printf("  E6: min weight=%a, edge polynomial in s=u^3/t: %a\n",wmin,factor(inis)):
 printf("  E6: nonzero roots: %a, discriminant nonzero: %a\n", degree(numer(inis),s), evalb(discrim(numer(inis),s)<>0)):
 # E17 chart: y = x^-3/(1+z); weights v(x)=7, v(z)=6
 h:=numer(normal(subs(y=x^(-3)/(1+z),f))):
 h:=expand(h):
 hterms:=[op(h)]:
 wmin2:=min(op(map(m->7*ldegree(m,x)+6*ldegree(m,z),hterms))):
 ini2:=add(`if`(7*ldegree(m,x)+6*ldegree(m,z)=wmin2,m,0),m in hterms):
 printf("  E17: min weight=%a, edge form (x,z): %a\n",wmin2,factor(ini2)):
od:
