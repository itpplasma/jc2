# Monomial-J composite-gcd handoff

22 September 2026.  Bounded DISCOVER/FALSIFY packet at
`main@2fe2dca8281a`.  No PLAN, proof graph, route ledger, commit, push, or
promotion.  The reviewed inputs are W16 source admission,
`CHART-nonconstant-leading`, and `CHART-gcd2`/Theorem 46 with their Luna
reviews.

## Result

The stronger chart identity `Jac(A,B)=lambda*u^r` does **not** make the first
composite-gcd boxes empty.  Exact survivors occur in all three priority
classes.  However, every survivor found is integral in `u`, and three clean
families admit short universal certificates.  The new theorem-level fact is
that the separated common-content branch forces its leading factor to be a
monomial and contracts the chart boundary; the live missing invariant is the
failure of an arbitrary common-`H` lowest face to enter that branch.

## 1. Separated common-content lemma

Let `p,q>=1`, let nonconstant `h in C[u]`, and let nonconstant
`f,g in C[Z]`.  Put

    A=alpha+h(u)^p f(Z),   B=beta+h(u)^q g(Z).

If `Jac(A,B)=lambda*u^r` with `lambda!=0`, then

    q f'(Z)g(Z)-p f(Z)g'(Z)=kappa in C*,
    h(u)=gamma*u^s

for some `gamma!=0`, `s>=1`.  In particular `(A,B)|_(u=0)=(alpha,beta)` is
constant, so this entire branch is incompatible with the reviewed W16
source-admission conclusion that the boundary map is finite and nonconstant.

Proof.  Direct differentiation gives

    Jac(A,B)=h^(p+q-1) h' (q f'g-p f g').

The right side is a nonzero polynomial in `u` alone, so the parenthesized
polynomial is a nonzero constant.  Hence
`(h^(p+q))'=(p+q)*const*u^r`.  Thus
`h^(p+q)=c*u^(r+1)+d`.  If both `c,d` were nonzero, the right side would have
nonzero simple roots, impossible for a `(p+q)`-th power.  Therefore `d=0`
and unique factorization gives `h=gamma*u^s`.  (Adding target constants is
already included.)

This is a genuine reduction only for the separated-content form.  The
reviewed nonconstant-leading theorem says that for `gcd(d,N)=2` an obstructing
lowest face can instead be `H^(d/2),H^(N/2)` with a degree-two `H` containing
mixed normalized coefficients.  Showing that the single-monomial Jacobian
forces this `H` into separated content, or finding a noncontracted exact
control, is the first open implication.

## 2. Nonconstant-leading `(4,6)` exact control

For `a!=0`, set

    A=u^2*(Z^4+a Z),
    B=u^3*(Z^6+(3a/2) Z^3+3a^2/8).

Then

    Jac(A,B)=(9a^3/8)u^4.

Writing `D=A^3-B^2`, the following is an exact monic equation for `u` over
`C[A,B]`:

    3a^8 u^12 + 64a^6 B u^9 - 384a^4 D u^6 - 4096D^2 = 0.       (46)

Thus this monomial-J survivor is an integrality-positive control, not a
counterexample.  It belongs to the separated-content lemma with `(p,q)=(2,3)`
and has contracted boundary.  Replacing `3a^2/8` by
`(3/8+epsilon)a^2` introduces the exact unwanted term
`12 epsilon a^2 u^4 Z^3`.  Replacing `h=u` by `h=u+1` changes the Jacobian to
`(9a^3/8)(u+1)^4`, so it is no longer a single `u`-monomial.

The bounded nonconstant scan found representatives of this pattern and a
second exact witness family for `h=u`, and none for `h=u+1`.  The affine
solver records one witness for each successful `(A,r)` rather than
parametrizing every `B` solution, so this is evidence for the lemma's
relevance, not an exhaustion theorem or a statement about every solution in
the box.

The second printed base family, for `epsilon=+-1`, is

    A=u^2 Z^4+epsilon u Z,
    B=u^3 Z^6+(3 epsilon/2)u^2 Z^3+(3/8)u.

It has `Jac(A,B)=(3 epsilon/8)u`.  With `E=B^2-A^3`, direct elimination gives

    3u^4+64Bu^3+384Eu^2-4096E^2=0.                              (46b)

Thus every representative printed by this scan is integral in `u` after
allowing the recorded target-constant translates.  This does **not** prove
integrality for every point of the affine solution spaces returned by the
solver.

## 3. Constant-leading `(4,10)` exact control

Put

    H=Z^2+u,  C=H^2+Z,

