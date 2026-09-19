# Primitive maximal semigroup gaps force a two-nodal-fibre target pencil

20 September 2026. **AUTHOR-PROOF CANDIDATE; independent review required.**
Continuation of notes01--02. Actual main was synchronized through
`8cd043d16fd36d5f44071b292bcc6deb8c36f0c9`; concurrent valuation-algebra,
source-record and Euler/delta work is preserved. No independent review,
CAS execution, repository-wide gate, or full JC2 closure is claimed.

This generalizes the 2:3 argument to every coprime pair r,s>1 at its
MAXIMAL numerical-semigroup gap. It uses finite polynomial cancellations,
not the formal square-root expansion from note01.

## 1. Exact hypothesis and conclusion

Let a,b>0 be coprime, b>a, and set c=b-a. Give the ORIGINAL source
coordinates weights wt(x)=a, wt(y)=-b. Suppose

    J(P,Q)=kappa!=0,
    P_top=H^r, Q_top=beta H^s, beta!=0,
    wt(H)=D>0, gcd(r,s)=1, r,s>1.

H is assumed nonmonomial and primitive: the gcd of the multiplicities of
ALL its irreducible polynomial factors is one. This condition is NOT
inferred from gcd(r,s)=1. Put

    F=rs-r-s,                 g0=(r-1)(s-1)/2.

Assume precisely c=F D. Other gaps and proper-power H remain outside the
scope. The following are necessary for such a polynomial Keller pair:

1. An actual target polynomial W(U,V), monic of degree r in V, has
   weighted leading part V^r-beta^r U^s for target weights (r,s), and
   every other target term has weight strictly less than rs.
2. T=W(P,Q) has source weight zero and top S(t), t=x^b y^a.
3. W has EXACTLY TWO critical values. Both corresponding affine fibres
   are irreducible rational curves, each with exactly g0 ordinary nodes
   and one place at infinity. All its finite critical points are these
   2g0 nodes; no other critical points occur.
4. With H=x^alpha y^beta0 f(t), f(0)!=0, deg f>0, one has

       ell=(F beta0+1)/a=(F alpha+1)/b in Z_{>0},
       S'(t)=(kappa beta^(r-1)/D)t^(ell-1) f(t)^F.       (1.1)

   The values S(0) and every S(zeta), f(zeta)=0, belong to those two
   critical values. At least one S(zeta) differs from S(0).
5. The original source line y=0 parametrizes one of the two nodal fibres
   through its normalization with an affine-linear parameter. In
   particular deg P(x,0)=r, deg Q(x,0)=s, and

       a<=D,             b>=(r-1)(s-1)a.               (1.2)

   If H has no y monomial factor, then a=D=ell=1 and b=F+1.

These are necessary restrictions, not a construction of P,Q and not an
assertion that every JC2 survivor belongs to this maximal-gap class.

## 2. Symmetry of the two-generator semigroup

Let Sg=<r,s>. Every integer h has a unique expression h=i r+j s with
0<=j<r and i an integer. If h>=0 is not in Sg, then i<0 and

    F-h=(-i-1)r+(r-j-1)s in Sg.                         (2.1)

Conversely two nonnegative members h,F-h cannot both be in Sg, since
F is not in Sg. This proves the symmetry at the largest gap and also
shows that all integers greater than F are in Sg. No numerical search
or unproved uniform degree bound is used.

The polynomial multiplier exclusion of note01 says that an ACTUAL element
of C[P,Q] with highest part C H^F, C!=0, is impossible: its signed weight
is c, and one exact polynomial primitive on all branches of P=0 has
impossible simultaneous critical values. That proof is independent of
normalizer classification and of a chosen retained/missing endpoint.

## 3. Finite target cancellation produces W

Start with W_0=V^r-beta^r U^s. Its evaluated highest terms cancel, so
wt W_0(P,Q)<rsD. Throughout, subtract only monomials lambda U^i V^j with
j<r and ir+js<rs. Consequently W stays monic in V and

    J(P,W(P,Q))=kappa W_V(P,Q)

has exact highest degree s(r-1)D and highest term
r kappa beta^(r-1) H^(s(r-1)). No lower target term can cancel it.

Suppose the evaluated W has a positive highest weight k. The nominal
highest weight of its bracket with P is

    rD+k+c=s(r-1)D+k>s(r-1)D.

