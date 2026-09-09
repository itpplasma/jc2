# A necessary transverse order for a universal collision certificate

9 September 2026. Author proof with independent Sol review passed on SHA-256 `042aafe4f62584b8eace4b74e4154b1ae433d3502cc50c3bfa5c78c27ea3f132`.
Input: `jc2` commit `17a7f08056773d065240db424d0e5b3fd51ff8b8`,
`research/stafford-generalization-20260909/DIAGONAL.md` and `ATTEMPT.md`.
This is an obstruction to a specified truncated certificate, not to the
full universal Jacobian ideal. No inverse or JC2 counterexample is claimed.

## Statement in the raw coefficient ring

For d≥3, let S_d be the rational polynomial ring in the coefficients of
the normalized universal pair

    F_i(t,y)=(t,y)_i + Σ_(2≤|α|≤d) c_(i,α)(t,y)^α.

Write j_(i,j)=[t^i y^j](det DF−1). In S_d[X,Z], let b be the determinant
of the telescoping divided-difference matrix for F(X)−F(Z). Then the ideal

    I_d = ( F_1(X)−F_1(Z), F_2(X)−F_2(Z), b,
            j_(i,j) for ALL i and 0≤j≤d−2 )            (1)

is proper. In particular there is no polynomial unit certificate using
only these Jacobian coefficient generators, even with arbitrary polynomial
multipliers and no restriction on their degrees. Any full unit certificate
must use at least one Jacobian coefficient with transverse y-degree ≥d−1.
The statement is in the raw ring; no radical or reduction of the universal
coefficient scheme is taken.

## One rational specialization for every d

Let C_n=(1/(n+1)) binom(2n,n) be the Catalan numbers. Put N=d−2 and

    h_N(y)=Σ_(n=0)^N C_n 12^n y^(n+1),
    P_N(t,y)=t+3t²−4t³−24t h_N(y),
    Q_N(t,y)=t²−t³+(1−6t)h_N(y).                      (2)

These are polynomials over Q. Since N≥1, both components have total
degree N+2=d: their highest transverse terms include nonzero multiples
of t y^(N+1), while the remaining terms have total degree at most d.
Their linear terms are exactly t and y. Thus (2) is a specialization of
the normalized degree-d universal pair, with DF_N(0,0)=I.

Also

    F_N(0,0)=F_N(1,0)=(0,0).                          (3)

For ANY polynomial h with h(0)=0, direct differentiation of the same
formulas gives the exact identity

    det D(P,Q)=h'(y)(1−24h(y)).                       (4)

For completeness, after factoring out h', the determinant is

    (1+6t−12t²−24h)(1−6t)
       +24t(2t−3t²−6h)=1−24h.

The formal Catalan series

    h(y)=Σ_(n≥0) C_n12^n y^(n+1)
        =(1−sqrt(1−48y))/24

satisfies h−12h²=y. This identity also follows directly by comparing
coefficients using C_0=1 and C_(n+1)=Σ_(i=0)^n C_i C_(n−i).
Writing a=C_(N+1)12^(N+1), truncation gives

    h_N−12h_N²−y=−a y^(N+2)+O(y^(N+3)).

Differentiate this identity and use (4):

    det DF_N−1
      =−(N+2) C_(N+1)12^(N+1) y^(N+1)
         +O(y^(N+2)).                               (5)

All coefficients with y-degree ≤N=d−2 therefore vanish, for every
t-degree. The displayed coefficient at y-degree N+1=d−1 is nonzero over
Q. In particular F_N is NOT a Keller map.

## Evaluation of the certificate ideal

Specialize the universal coefficients to (2), and then set
X=(0,0), Z=(1,0). Equation (3) kills both collision equations. For the
specialized divided-difference matrix M,

    M(X,Z)(X−Z)=F_N(X)−F_N(Z)=0,
    X−Z=(−1,0)^t.

Its first column is zero, so b(X,Z)=det M(X,Z)=0. Equation (5) kills
every Jacobian coefficient included in (1). This defines a Q-algebra
map S_d[X,Z]/I_d→Q sending 1 to 1. Hence I_d is proper, proving the
claim without a degree bound on certificate multipliers.

The evaluation does not require the partially constrained pair to be
Keller, nor does it use the diagonal-idempotent lemma under a weakened
Jacobian hypothesis. It tests precisely the raw generators in (1).

## Exact limit of the inference

The infinite series h gives a two-variable formal pair of Jacobian one
with the same collision along y=0 and uniformly bounded t-degree three.
It is not polynomial in y: if a nonconstant polynomial h solved
h−12h²=y over Q, its left side would have even degree at least two.
Thus arbitrarily deep transverse Jacobian recursion and bounded degree
in the longitudinal variable do not force polynomial termination.

This does NOT rule out a certificate using ALL Jacobian coefficients of
a fixed total-degree-d input. Our explicit degree-d specialization fails
that full ideal at transverse order d−1. It supplies no positive relation
that closes the full ideal and no counterexample to the universal
two-variable statement in the input packet. Coefficient nilpotents are
not removed; a legitimate rational specialization is used solely to
disprove the asserted smaller unit ideal.

The construction is a direct plane calculation. It assumes no property
of arbitrary étale source algebras and is compatible with the repository's
actual three-variable control. The exact Jacobian identity (4), Catalan
recurrence, and evaluation prove the all-degree statement; no bounded
sample checker is offered as its substitute. No repository file was edited.
