# Resume: integrable elementary peeling and its exact stopping test

9 September 2026. This is a bounded paper-production attempt for the
unrestricted plane target at source base
`dacbdb9afbfd50d4a3dd06826511346fd42c5131`.  It gives an exact nonlinear
factorization producer and identifies the first condition for which the Keller
identity supplies no termination argument.  It is not an independent review or
an unrestricted JC2 proof.  The authorized write is this evidence file only.

## 1. Elementary matrix reduction is not automatically integrable

Let `F=(P,Q)` satisfy

    P_x Q_y-P_y Q_x=1.

Multiplying its Jacobian on the left by an elementary matrix gives

    E_12(a) JF = [[1,a],[0,1]] JF.

The proposed new first row is the one-form

    dP+a dQ.                                               (1)

It is the differential of a polynomial precisely when it is closed, namely

    da wedge dQ=0.                                        (2)

Thus an arbitrary elementary factorization in `SL_2(C[x,y])` cannot be read as
a factorization by polynomial coordinate changes.  This failure occurs even at
the identity map: `E_12(x) I` would require the nonclosed form `dx+x dy` to be
a differential.

There is also no unconditional matrix factorization theorem to invoke in rank
two.  Cohn's matrix

    [[1+xy, x^2],[-y^2,1-xy]]                             (3)

lies in `SL_2(C[x,y])` but not in its elementary subgroup.  More basically for
the present problem, (3) is not a Jacobian matrix: the first-row curl condition
would say `x=2x`.  Hence (3) is only a guard against an abstract `SL_2`
argument, not an obstruction proved to occur inside an actual Keller Jacobian.

## 2. The legal factors and their explicit nonlinear integration

A coefficient of the special form `a=h'(Q)` satisfies (2), and (1) integrates
without any descent question:

    (P,Q) |-> (P+h(Q),Q),
    J(P+h(Q),Q)=E_12(h'(Q)) J(P,Q).                       (4)

The operation is the target triangular automorphism

    T_h(r,s)=(r+h(s),s),       T_h^{-1}(r,s)=(r-h(s),s). (5)

The analogous lower-row factor is `(P,Q)->(P,Q+k(P))` and has coefficient
`k'(P)`.  Constant invertible row operations integrate to linear target
automorphisms.  Therefore the following is an actual finite inverse producer,
rather than a formal matrix decomposition.

**Peeling certificate.** Starting with `F_0=F`, suppose a finite sequence uses
only constant invertible target changes and moves

    (P_i,Q_i) -> (P_i-h_i(Q_i),Q_i),
    (P_i,Q_i) -> (P_i,Q_i-k_i(P_i)),                     (6)

and ends at an affine map `F_N(z)=Az+b`.  Then every step is a polynomial
automorphism with the displayed inverse, and

    F = T_1^{-1} o ... o T_N^{-1} o F_N                 (7)

with the evident ordering determined by (6).  Define

    G = F_N^{-1} o T_N o ... o T_1.                      (8)

Associativity and the two displayed inverse formulas give separately

    G(F(x,y))=(x,y),        F(G(r,s))=(r,s).              (9)

Taking the two coordinates of (9) gives all four identities required in
`docs/target.md`.  If each nonlinear move strictly decreases
`max(deg P_i,deg Q_i)`, the process terminates because that maximum is a
positive integer.  This is a finite algorithm once a legal degree-lowering
move is supplied at every nonaffine stage.

The familiar two-shear positive control illustrates why the coefficient must
be evaluated at the current component.  Put

    A=x+y^2,       F=(A,y+A^2).

First replace `Q` by `Q-P^2`, obtaining `(A,y)`; then replace `P` by `P-Q^2`,
obtaining `(x,y)`.  The corresponding Jacobian factors have coefficients
`-2P` and `-2Q` at those respective intermediate stages.  Replacing them by
arbitrary polynomials in the original `x,y` would lose (2).

## 3. The first unresolved implication is a leading-component cancellation

Assume `deg P=m >= n=deg Q>1`, and write `p=P_m`, `q=Q_n` for the highest
homogeneous parts.  The top homogeneous part of the Keller equation gives

    dp wedge dq=0.                                       (10)

Equation (10) is necessary for a legal peel but does not itself produce one.
A degree-lowering upper-row move in (6) exists exactly when there is an
`h in C[t]` such that

    deg(P-h(Q))<m.                                       (11)

Degree comparison makes (11) very rigid: `n` must divide `m`, and after
scaling the leading forms must satisfy

    p=c q^(m/n)                                          (12)

for some `c in C*`; then the leading term `c t^(m/n)` of `h` cancels `p`.
Conversely (12) supplies that one degree-lowering legal peel.  The symmetric
statement holds when `n>=m`.

The gap is therefore not factorization of a unimodular matrix.  It is the
following exact iterative assertion about the actual components:

    every nonaffine Keller pair, after allowed affine target changes,
    satisfies (12) for one ordering, and the assertion remains available
    after the resulting legal peel.                       (13)

The scalar top-Jacobian relation (10) only says that the two homogeneous forms
are algebraically dependent.  Writing them as powers of a common homogeneous
form need not make either degree divide the other.  Thus it does not imply
(12).  Proving (13) from the full lower-degree Keller equations would complete
the finite producer above; assuming (13) is the degree-reduction heart of the
plane automorphism theorem and would presuppose the missing automorphy in this
setting.

This also locates the obstruction inside actual Keller data: the legal move
test (11) is applied directly to `P,Q`, and failure of the presently known
argument occurs before any abstract `SL_2` decomposition.  No claim is made
that a Keller counterexample violates (13), or that such a pair exists.

## 4. Source ledger

| Source/version | Theorem and hypotheses | Adapter and use here |
|---|---|---|
| [JC2 target](https://github.com/itpplasma/jc2/blob/dacbdb9afbfd50d4a3dd06826511346fd42c5131/docs/target.md), revision `dacbdb9afbfd50d4a3dd06826511346fd42c5131` | arbitrary `P,Q in C[x,y]` with nonzero constant Jacobian; requires both inverse compositions | fixes (9) as four separate polynomial identities |
| [Nguyen Van Chau, *A Simple Proof of Jung's Theorem on Polynomial Automorphisms of C2*, arXiv:math/0408077v1](https://arxiv.org/abs/math/0408077), Theorem 1 | assumes at the outset that the map is a polynomial automorphism; concludes it is a finite product of linear and triangular automorphisms | comparison only: its conclusion has the form of (6), but its automorphism hypothesis is unavailable for JC2 and is not imported into (13) |
| T. Y. Lam, *Serre's Problem on Projective Modules* (Springer, 2006), Chapter I, Example (8.1) (the former Springer DOI link 10.1007/978-3-540-34578-5 is dead; corrected 17 September 2026) | for a nonzero commutative coefficient ring, records Cohn's explicit matrix over `k[x,y]` outside `E_2` | excludes the blanket rank-two elementary-generation premise; (3) is independently checked here for determinant and failure of row integrability |

The differential calculations, peeling certificate, and degree test are
derived directly above.  The cited automorphism theorem is used only to mark
the circular boundary, and Cohn's example is not asserted to be a Jacobian.
