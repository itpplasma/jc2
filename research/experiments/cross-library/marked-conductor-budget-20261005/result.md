# The marked conductor budget on a polynomial RNS control

2026-10-05. Author proof; independent review is recorded separately.
Read base: `b2e55acca8f414babadd7fb1ea5600ed8bf971ee`.
The original polynomial Keller inequality remains OPEN. No theorem status,
queue, or shared strategy is promoted by this packet.

## 1. The attempted implication

For an actual minimum RNS Keller source, one common clean target centre gives
the reviewed lower bound `R_fin >= (s-1)(mu-1)`. Let `T` be the complete reduced
centred cusp pullback, `d=deg T`, and `B_fin` all its source-boundary branches
whose target cusp parameter is finite and nonzero. On branch `p`, let `ell_p`
be the infinity-line order and `c_p` its TOTAL plane conductor exponent,
including contacts with every other branch and global factor.

The proposed weaker sufficient estimate is

    sum_B_fin c_p >= (d-3) sum_B_fin ell_p - (s-2)(mu-1).       (W)

For a Keller source, the exact adjunction identity would then give
`R_fin <= (s-2)(mu-1)`, contradicting the reviewed lower bound when `mu>1`.
This conditional suffix is valid. Neither inequality is asserted for an
arbitrary polynomial map.

The first attempted producer was that finite polynomial support, the literal
RNS rectangles, a whole-plane source inside its actual smooth finite
normalization, and the complete generic cusp geometry should force (W).
The following SINGLE family refutes that weaker implication. Its Jacobian
is nonconstant: it does not refute (W) with the original Keller hypotheses.

The nearest earlier failures are the total conductor/Riemann--Hurwitz identity
in the source-cross packet and the marked gradient restriction in the filtered
gradient packet. The present test keeps the original source and the same finite
map. The new calculation is the complete marked branch-contact budget after a
finite target change, rather than a new gradient lift or a degree census.

## 2. One actual polynomial source and finite normalization

Fix any integer `n>=2`, and work in the unchanged `S=C[x,y]`. Define

    A=(1+x^(2n))*y+x^n,       B=x^n*y,
    P=A^2,                   Q=A^3+B.                       (1)

Here `A` is an output polynomial used ONLY in this packet; write `N_n` for
the finite normalization ring, avoiding confusion with the target's `A`.
The source supports lie in the literal closed RNS rectangles:

    P=x^(4n)*y^2 + lower rectangle terms,
    Q=x^(6n)*y^3 + lower rectangle terms.

Thus `r=2`, `s=3`, `u=2n`, `v=1`, and `beta=1`. These are numerical source
parameters, not an admitted Keller counterexample or a minimum-source claim.

The previous finite-flat surface construction, specialized to parameter one,
gives the actual smooth normalization `N_n` over `C[A,B]`, free of rank `2n`.
It has two whole affine charts, with transition

    x=u0^(-1),       y=u0^(2n)*c-u0^n.                     (2)

The original plane is the first chart. Its entire complement is the affine
line `M={u0=0}` in the second chart. In that chart

    A=c*(1+u0^(2n))-u0^n,        B=c*u0^n-1.               (3)

For completeness, the ring is generated inside `S` by
`a_i=x^i*y`, `b_i=x^i*(1+x^n*y)`, `0<=i<=n`. The known free basis is
`1; a_0,...,a_(n-1); b_1,...,b_(n-1)`. Its multiplication table and the
affine graph-complement construction are in the cited source packet, sections
2--3. The field equation

    (B+1)*x^(2n)-A*x^n+B=0

is irreducible over `C(A,B)`: over `C(B)` it is primitive and linear in `A`,
and `x^n` is coprime to `(B+1)*x^(2n)+B`. Gauss's lemma proves degree `2n`.

The target map `(A,B)->(A^2,A^3+B)` is finite free of rank two, since
`A^2=P` and `B=Q-A^3`. Therefore `N_n` is finite free of rank `4n` over
`R=C[P,Q]`. Its normality and unchanged fraction field make it the FULL
integral closure of `R` in `C(x,y)`. The resulting source map is quasi-finite,
being the restriction of this finite map to its actual plane open, and

    mu=[C(x,y):C(P,Q)]=4n.                                (4)

This is not a combination of controls from unrelated sources.

## 3. A fixed admissible centre and every finite missing branch

Use the SAME target centre `(1,3)` for every `n`, and put

    T=(Q-3)^2-(P-1)^3.

The centre is in the original source's finite-etale locus. Over it, `A=+1,-1`
and respectively `B=2,4`. The two equations in `x^n` have discriminants
`-23,-79`, and their roots are nonzero. They give `4n` distinct source points;
none is on `M` or a source critical curve.

The missing line maps by `c -> (c^2,c^3-1)`, so its intersection with this
target cusp is the complete quartic

    h(c)=3c^4-8c^3-3c^2+17.                               (5)

Its four roots are distinct, and none satisfies `c=0`, `c^2=1`, or `c^3=4`.
Every intersection has a finite nonzero cusp parameter `z`, where
`P-1=z^2`, `Q-3=z^3`; for example `z=(c^3-4)/(c^2-1)` there.
The nonzero `h'` makes all four contacts transverse. Since `M` is the entire
normalizer boundary, these are ALL of `B_fin`.

