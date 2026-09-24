# Marked shears, support inflation, and an exact partial normal form

24 September 2026. AUTHOR-PROOF; independent review pending. No authoritative node is promoted.

Mathematical inputs read at 22ab5f66124dcb48d133a94acf256a33e9284522; refreshed through 0993a6938316401812e1a04fd3f74966e276080c (workflow-only change). This is an elementary source-coordinate theorem, not a JC2 exclusion or a claim of literature novelty.

## 1. Whole-J symmetry in the literal marked chart

For h in C[y], phi_h(x,y)=(x+h(y),y) is a polynomial automorphism of determinant one. For a polynomial Keller pair F=(P,Q), change BOTH outputs to F_h=F composed with phi_h. Its Jacobian remains the same nonzero constant. Generic field degree, injectivity and the target nonproperness set are preserved, and the full finite normalizers are naturally isomorphic over the target. Valuations of a fixed source expression such as xy need not be preserved at every missing prime.

Use the literal first-free chart from research/autonomous-20260923/row8c-multichart-support-low/proof.md:

    m>=2, c!=0,
    t=xy, B=x^(m+1)y^m,
    x=B/t^m, y=t^(m+1)/B,
    E: B=c+t*s,
    M: s=ell+t*w.

For h=y^N, set L=(m+1)N+m and epsilon=t^L/B^(N+1). Direct substitution gives

    t'=t(1+epsilon), B'=B(1+epsilon)^(m+1),
    s'=(B'-c)/t'=s+O(t^(L-1)),
    w'=(s'-ell)/t'=w+O(t^(L-2)).

B is a unit at the specified centre. The inverse is the opposite polynomial shear. Thus divisorial orders and residue coordinates on these literal charts are preserved, and any prescribed finite marked boundary jet can be preserved by increasing N. Laurent functions with a fixed pole require the corresponding finite allowance in the jet cutoff.

For example,

    s'-s = [B((1+epsilon)^(m+1)-1)-t*s*epsilon]/[t(1+epsilon)].

The w equation follows after substituting s=ell+t*w. The same order estimates hold uniformly for every h in y^N0 C[y], with L at least (m+1)N0+m, regardless of its maximum degree.

Scope: this proves preservation of the displayed local source charts and specified finite data. It does not preserve an unverified global NQ/TD/T identification, minimal-degree condition, chosen pencil or unrelated Q54 peripheral marking. Such extra predicates must be transported and checked separately.

## 2. Exact support inflation

Use the current capacity packet's definitions:

    n_plus(P)=max({0} union {i-j : p_ij!=0}),
    n_minus(P)=min({0} union {i-j : p_ij!=0}),
    W(P)=n_plus(P)-n_minus(P),
    A(P)=deg P(x,0)+deg P(0,y), C(P)=W(P)-A(P).

Constant and zero axis restrictions have degree zero here. Write P=sum_(i=0)^d p_i(y)x^i, d>0, and r=deg p_d. For all sufficiently large N, putting P_N=P(x+y^N,y) and D_N=Nd+r gives

    n_plus(P_N)=n_plus(P), n_minus(P_N)=-D_N,
    deg P_N(0,y)=D_N, deg P_N(x,0)=deg P(x,0),
    W(P_N)=n_plus(P)+D_N,
    C(P_N)=n_plus(P)-deg P(x,0).

Proof: the expansion of x^i y^j has terms x^k y^(N(i-k)+j) of weight (i-j)-(N+1)(i-k). Only unshifted terms can achieve the original maximum. For N greater than all coefficient y-degrees, the highest pure-y term comes uniquely from p_d(y)y^(Nd); all x-containing terms have larger weight. The remaining formulas follow by restricting to the axes.

Width is therefore unbounded along a full-J-preserving source-automorphism orbit, even while the specified finite marked data is retained. Capacity is eventually constant in N, not necessarily equal to its original value.

Logical boundary: no noninvertible Keller seed has been constructed. This is a conditional symmetry theorem, NOT a full-premise counterexample to the row-8c source class. If that class is empty, a proposed universal bound may hold vacuously. In fact an upper bound valid on every member of a nonempty shear-stable class would itself exclude that class by this argument. The concrete warning is that a finite representative cannot supply the bound and raw width is not an intrinsic complexity measure.

## 3. Constructive normal form for a marked subgroup

Fix N0>=1 and allow only h in y^N0 C[y]. Write

    P=a_d(y)x^d+a_(d-1)(y)x^(d-1)+..., d>=1.

Divide in C[y]:

    a_(d-1)=d*a_d*q+r, deg r<deg a_d,
    q=q_low+q_high, deg q_low<N0, q_high in y^N0 C[y].

When a_d is constant the remainder is zero. Precompose BOTH outputs with x -> x-q_high(y). The leading x-coefficient is unchanged and the next becomes d*a_d*q_low+r. Hence the Euclidean quotient of the subleading coefficient by d*a_d has no terms of degree >=N0.

This representative is unique in the chosen pair orbit: an allowed shear h changes the quotient q to q+h and leaves the remainder fixed. Its normalizing shear is consequently the previous normalizing shear minus h; composition produces the same normalized pair. No division by a nonunit is used as a source-coordinate substitution: q_high itself is polynomial.

Choose N0 large enough using Section 1 to protect the required boundary jets. This is a normal form for ONE subgroup, not the full automorphism group. It does not bound the remaining coefficients, solve composite-gcd descent, or prove that iterated alternating normalizations terminate.

## 4. Consequence for the current support task

The reviewed global polar inequality and its conditional finite-width consumer remain intact. Before requesting a bound on an unknown completed polynomial, distinguish removable shear tails from essential tails. A proposed continuation must supply either a well-founded polynomial reduction or a genuinely new global obstruction after normalization. Neither is claimed here.

Even exclusion of negative-xy ramified primes would leave the positive-capacity and coincident-image alternatives in the current packet. No row-8c or JC2 parent is closed.

Pinned repository inputs:
- research/autonomous-20260923/row8c-multichart-support-low/proof.md
- research/coord-20260924/row8c-global-active-support/proof.md
- research/coord-20260924/row8c-global-polar/proof.md

## 5. Compact exact replay

The following SymPy script tests the width formula, an actual full-J automorphism, and uniqueness of the partial normal form. These finite tests are not the proof of the all-degree statements and are not an independent review. Extended local regressions also tested the toric E/M identities.

```python
import sympy as s
x,y=s.symbols('x y')
def sh(p,h):
    return s.expand(p.subs(x,x+h))
def J(p,q):
    return s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))
def norm(p,n0):
    p=s.Poly(p,x); d=p.degree()
    assert d>=1 and n0>=1
    q,r=s.div(s.Poly(p.nth(d-1),y),s.Poly(d*p.nth(d),y))
    h=-sum(c*y**j for (j,),c in q.terms() if j>=n0)
    return sh(p.as_expr(),h)
def ends(p):
    a=[0]+[i-j for (i,j),c in s.Poly(p,x,y).terms() if c]
    return min(a),max(a)
p=y+(x+y**2)**3; q=x+y**2
assert J(p,q)==-1
for N in (10,12,15):
    pn=sh(p,y**N); qn=sh(q,y**N)
    lo,hi=ends(pn)
    assert J(pn,qn)==-1
    assert (lo,hi)==(-3*N,3)
    assert s.degree(pn.subs(x,0),y)==3*N
for n0 in (1,3,6):
    h=y**n0+2*y**(n0+2)
    assert s.expand(norm(sh(p,h),n0)-norm(p,n0))==0
print('PASS: finite exact replay; no JC2 or review claim')
```
