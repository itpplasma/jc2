import sympy as s, itertools
r,w,v=s.symbols('r w v')
a,b,d,e,f,g,h=s.symbols('a b d e f g h')
def wtop(P,aw,bw):
    parts={}
    for t in s.Add.make_args(s.expand(P)):
        pd=t.as_powers_dict(); k=aw*pd.get(r,0)+bw*pd.get(w,0); parts[k]=parts.get(k,0)+t
    top=max(parts); return top, s.expand(parts[top])
def face_poly(top,aw,bw):
    sv=s.Symbol('sv'); return s.expand(top.subs({r:sv**aw, w:sv**bw*v})).subs(sv,1)
# L-H shifted normalization at m=2
A=-r*w**3+(a*r-1)*w**2+(b*r**2+d*r+a)*w+e*r**3+f*r**2+g*r+h
print("=== m=2 root A (L-H shifted coordinates): weighted faces of A")
for aw,bw in [(1,0),(0,1),(1,1),(1,2),(2,1),(1,3),(3,1),(2,3),(3,2),(1,4),(4,1)]:
    D,top=wtop(A,aw,bw); M=face_poly(top,aw,bw)
    disc = s.discriminant(s.Poly(M,v)) if s.degree(M,v)>=2 else None
    print(f"  ({aw},{bw}): D={D}, M(v)={s.factor(M)}, deg={s.degree(M,v)}, squarefree={'n/a' if disc is None else (s.simplify(disc)!=0)}")
# m=3 tail mechanism test at a weight with squarefree cubic face: generic A with symbolic cubic face, remainder digit
print("=== m=3 mechanism: tail leading term at a weight where A's face M is a generic cubic")
m0,m1,m2=s.symbols('m0 m1 m2'); V0,V1,V2,V3,V4,V5=s.symbols('V0:6')
Ag=-w**3+m2*w**2+m1*w+m0          # face cubic M(v) with generic coefficients (weight-homogeneous piece, s=1)
n=4; k=2                          # n=4: first non-polynomial binomial term k=2: B'^2/A^2 (3k-n=2)
Vg=sum(s.Symbol(f'V{i}')*w**i for i in range(6))   # digit V of degree<=5 in v
term = s.binomial(s.Rational(n,3),k)*Vg**k/Ag**(3*k-n)
# negative part in w of term: polynomial division
num,den=s.fraction(s.together(term)); q,rem=s.div(s.Poly(s.expand(num),w),s.Poly(s.expand(den),w))
R=rem.as_expr(); Mden=den
print("  remainder degree in v:", s.degree(R,w), " (tail leading part = R/M^2 up to weight factor)")
# Lemma T analogue: the top-weight Jacobian of F_top=A^3 (+...) with the tail leading term; test vanishing iff M | V
Ftop=Ag**3
tail=R/Ag**2
Jt=s.simplify(s.diff(Ftop,r)*0)  # r-dependence enters through the weight factor s^..: emulate with the Euler operator: J = D*M*R' - kL*M'*R type; we test the core identity instead:
core = s.expand(3*Ag*s.diff(R,w) - 2*s.diff(Ag,w)*R)   # analogue of D M R' - k L M' R with D:L ratio 3:2 for m=3,k=2 (illustrative)
print("  core expression zero for generic V?", s.simplify(core)==0)
# check: if M | V then R=0 (tail vanishes)
Vdiv = s.expand(Ag*(V2*w**2+V1*w+V0))
term2=s.binomial(s.Rational(n,3),k)*Vdiv**k/Ag**2
num2,den2=s.fraction(s.together(term2)); q2,rem2=s.div(s.Poly(s.expand(num2),w),s.Poly(s.expand(den2),w))
print("  with M | V: remainder =", rem2.as_expr())
