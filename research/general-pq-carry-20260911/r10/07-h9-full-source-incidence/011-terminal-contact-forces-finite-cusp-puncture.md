# Terminal positive contact forces a finite cusp puncture

2026-09-16. Evidence: AUTHOR PROOF relative to the explicitly reconstructed
global-defect normalization theorem R10-01 016 and its contact branches in
017; independent review pending. Decision: INVENT NEW PATH inside fallback D.
This eliminates the many-trivial-sheet alternative of R10-01 017 using the
ORIGINAL source coordinate y, but does not yet exclude the remaining finite
puncture. Universal positive-contact emptiness remains OPEN after this note.

Main was refreshed at `2eee20e8262c66033c8242ba76061f175d71436d` and the
latest relevant sibling tips were inspected before this chunk. R10-01 has
advanced to `241e872b375179d4877b16743d2f0f7cd2b9c39d`; R10-03 to
`2cc0e5a0c9a15337505cf1fc390b3c65cc76212e`; R10-05 to
`8bc1e5d294c2a5d99c8fbdee27087d495df1e282`; R10-09 to
`c99cc4ad3364f804f29527cbff4f745af27f7893`; R10-11 to
`832c69c44016b8dd9f7c87c61f93cd26e6827d24`. Their author results are leads
unless reconstructed below. The independently reviewed radial theorem is
summarized in R10-03 007; no positive-contact exclusion is imported from it.

## 1. Reconstructed global defect normalization input

Let P,Q in C[x,y] satisfy J(P,Q)=kappa in C^*. Fix the coprime contact
integers 1<m<n and the nonzero scalar Lambda carried by the actual common
face chain. Choose mu with mu^m=Lambda and put

    Delta=Q^m-Lambda*P^n.

Introduce the SAME global normalization curve

    X_all=Spec C[x,y,s]/(P-s^m, Q-mu*s^n).              (1)

Projection pi:X_all->A^1_s is etale: it is the base change of the etale
Keller map (P,Q):A^2->A^2 along the cusp normalization
s |-> (s^m,mu*s^n). The forgetful finite map from (1) to Delta=0 is the
normalization. The proof is elementary: s is integral, the cusp
normalization is birational away from zero, and Delta is reduced because
in the basis dP,dQ

    dDelta=m Q^(m-1)dQ-Lambda*n P^(n-1)dP

can vanish only at P=Q=0, a zero-dimensional set for an etale map.
This reconstructs exactly the part of sibling 016 used here.

For a connected component X of X_all, let Xbar be its smooth projective
completion. The nonconstant pi extends to a finite map Xbar->P^1_s.
If pi(X)=A^1, etaleness gives no finite ramification. If the points over
infinity have ramification indices e_1,...,e_r and total degree d, then
Riemann--Hurwitz gives

    2g(Xbar)-2=-2d+sum(e_i-1)=-d-r.

Hence d=r=1 and g=0. Thus

    pi(X)=A^1  ==>  X=A^1_s and pi is an isomorphism.    (2)

No assertion about a general etale nonproper component is used beyond (2).

## 2. Actual terminal branches and the ORIGINAL coordinate y

Use the independently surviving radial terminal interface on the SAME
original polynomial pair:

    x=A(t)+v*t^R,       y=t^(-H),                       (3)
    R>H>=1,
    R-H=(m+n)D,

    F=h(v)t^(mD)+lower_t,
    G=k(v)t^(nD)+lower_t,
    D*(n h'k-m hk')=-H*kappa !=0.                       (4)

For the SAME global defect,

    Delta=t^(mnD)(B(v)+lower powers of t^-1),
    B=k^m-Lambda*h^n,
    deg B=I=(mn-m-n)E+1.                                (5)

The standard contact identity makes B squarefree and h,k have no common
root. Hence every root alpha of B defines, with tau=t^-1, a unique branch
v=alpha+O(tau) of the normalization of the ORIGINAL defect curve. Along
it h(alpha)!=0. Since F=s^m on (1), comparison of (4) gives

    ord_tau(s)=-D.                                      (6)

