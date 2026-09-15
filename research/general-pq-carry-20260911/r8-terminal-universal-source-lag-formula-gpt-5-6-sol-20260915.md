# R8 terminal: universal arithmetic of the first source-mismatch row

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

This note derives the integer arithmetic needed to test the one-order-lag
criterion on a general homothetic marked support.  It is a reduction, not a
claim that every H6/H10 corner has favorable sign.

## 1. Local common-power source data

Let `1<m<n` be coprime and put

    K=mn-m-n.

At a finite root of multiplicity `mu` suppose a common-power Newton edge uses
coprime positive integers `(p,q)` and common top data `(W,mu)`.  Put

    D=pW-qmu >0.                                           (1)

Let the original monomial Jacobian source exponent be `a-1`, `a>=1`.  The
exact toric source order after

    u=beta+delta^q,       t=delta^(-p) z

and normalization of the size-m and size-n components is

    E=(m+n)D+q-pa.                                         (2)

On the high-degree source branch, the universal source primitive has
homogeneous degree `d>a`; after fixing its homogeneous mode, the abstract ODE
lemma says that its first inhomogeneous angular coefficient is in degree `a`.
Consequently the scalar-adjusted size-`mn` binomial defect first differs from
its primary homogeneous mode in spectral row

    L_* = K W + a.                                         (3)

The size-`mn` defect is normalized at the finite endpoint by `delta^(mnD)`.
If `k_*` is the TOTAL Taylor order in `(u-beta)` of the source coefficient in
row `L_*`, then

    mnD + q k_* - p L_* = E.                               (4)

**Lemma 1 (universal finite index).**

    k_* = K mu + 1.                                        (5)

Proof. Substitute (1)--(3):

    E-mnD+pL_*
      =(m+n-mn)D+q-pa+p(KW+a)
      =q-KD+pKW
      =q+K(pW-D)
      =q(1+Kmu).

Divide by q. QED.

Thus the finite source coordinate has an integer order independent of `p,q,D`
after the exact Newton relations are imposed.

## 2. General upper endpoint

Assume the size-r marked support is homothetic at the opposite endpoint.  Use
an actual primitive infinity chart

    u=epsilon^(-A),       t=z epsilon^B,       A>0, B>=0, (6)

and let `M_1` be the normalization exponent of a size-one component at this
upper face.  Hence sizes `m,n,mn` use respectively

    m M_1, n M_1, mn M_1.                                 (7)

The direct Jacobian source order of the size-m/size-n pair is

    I=(m+n)M_1+B a-A.                                      (8)

For a t-row `L`, the source envelope gives

    A i <= mn M_1+B L                                     (9)

for a monomial `u^i t^L`; equality is the extreme upper face.  Let `q_L` be
the exact minimal u-degree forced in this row by the polynomial-image lattice
at the distinguished origin.  In a coefficient basis adapted to this forced
factor, the finite source basis vector has highest u-degree

    q_L+k_*.                                               (10)

Its normalized opposite epsilon order is therefore

    R_opp = mn M_1+B L_* - A(q_L+k_*).                    (11)

No divisibility by a variable coefficient occurs; (11) is simply the exponent
of the highest-u monomial of the basis vector under (6).

## 3. Closed source-lag formula

Substitute (3),(5) into (11) and compare with (8).

**Theorem 2 (source-lag identity).** Put

    G := M_1+B W-A mu.                                     (12)

Then

    R_opp-I = K G-A q_L,                                  (13)

or equivalently the amount by which the finite source coordinate is visible
BEFORE the direct opposite source is

    Lag := I-R_opp = A q_L-K G.                           (14)

This is an exact integer attached to the actual marked support and the
selected finite root/edge.

Consequences:

- `Lag>0`: the source coordinate is exposed before the opposite direct source;
- `Lag=0`: the opposite direct source occurs at the same order and may cancel;
- `Lag<0`: the direct opposite source occurs earlier, so a one-coordinate lag
  proof cannot work without stacking additional rows.

A one-order H5-style contradiction is the special case `Lag=1`, together with
the separate inequality that all secondary homogeneous resonances have
opposite degree below `R_opp`.

## 4. Supporting-line interpretation

If the upper face is written

    j-sigma i <= r C

and the spectral exponent is `L=rho i-hj`, then an infinity chart adapted to
that face satisfies

    A=B(rho-h sigma),       M_1=B h C.                    (15)

Hence

    G=B(hC+W)-A mu.                                       (16)

Thus `G` is itself a lattice distance: it compares the selected finite-root
multiplicity with the opposite supporting line.  Formula (14) is therefore a
difference of two exact source-lattice distances, not a heuristic dimension
count.

## 5. H5 calibration

For the literal H5 shape,

    A=1, B=2, M_1=6, W=6, mu=15,
    L_*=6K+1,
    q_(L_*)=3K+1.

Then

    G=6+12-15=3,
    Lag=(3K+1)-3K=1.                                      (17)

This recovers exactly

    R_opp=I-1

from the H5 source-cokernel proof.  In particular the apparently special
one-order separation is the value of the general invariant (14).

## 6. What remains for unrestricted use

For an actual routed H6/H9/H10 terminal chart one must now obtain `(A,B,M_1)`
from its transported opposite face and `q_(L_*)` from the exact inverse source
lattice, then determine the sign of (14).  No claim that `Lag` is always
positive follows from local source solvability alone.

If `Lag>0`, the next obligation is to bound every newly available rational
homogeneous resonance below `R_opp`; if `Lag<=0`, (14) identifies precisely
which terminal charts need a stacked-row or global-support fallback.
