#!/usr/bin/env python3
"""Write aux45_solve.sing from aux45_conds.txt (integer polys: minors, A, B)."""
L=open('aux45_conds.txt').read().split('\n')
s='''LIB "primdec.lib";
ring r=0,(a,b,c),dp; short=0;
ideal M=%s;
ideal A=%s;
ideal B=%s;
poly nd=c*(1+a+b+c);
def S0=sat(M,nd); ideal J; if(typeof(S0)=="list"){J=S0[1];} else {J=S0;} "typeof sat:"; typeof(S0);
J=std(J); "dim J:"; dim(J); "vdim J:"; vdim(J);
ideal Ec=eliminate(J,a*b); "univariate in c:"; factorize(Ec[1]);
ideal Ea=eliminate(J,b*c); "univariate in a:"; factorize(Ea[1]);
write(":w aux45_surface.txt",string(J));
quit;
'''%(L[0],L[1],L[2])
open('aux45_solve.sing','w').write(s)
