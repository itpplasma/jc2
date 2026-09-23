# Behavioral check of S1/S3/G3/L3 conclusions on the fold-cusp control W(z,w)=(z^3+wz,w).
# Independent of the author oracles: exact sympy for degrees/branch, numeric path lifting for the meridian.
import sympy as sp, cmath
z,w,u,v,t=sp.symbols('z w u v t')
U=z**3+w*z; V=w
J=sp.Matrix([[U.diff(z),U.diff(w)],[V.diff(z),V.diff(w)]]).det()
Z=sp.solve(J,w)[0]                      # ramification (missing) curve Z: w=-3z^2
phi=(sp.expand(U.subs(w,Z)),sp.expand(V.subs(w,Z)))  # Z^nu=A^1 -> S
print("Z:", "w =",Z, " phi(t)=",[p.subs(z,t) for p in phi])
disc=sp.factor(sp.discriminant(z**3+v*z-u,z)); print("branch curve:",disc)
# nu = degree of A^1 -> S^nu: phi is injective iff z -> (u,v) separates points
a,b=sp.symbols('a b')
sol=sp.solve([phi[0].subs(z,a)-phi[0].subs(z,b),phi[1].subs(z,a)-phi[1].subs(z,b)],[a,b],dict=True)
print("phi(a)=phi(b) solutions:",sol)
# branch singular at 0: gradient of disc vanishes
g=[sp.diff(disc,s).subs({u:0,v:0}) for s in (u,v)]; print("grad disc at 0:",g,"(singular iff both 0)")
# local degree at x0=(0,0): fibre over (0,0) is z^3=0, one point of multiplicity 3
print("fibre over 0:",sp.roots(sp.Poly(z**3,z)),"-> d_x0=3")
# generic point of S: z0=1 -> (u,v)=(-2,-3); fibre multiplicities
p=sp.Poly(z**3-3*z+2,z); print("fibre over (-2,-3):",sp.roots(p),"-> m=2 on Z, 1 source sheet")
# meridian: loop u=-2+r e^{i th}, v=-3 fixed, track the 3 roots
import numpy as np
r=0.05; N=4000
roots=list(np.roots([1,0,-3,2+r]))
start=roots[:]
for k in range(1,N+1):
    th=2*np.pi*k/N; c=-2+r*cmath.exp(1j*th)
    new=list(np.roots([1,0,-3,-c]))
    import itertools
    best=min(itertools.permutations(new),key=lambda P:sum(abs(P[i]-roots[i]) for i in range(3)))
    roots=list(best)
import itertools
perm=list(min(itertools.permutations(range(3)),key=lambda P:sum(abs(start[P[i]]-roots[i]) for i in range(3))))
print("meridian permutation of sheets:",perm," (expect one 2-cycle, one fixed)")
fixed=[i for i in range(3) if perm[i]==i]
print("ALL OK" if len(fixed)==1 and sorted(perm)==[0,1,2] and len(sol)==2 else "CHECK")
