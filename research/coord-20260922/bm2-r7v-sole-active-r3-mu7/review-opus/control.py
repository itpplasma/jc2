#!/usr/bin/env python3
"""Control (fold cusp, finite non-Keller): F(z,w)=(z^3+wz,w), mu=3. Branch curve W and the
coordinate x=u+w with deg x|W=3. Exact sympy check of the r=3 place structure, then the
permutation check of step (a): at the smooth vertical tangency a=b and <a,c> is still
transitive, which is allowed only because s=2>mu/2 (MG/HS3 is the Keller input that fails).
Also (D) on non-HS classes (lemma generality) at mu<=7 with class size <=105."""
import sympy as sp, itertools, importlib.util
t,z,w,u=sp.symbols('t z w u')
disc=sp.discriminant(z**3+w*z-u,z)
par={u:-2*t**3,w:-3*t**2}
print("disc on param =",sp.simplify(disc.subs(par)))
x=(u+w).subs(par); print("x|W =",sp.expand(x),"deg",sp.degree(x,t))
crit=sp.solve(sp.diff(x,t),t); print("critical t:",crit)
for c0 in crit:
    pt=(par[u].subs(t,c0),par[w].subs(t,c0))
    grad=[sp.diff(disc,v).subs({u:pt[0],w:pt[1]}) for v in (u,w)]
    k=sp.degree(sp.factor(x-x.subs(t,c0)),t) and sp.roots(sp.Poly(x-x.subs(t,c0),t))[c0]
    print(" t=",c0,"point",pt,"x-order",k,"grad disc",grad,"(singular)" if grad==[0,0] else "(smooth)")
from sympy.combinatorics import Permutation, PermutationGroup
a=Permutation([1,0,2]); c=Permutation([0,2,1])
print("control (a): <a,c> transitive on 3:",PermutationGroup([a,c]).is_transitive(),
      " s=2 > mu/2=1.5 so MG's s<=mu/2 fails first")
spec=importlib.util.spec_from_file_location("o","oracle.py"); o=importlib.util.module_from_spec(spec); spec.loader.exec_module(o)
for mu,tp in [(5,[2]),(6,[2,2]),(6,[2,2,2]),(6,[3,3]),(7,[2,2]),(6,[4])]:
    r=o.o1(mu,tp); print("D-general",{k:r[k] for k in ('mu','type','cls','total','minU','boundD','violations')})
