# Finite primitive support after the two trace residues

**Outcome: scoped no-go for an independent support obstruction.** This does not
solve the residual full-array equations. It identifies why imposing “one finite
`H` in the literal intersection” cannot by itself provide a further
incompatibility once an unchanged polynomial Keller pair in the intersection
has been obtained.

## Setup and trace conditions

Keep the assigned source and chart literally:

\[
 I=\mathbb C[s,t]\cap\mathbb C[u,c],\qquad
 u=s^{-1},\quad c=s^3t+s,
 \qquad P,Q\in I,\quad J_{s,t}(P,Q)=\kappa\ne0.
\]

Write `P=A0(s)t^p+A1(s)t^(p-1)+...`, with `A0=R^2` and
`R=s^(d+1)(s-1)^(d-1)`, `d>=4`, in the selected delayed profile. The source
primitive/tracial argument gives the necessary condition
`(A1/A0) ds = dF` for some `F in C(s)`. Its only finite poles are at 0 and 1;
the residue at infinity is minus their sum. Thus the two independent conditions
are exactly

\[
 [s^{2d+1}]\frac{A_1(s)}{(s-1)^{2d-2}}=0,
 \qquad
 [y^{2d-3}]\frac{A_1(1+y)}{(1+y)^{2d+2}}=0.
\]

These are imposed before any later forcing calculation. They exclude, for
example, `A1=A0/s`, since `A1/A0 ds=ds/s` has nonzero residues. They do not
exclude `A1=0`, nor do they decide the other coefficients. The exact infinity
test for `L1 ds` is a separate necessary condition and cannot replace these
trace residues.

## The finite `H` condition is automatic for a completed pair

For an actual polynomial pair with the displayed constant Jacobian, put

\[
 \alpha=t\,ds-\kappa^{-1}Q\,dP.
\]

With `J=P_sQ_t-P_tQ_s`, direct differentiation gives
`d alpha=(-1+J/kappa) ds wedge dt=0`. Since polynomial closed one-forms on
`A^2_(s,t)` are exact, there is a finite `H_s in C[s,t]` with `dH_s=alpha`.
The chart substitution gives

\[
 t\,ds=(1-uc)\,du,
\]

and `Q dP` is polynomial in `(u,c)` because `P,Q in I`. Hence `alpha` is also
a closed polynomial one-form on `A^2_(u,c)`, so it has a polynomial primitive
`H_c in C[u,c]`. On the common function field the two primitives have equal
differentials, so they differ by a constant. After adjusting that constant,
`H_s=H_c` and therefore `H_s in I`.

Consequently, for any completed unchanged source pair satisfying the full
nonzero-J equations and literal membership, a single finite `H in I` exists
automatically. No extra contradiction follows from requiring such an `H` in
isolation. The useful unresolved question is whether the full power identity,
all coefficient rows, both trace residues, and the common finite primitive can
hold together; that question remains the original coupled finite-array problem.

## Scope and next useful test

The trace conditions are genuine filters before the delayed recurrence: retain
them as two rows in any exact full-array elimination. The primitive argument
does not construct a pair, prove the power identity, establish chart admission,
or transfer to `q_chart>1`. Nor does it turn a formal coefficientwise
primitive into a finite source polynomial. A support-based contradiction would
need to exploit the *specific* coefficients forced simultaneously by the full
power/Jacobian system; support of `H` alone is exhausted by the two-chart
closed-form argument above.

Thus this capsule yields a precise no-go for the proposed standalone
finite-`H` obstruction, while preserving the trace-residue rows for a future
whole-array argument. No finite-prefix extension is claimed.