The source critical divisors are `x=0`, `A=0`, and
`x^n+(x^(2n)-1)*y=0`. Their images meet this cusp transversely: for `x=0`
the intersection polynomial is `3t^4-6t^3-3t^2+10`, squarefree; `A=0`
gives `Q=3+i,3-i`; the third divisor has parameter
`A=2t/(1-t^2)`, `B=t^2/(1-t^2)`, with a squarefree degree-eight intersection
numerator. The exceptional values and divisor intersections miss the cusp.
Thus its affine singularities are exactly the `4n` inherited ordinary cusps.
In particular `T` is reduced. These retained critical divisors are PRESENT
for the full map; transversality does not turn it into a Keller source.

The cusp polynomial expands as

    T=3A^4+2A^3*(B-3)+(B-3)^2-3A^2+1.

The first term has uniquely largest ordinary source degree. Hence

    d=8n+4.                                               (6)

## 4. Direct computation of the complete plane conductors

At the original source point `[1:0:0]` at infinity, use projective local
coordinates `u0=1/x`, `V=y/x`. Equation (2) gives

    V=-u0^(n+1)+u0^(2n+1)*c.

Substitution of (3) into `T` is a polynomial in `u0,c` whose value at `u0=0`
is (5). For each simple root `c_i`, the implicit-function theorem gives a
unique branch `c=c_i+O(u0)`. Its original projective equation is therefore

    V_i(u0)=-u0^(n+1)+c_i*u0^(2n+1)+O(u0^(2n+2)).          (7)

The local projective equation has order four in `V` at `u0=0`, so these
four branches exhaust the local curve. They are smooth, `ell_i=1`, and each
pair has intersection multiplicity exactly `2n+1`, since `c_i!=c_j`.
For a reduced plane curve with smooth branches, the branch conductor exponent
is the sum of its intersection multiplicities with every other branch.
This follows directly from the residue generator: on a graph branch,
the derivative of the product of branch equations is the product of the
other graph differences. Consequently the TOTAL conductors are

    c_i=3*(2n+1)=6n+3,       sum_B_fin c_i=24n+12.          (8)

This computation includes all self- and cross-factor contacts, independently
of how the four branches distribute among global irreducible factors.

With `s=3`, the right-hand side of (W) is

    4*(d-3)-(mu-1)=28n+5.

The proposed lower budget exceeds the actual conductor sum by

    (28n+5)-(24n+12)=4n-7>0     for every n>=2.             (9)

Already `n=2` gives `mu=8`, `d=20`, four conductors of 15, and `60<61`.
Thus the weaker polynomial-source producer is REFUTED without raising a
search cutoff or changing coordinates after selecting the marks.

## 5. The exact Keller hypothesis that the control lacks

Direct source differentiation gives

    J(P,Q)=2n*x^(n-1)*A*(x^n+(x^(2n)-1)*y).               (10)

It is explicitly NONCONSTANT. At each marked branch (3) gives
`ord_p J=1-n`, although `J` is polynomial on the entire original source.
Its poles occur at source infinity, not at a retained source point.

The residue calculation supplies an independent check of (8). In (2),
`T_y=u0^(-2n)*T_c`, so

    dx/T_y=-u0^(2n-2)*du0/T_c.

Since `T_c(0,c_i)=h'(c_i)!=0`, its order is `2n-2`. This equals
`(d-3)*ell_i-c_i`, as required by complete plane adjunction.

For a nonconstant source Jacobian, the cusp differential identity is

    dx/T_y = dz/(J(P,Q)*z^2).

The missing ramification index is `e_i=n`: transversality and
`B+1=c*u0^n` give normal degree `n`, and the finite target change is etale
at each nonzero `c_i`. Thus the actual missing ramification is

    R_fin=4*(n-1),
    sum_B_fin ((d-3)*ell_i-c_i)
        = R_fin - sum_B_fin ord_p J = 8*(n-1).             (11)

In particular these two sums MUST NOT be identified in this control.
For a genuine Keller source `ord_p J=0` everywhere, and the distinction
disappears. The control does not satisfy that premise or the reviewed
missing-only monodromy lower bound. It is not a JC2 counterexample.

## 6. Result, residual, and provenance

The attempt found an exact obstruction to deriving the weaker conductor budget
from finite polynomial support and generic cusp geometry alone. The original
Keller inequality (W) remains UNSUPPORTED, not refuted. Its conditional
contradiction with the reviewed lower bound survives unchanged.

Reopening requires a new estimate that uses `ord_p J=0` for the SAME source
and controls the marked allocation beyond the already known identity
`e_p-1=(d-3)*ell_p-c_p`. Another total conductor calculation cannot supply it.
This packet parks that unsupported producer and creates no successor route.

Original family: `research/jobs/B0/structural-global-20261003/positive-euler-normalizer/transfer-audit-20261003/result.md`,
sections 2--3 and 5, parameter one. Its normalization and free basis are credited,
not claimed as new. The finite target change, admissible centre, four complete
branch contacts, and quantitative failure of (W) are computed here.
The lower-bound review and earlier source-cross and gradient packets are pinned
in `freeze.json`. No claim of historical priority is made.

`verify.py` uses exact arithmetic over Q, with independent branch-contact and
residue-order checks, an actual polynomial automorphism, and an invalid-centre
mutation. Its sampled `n=2,3` computations check the displayed formulas;
the argument above proves the unbounded family. The frozen independent review
has its own verdict and does not promote unrestricted JC2.
