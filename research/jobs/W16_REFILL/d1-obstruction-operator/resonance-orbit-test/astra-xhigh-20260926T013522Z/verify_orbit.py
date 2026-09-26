"""Exact representative oracle; the result.md proof supplies universal scope."""
import sympy as S
s,t,u,c = S.symbols('s t u c')

def deg(F):
    return S.Poly(S.expand(F), t).degree()

def jac(F,G):
    return S.expand(S.diff(F,s)*S.diff(G,t)-S.diff(F,t)*S.diff(G,s))

def in_chart(F):
    H=S.expand(F.subs({s:1/u,t:u**3*c-u**2}, simultaneous=True))
    return all(term.as_powers_dict().get(u,0)>=0 for term in S.Add.make_args(H))

def Z(F,G,h,k,lam=1):
    p,q=deg(F),deg(G)
    W=S.expand(G**h-lam*F**k); w=deg(W)
    A0=S.expand(F).coeff(t,p); A1=S.expand(F).coeff(t,p-1)
    G0=W.coeff(t,w); G1=W.coeff(t,w-1)
    return S.cancel(G1/G0-S.Rational(w,p)*A1/A0)

# Full exact delta-one source control: same P,Q, power identity, and both charts.
X=s**3*t**2
P=X**2+1; Q=X**3+S.Rational(3,2)*X
W=S.expand(Q**2-P**3)
assert (deg(P),deg(Q),deg(W))==(4,6,4)
assert W == -S.Rational(3,4)*X**2-1
assert jac(P,Q)==0 and all(in_chart(F) for F in (P,Q,W))
for a,b in [(2,3),(-1,5),(S.Rational(1,2),-2)]:
    a,b=map(S.sympify,(a,b))
    lam=b**2/a**3
    Wnew=S.expand((b*Q)**2-lam*(a*P)**3)
    assert S.expand(Wnew-b**2*W)==0
    assert Z(a*P,b*Q,2,3,lam)==Z(P,Q,2,3)
    assert all(in_chart(F) for F in (a*P,b*Q,Wnew))
    # Swap and recompute the normalized residual, rather than reusing its formula.
    lam_swap=b**3/a**2
    Wswap=S.expand((b*P)**3-lam_swap*(a*Q)**2)
    assert S.expand(Wswap+b**3*W)==0
    assert Z(a*Q,b*P,3,2,lam_swap)==Z(P,Q,2,3)

mutations=[(P,Q+1,6),(P+1,Q,8),(P,Q+P,10),(P+1,Q+P,10)]
for F,G,expected in mutations:
    assert (deg(F),deg(G))==(4,6)
    assert deg(G**2-F**3)==expected>4
    assert in_chart(F) and in_chart(G)

# Sharp degree-two exception, including exact leading-coefficient cancellation.
P2=t**2+1; Q2=t**3+S.Rational(3,2)*t+1
assert (deg(P2),deg(Q2),deg(Q2**2-P2**3))==(2,3,3)
assert deg((Q2+1)**2-P2**3)==3
assert Z(P2,Q2,2,3)==-S.Rational(3,8)
assert Z(P2,Q2+1,2,3)==-S.Rational(3,16)
assert deg((Q2-1)**2-P2**3)==2

# A nontrivial equal-degree tame word must collapse to a subcritical shear.
F=t**6+t+1; G=t**15+t**2+2
U=G+2*F+1; V=3*F+2
U,V=V,5*U+V**2+1
Fout=2*U+1; Gout=3*V+4*U+5
assert (deg(Fout),deg(Gout))==(6,15)
assert S.expand(Fout-(6*F+5))==0
assert S.expand(Gout-(15*G+27*F**2+78*F+43))==0
# A second nonlinear normal-form factor forces an irreversible degree growth.
U2,V2=V,7*U+V**2+2
assert (deg(U2),deg(V2))==(15,30)

# Symbolic normalized-array oracle checks nonzero first resonance under both orders.
x,y,g0,g1,a,b=S.symbols('x y g0 g1 a b', nonzero=True)
p,q,w=6,9,5
old=g1/g0-S.Rational(w,p)*y/x
new=(b**2*g1)/(b**2*g0)-S.Rational(w,p)*(a*y)/(a*x)
assert S.cancel(new-old)==0
swapped=g1/g0-S.Rational(w,q)*S.Rational(3,2)*y/x
assert S.cancel(swapped-old)==0
print('PASS: full zero-J power/membership control; three scalings and swaps; four support-breaking shears; degree-two resonance change and cancellation; tame equality/growth; symbolic Z invariance.')
print('NON-CLAIM: these representatives do not prove the universal theorem or any nonzero-J array exists.')