so `Jac(C,H)=1` and `(C,H)` is a polynomial coordinate pair.  Set

    A=C,
    B=H^2/2-C^2 H+(2/3)C H^3-H^5/5.

Then `(deg_Z A,deg_Z B)=(4,10)` and `Jac(A,B)=u`, because
`u=H-(C-H^2)^2` and `partial B/partial H=u` at fixed `C`.  Moreover

    6H^5-20AH^3-15H^2+30A^2H+30B=0.                            (410)

This is monic up to a nonzero scalar, so `H`, and hence
`u=H-(A-H^2)^2`, is integral over `C[A,B]`.  Adding `epsilon H^5` mutates
the Jacobian to `u+5 epsilon H^4`, showing that the primitive coefficient is
load-bearing.

## 4. Constant-leading `(6,8)` exact control

With the same coordinate pair `(C,H)`, set

    A=CH,
    B=(2C^2+8CH^2-H^4+4H)/9.

Then `(deg_Z A,deg_Z B)=(6,8)` and `Jac(A,B)=4u/9`.  The identities

    H^6-(8A+4)H^3+9BH^2-2A^2=0,                               (68a)
    u=3H+6AH-(3/2)H^4-(9/2)B                                 (68b)

prove `u` integral over `C[A,B]`.  Adding `epsilon C^2` mutates the Jacobian
to `4u/9-2 epsilon C^2`.

These two constant-leading controls show why “monomial J implies no pair” is
false.  Their extra structure is a common polynomial coordinate completion
`(C,H)` in which the monomial-J equation becomes a one-variable primitive
and yields a monic equation for `H`.  The next theorem target is not another
cutoff: it is to derive such a monic approximate-root coordinate, or an
equivalent resultant-leading invariant, from the general `(4,10)` or `(6,8)`
Newton data.

## 5. Exact bounded boxes and stop rules

All coefficient solving is over `QQ`; for each fixed `A`, the **full** stated
`B` box and `lambda` are solved by affine linear algebra for every possible
`r` in the computed Jacobian support.  The reported survivor count records
one successful affine witness for each retained `(A,r)`, not every point of
the resulting affine solution space.

| class | exact box | cases | monomial-J survivors |
|---|---|---:|---:|
| constant `(4,10)` | face `(Z^2+u)^2,(Z^2+u)^5`; strict `wt(Z,u)=(1,2)` lower box; depressed `A`; `A` support `<=2`, coefficients `+-1`; full strict-weight `B` box | 51 | 6 (one family and target translates/signs) |
| constant `(6,8)` | face `(Z^2+u)^3,(Z^2+u)^4`; same weights; depressed `A`; `A` support `<=2`, coefficients `+-1`; full strict-weight `B` box | 243 | 2 (sign pair) |
| nonconstant `(4,6)`, `h=u` | `a_4=h^2,b_6=h^3`; every lower `a_i` slot `u^j Z^i`, `0<=i<=3,0<=j<=2`, support `<=2`, coefficients `+-1`; every lower `b_k` free for `0<=k<=5,0<=j<=3` | 289 | 12 successful `(A,r)` representatives (families (46) and (46b), signs and target constants) |
| same, `h=u+1` | identical coefficient box | 289 | 0 |
| constant `(4,6)` mutation | strict face boxes `t=1`, support `<=3`, and `t=2`, support `<=2` | 131 + 163 | 0 |

The stop rule was fixed before the runs: use the first primitive face `t=1`
and at most two nonzero lower `A` slots (plus the small `(4,6)` `t=2`
mutation); stop once an exact survivor exposes a structural identity.  No
larger cutoff is inferred or requested.

## Scope / consumer / first gap

SCOPE: exact lemma for separated common content; exact identities for the
three displayed families; bounded evidence only for the tables.

CONSUMER: W16/RL chart lane.  The families verify that the literal monomial-J
condition is compatible with the first uncovered degrees while still giving
the integrality required by RL.  The separated-content lemma also removes
that branch from an actual admitted W16 chart because its boundary contracts.

FIRST GAP: prove that an arbitrary nonconstant-leading `(4,6)` common-`H`
face either enters separated content or has an invariant contradicting
noncontracted boundary; for constant `(4,10)`/`(6,8)`, derive a monic
approximate-root coordinate/resultant-leading coefficient from the general
Newton system.

NON-CLAIMS: no class-wide `(4,10)` or `(6,8)` theorem; no nonconstant-leading
`(4,6)` theorem outside separated content; finite boxes are not proofs; the
controls are not actual Keller sources; JC2 remains open.