It must vanish. Thus the polynomial highest part R of W(P,Q) satisfies
J(H,R)=0. The primitive homogeneous centralizer lemma from note01 gives
k=hD, h>0, and R=lambda H^h. For completeness, the lemma follows from
D H dR=k R dH, whence R^D/H^k is constant; valuations at the irreducible
factors of primitive H force D|k and the stated power.

If h is a gap of Sg, equation (2.1) supplies nonnegative i,j with
ir+js=F-h. Then P^i Q^j W(P,Q) is a polynomial target multiplier with
highest part lambda beta^j H^F, contrary to section 2. Thus h belongs
to Sg. Choose its representation h=ir+js with 0<=j<r and subtract
lambda beta^-j U^i V^j from W. This strictly lowers the evaluated weight
without changing the leading target polynomial or its leading derivative.

There are only finitely many positive integer weights below rsD. The
process therefore terminates with wt T<=0. In fact wt T=0: a negative
weight would make wt J(P,T)<s(r-1)D, contrary to its exact value above.
The weight-zero part is a nonconstant polynomial S(t), since x^b y^a
generates the nonnegative-exponent weight-zero monomials.

Comparing leading brackets gives

    J(H,S(t))=kappa beta^(r-1) H^(F+1).

Using J(H,t)=D x^(b-1)y^(a-1)H and F D=b-a proves (1.1).
This is a finite POLYNOMIAL construction. In particular it handles the
largest gap without replacing Q/P or any negative target power by a
polynomial source function.

## 4. One place at infinity and the fixed genus of W-v

The target weights in this section are POSITIVE (r,s), unlike the signed
source weights. For every v, W-v is irreducible: a factorization would
factor its leading weighted part V^r-beta^r U^s. That binomial is
irreducible because gcd(r,s)=1; any factor with constant leading part
would itself be constant in a positive weighting.

The normalized curve W=v has one point at infinity, with pole orders
r and s for U and V. To see the branch explicitly put

    U=z^-r,  V=z^-s Z.

After multiplication by z^(rs), its initial equation is Z^r-beta^r=0,
with simple nonzero roots. Implicit power series give all r roots.
The transformations z->omega z, omega^r=1, permute them transitively
because gcd(r,s)=1. Thus they constitute one normalized branch, not r
independent points. This analysis works for EVERY finite v.

The coordinate ring C[U,V]/(W-v) has basis U^i V^j, i>=0, 0<=j<r.
Their pole orders ri+sj at the unique infinite point are all distinct.
Consequently its space of functions of pole order at most m has dimension
m+1-g0 for m sufficiently large; the number of gaps of <r,s> is g0.
For the normalization the corresponding dimension is m+1-g(v), where
g(v) is its projective genus. The quotient of these two rings is
supported on the finitely many affine singularities. It follows that

    sum_(p in W^-1(v)) delta_p = g0-g(v).                (4.1)

This also proves that a smooth generic fibre has genus g0. In particular
EVERY rational fibre has total affine delta equal to g0. No absent
singularity-at-infinity correction is being silently discarded: the
pole-order count includes the unique common infinite point explicitly.

## 5. Where the two rational fibres come from the original source

For each root zeta of f and each p in C, Newton--Puiseux gives an actual
branch of P=p with x unbounded and t tending to zeta. Every negative
weight term of T tends to zero, so T tends to S(zeta). Since W is monic
in V, the equation W(p,Q)=T bounds Q on that branch. A Puiseux limit q0
exists and W(p,q0)=S(zeta).

As p varies these limiting points are Zariski dense in the irreducible
curve W=S(zeta); hence this curve is a component of the actual nonproper
value set of (P,Q). The polynomial-parametrizability theorem of
Jelonek--Lason, arXiv:1411.5011v2, Theorem3.2, applies to this generically
finite polynomial map of the COMPLEX PLANE. Each such component is rational.
The argument does not identify it with the whole nonproper value set.

Also wt T=0 gives T(x,0)=S(0). The source line maps NONCONSTANTLY and
immersively to W=S(0), because J(P,Q) never vanishes. Its induced map of
projective normalizations is P1 to the normalization of that curve;
Riemann--Hurwitz therefore implies that W=S(0) is rational too.

Finally some S(zeta) differs from S(0). Otherwise integrating (1.1) from
zero would give a polynomial B with B(0)=B(zeta)=0 at every f-root, and
B'=t^(ell-1) f^F. Every critical point would lie over zero, forcing B to
be a monomial by derivative multiplicity counting, impossible for
nonconstant f with f(0)!=0. Thus there are at least TWO distinct rational
fibres, one compulsory from the source line and one from an escaping branch.