This reconstructs the needed branch statement of sibling 017. Crucially,
from the literal source adapter (3), not from a contact initial form,

    ord_tau(y)=H>0.                                     (7)

The function y is the ORIGINAL polynomial source coordinate restricted to
X; it is neither an endpoint variable nor a formal fractional mode.

## 3. The no-unpunctured-sheet theorem

**Theorem 11.1.** Every connected component X of (1) containing one of the
terminal B-root branches omits at least one finite value of s. Equivalently,

    A^1_s \ pi(X) != empty.                              (8)

Proof. Suppose pi(X)=A^1. By (2), X=A^1_s and its projective completion is
P^1 with the displayed s as its affine coordinate. Equation (6) says the
terminal branch is its unique point s=infinity and forces D=1.

Because x and y are restrictions of regular functions on the affine curve
X subset A^2 x A^1, one has y|_X in O(X)=C[s]. It is not the zero polynomial:
y is a nonzero element of the function field C(x,y,s)/(P-s^m,Q-mu*s^n),
and along the punctured terminal branch (3) it equals t^(-H), not zero.
But every nonzero polynomial f(s) has

    ord_(s=infinity) f = -deg f <=0,

whereas (7) gives ord_infinity(y)=H>0. Contradiction. QED.

This proof kills the entire second alternative of sibling 017, including
the possibility D=1 with I separate degree-one sheets. It uses a literal
source-coordinate mark that was absent from the abstract compactification
dichotomy. No irreducibility of Delta, surjectivity of the Keller map or
Jacobian conjecture consequence is assumed.

The same argument works with ANY source polynomial which has positive
terminal valuation at that branch and is nonzero in the function field.
Here y supplies such a function uniformly because H>=1 in every repaired
radial contact.

## 4. Quantitative divisor consequence

Let X contain r_infty terminal B-root branches. On Xbar the divisor of y
has at least

    H*r_infty                                             (9)

zeros at those points, counted with multiplicity, by (7). Since a nonzero
rational function on a projective curve has equal total zero and pole
degrees, y has poles of total degree at least H*r_infty at OTHER boundary
points of Xbar. By (3), no terminal B-root point is such a pole. Every such
other point lies over a finite cusp value omitted from X or over another
point above infinity not in the displayed contact set. If there is no other
infinity pole, the finite puncture pole degree is at least (9).

Only the nonemptiness statement (8) is used below; the last conditional
quantitative refinement is not silently strengthened into an assertion
that every compensating pole is finite.

## 5. Source-plane meaning of the puncture

Let p in Xbar\X have pi(p)=a in C. Then by (1)

    P -> a^m,        Q -> mu*a^n                      (10)

along the corresponding source branch, while the source point escapes every
compact subset of A^2: otherwise a convergent affine subsequence would give
a point of the fibre product X lying over a. Therefore the target cusp point

    (a^m,mu*a^n)                                      (11)

is an actual nonproper value of the ORIGINAL Keller map.

Thus every actual positive terminal contact produces a finite cusp puncture
on at least one normalized global-defect component. This is a whole-pair,
full-source consequence; it is not a rational factorization of the contact
initial form.

## 6. Exact remaining gap

To finish positive-contact emptiness it now suffices to exclude (11) for the
specific global cusp carried by the actual contact, using the retained H6/U1
marks, minimal witness structure, or an exact nonproper-value theorem.
General etaleness alone cannot do this: a nonproper etale map can have finite
asymptotic values, and excluding all such values would already prove the
Jacobian conjecture by a different route.

Accordingly this note is not UniversalCollapse. It is a strict global
advance: the previously surviving `D=1 many trivial cusp sheets` alternative
is impossible for the actual source pair, and EVERY terminal positive contact
must pay for its infinity branch by an honest finite asymptotic cusp value.