## 6. The finite critical-point budget is saturated

Use any monomial order refining the positive target weights (r,s).
The leading monomials of W_U,W_V are U^(s-1) and V^(r-1), respectively.
They are coprime, so these two derivatives form a Groebner basis. Thus

    dim C[U,V]/(W_U,W_V)=(r-1)(s-1)=2g0.                 (6.1)

This is the sum of the local Milnor numbers of ALL finite critical
points. It is not the generic covering degree of the Keller map.

At an isolated reduced plane curve singularity with b_p local branches,
mu_p=2 delta_p-b_p+1>=delta_p. Equality at a singular point holds exactly
for an ordinary node: indeed delta_p=sum delta(branch)+sum intersection,
so delta_p>=b_p-1, with equality for a singularity only when there are
two smooth transverse branches.

Each rational fibre costs at least g0 in (6.1), by (4.1). The two fibres
from section 5 already cost at least 2g0. Equality is forced everywhere:
there are exactly two singular fibres, each is rational with g0 ordinary
nodes, and there are no other critical points. This proves conclusion 3.

## 7. Consequences for the ACTUAL source line and marked face polynomial

The normalization of each rational nodal fibre is A1 (its projective
normalization is P1 and it has exactly one point at infinity). The map
x -> (P(x,0),Q(x,0)) lifts to a polynomial map h:A1->A1. The normalization
map of an ordinary nodal curve is immersive on both branches. Since the
original line map is immersive, h' has no zero. Hence h is affine-linear.
The pole orders from section 4 now give deg P(x,0)=r and deg Q(x,0)=s.
The weight r a of the x^r term cannot exceed wt P=rD. Thus a<=D and
b=a+F D>=(F+1)a=(r-1)(s-1)a.

If H has no y factor, (1.1) gives a ell=1, so a=ell=1. Its x-axis
restriction has degree alpha=D. Since P_top=H^r cannot be canceled by
lower source weights on that axis, deg P(x,0)=rD=r; hence D=1.

Normalize S by its additive and nonzero multiplicative constants and put

    B(t)=integral_0^t u^(ell-1) f(u)^F du.

There is a lambda!=0 with B(zeta) in {0,lambda} at every f-root, and at
least one such value is lambda. Thus the exact root-free screen remains

    deg_V rad( V Res_t(f(t),B(t)-V) )=2.                 (7.1)

The extra factor V is essential: it represents the original source line,
not an arbitrarily selected additional boundary. Degree greater than two
excludes the stated maximal-gap source face. Degree two does not construct
or certify a Keller pair.

## 8. Controls, remaining cases, and review

Two maximally nodal rational fibres are not a logical impossibility.
For example V^2-T_(2k+1)(U), with a suitably rescaled Chebyshev polynomial,
has coprime leading exponents (2,2k+1) and two rational fibres with k
ordinary nodes each. It is a TARGET pencil example, not a construction
of original source polynomials P,Q satisfying the hypotheses.

The scalar critical-value screen is also nonvacuous. For ell=1,
f=(t-1)^n, the primitive B has only one critical value, nonzero relative
to B(0)=0, and passes (7.1). This supplies scalar face data only. It does
not supply a full source, the target coefficients, a matching immersion,
all missing primes, or the constant-Jacobian identity.

Still OPEN: proper-power highest H; nonmaximal gaps c/D; nonintegral
c/D; other signed directions; and the GLOBAL polynomial realization of
the two-nodal-fibre pencil with the actual original-source face and line.
No claim here reduces unrestricted JC2 to just the maximal-gap class.

Fresh review must audit finite cancellation, the primitive centralizer,
semigroup symmetry, monic boundedness on each actual fibre branch,
irreducibility and infinity pole orders, normalization/delta accounting,
the complete Jacobian-algebra dimension, and the source-line normalization.
All are load-bearing; reviewing only the semigroup arithmetic is insufficient.

Primary background read: Jelonek--Lason arXiv:1411.5011v2, Proposition3.1
and Theorem3.2 (polynomial nonproper components); A'Campo--Portilla Cuadrado
arXiv:2503.10424v1, sections2.2 and5.3 (plane curve Milnor invariants and
Chebyshev examples); GGV arXiv:1605.09430v2, section1 (primitive/branch
method). The genus and critical-budget arguments above are written out,
not attributed as an unrestricted theorem to these sources.

https://arxiv.org/html/1411.5011v2
https://arxiv.org/html/2503.10424v1
https://arxiv.org/html/1605.09430v2
