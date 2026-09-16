# Excess grading, nonlinear common-power completion, and the endpoint-tangent no-go

Date: 2026-09-16. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.

This note follows the predictions in `07-excess-common-power-predictions.md`.
It closes a tempting but false shortcut: the first equality-line tangent does
not by itself make the two inverse-image endpoint equations incompatible.
The complete nonlinear grade is a common-power block and can cancel both
endpoints simultaneously for arbitrary coprime `m<n`.

Universal H10 remains open after this negative control.  The result is useful
because it identifies the first genuinely non-common transgression as the only
place where an endpoint separator can arise.

## 1. Exact excess-grade bracket

Fix `ell>0` and put

    w=z*t^(-ell).

For integers `A,B` and polynomials `H,K`, define

    F_A=t^A H(w),       G_B=t^B K(w).

### Theorem R12-EX1

In the original `(z,t)` chart,

    J_(z,t)(F_A,G_B)
      =t^(A+B-ell-1) (B H'K-AHK').                    (1)

In the `(w,t)` chart,

    J_(w,t)(F_A,G_B)
      =t^(A+B-1) (B H'K-AHK').                        (2)

**Proof.** Direct differentiation gives

    (F_A)_z=t^(A-ell)H',
    (F_A)_t=t^(A-1)(A H-ell*w*H'),

and the analogous formulas for G.  The two terms containing
`ell*w*H'*K'` cancel, leaving (1).  Since
`dz wedge dt=t^ell dw wedge dt`, (2) follows. QED.

This is an exact grading identity, not an estimate.

## 2. A source-free grade is a common-power block

### Theorem R12-EX2

Let the coefficient field be algebraically closed of characteristic zero.
Assume `A,B>0`, let `g=gcd(A,B)`, and let nonzero polynomials `H,K` satisfy

    B H'K-AHK'=0.                                       (3)

Then there are `R in C[w]` and nonzero scalars `a,b` such that

    H=a R^(A/g),       K=b R^(B/g).                    (4)

**Proof.** Equation (3) is

    B H'/H=A K'/K

in the rational function field.  At each irreducible factor `p`, comparison
of logarithmic residues gives

    B*ord_p(H)=A*ord_p(K).

Writing `A=g a0`, `B=g b0`, with `gcd(a0,b0)=1`, there are integers `r_p>=0`
with

    ord_p(H)=a0*r_p,    ord_p(K)=b0*r_p.

Taking `R=product p^r_p` leaves only nonzero scalar factors, proving (4).
QED.

The coefficient identity (1) is valid over arbitrary Q-algebras; only this
UFD factorization statement uses the field hypothesis.

## 3. Exact terminal excess bookkeeping

Use the terminal contact notation

    F=t^(mD)(h(z)+sum_(r>=1) f_r(z)t^-r),
    G=t^(nD)(k(z)+sum_(r>=1) g_r(z)t^-r),

with `deg h=mE`, `deg k=nE`.  Set

    S0=D+ell*E.

A monomial `z^p` in `f_r` becomes

    t^(mD-r+ell*p) w^p
      =t^(m*S0+e) w^p,
    e=ell*(p-mE)-r.                                    (5)

The analogous G excess is `ell*(q-nE)-r`.  Collecting equal excesses gives
finite exact expansions

    F=sum_e t^(m*S0+e) H_e(w),
    G=sum_f t^(n*S0+f) K_f(w).                         (6)

The chart determinant sends the source

    J_(z,t)(F,G)=C*t^((m+n)D-1)

to

    J_(w,t)(F,G)=C*t^((m+n)D+ell-1).                  (7)

Relative to the base exponent `(m+n)S0-1`, its total excess is therefore

    -ell*c,       c=(m+n)E-1.                          (8)

Hence every convolution coefficient of total excess `>-ell*c` is a
homogeneous source-free equation.  This recovers, in one finite grading, the
excess additivity observed independently in R12-15.

## 4. Endpoint evaluation is triangular

Let the terminal source adapter have

    x=A(t)+z*t^R,
    deg A=L>R,
    ell=L-R,
    A(t)=a_L*t^L+lower,
    a_L in C^*.

At `x=0`,

    w=z*t^-ell=-A(t)*t^-L=-a_L+O(t^-1).                (9)

More precisely every nonconstant term after `-a_L` has strictly negative
t-degree.  Consequently

    t^(m*S0+e) H_e(w)

has leading t coefficient

    H_e(-a_L) t^(m*S0+e).                              (10)

If `H_e(-a_L)=0`, all contributions from that block move to strictly lower
t degrees.  Thus the inverse-image endpoint equations are triangular in this
excess ordering.  The same statement holds for G.

Equation (10) is exactly why the strict-growth unit remainder theorem is
powerful: if no escape reaches the relevant excess, the leading endpoint
coefficient is a prescribed unit.  But once an equality/common-power block is
present, its root at `-a_L` can remove the leading term.

## 5. Why the first tangent cannot close H10

R12-15 proves that the FIRST nonnegative escape row has leading coefficients
satisfying

    n*k0*f0=m*h0*g0.                                    (11)

If one keeps only these two tangent coefficients, simultaneous cancellation
of the two endpoint leading terms appears to force `m=n`.  That inference is
not stable under the nonlinear completion of the same excess grade.

Take any nonzero `a_L` and put

    R0(w)=w+a_L,
    H_0=a R0(w)^m,
    K_0=b R0(w)^n,                                      (12)

for arbitrary coprime `1<m<n` and nonzero `a,b`.  Then

    n H_0'K_0-mH_0K_0'=0,                              (13)

so (12) is an exact source-free common-power grade, while

    H_0(-a_L)=K_0(-a_L)=0.                              (14)

Thus both endpoint leading coefficients vanish simultaneously without
`m=n`.  Expanding (12) shows that its first correction satisfies precisely
the tangent ratio (11); the higher binomial terms are what invalidate the
linear conclusion.

This is not an artificial phenomenon.  The radial chain transports an old
common-power H6 face into exactly such a completed terminal grade.  The
leading centre coefficient is inherited through the chain, so the common
primitive can acquire the required root at the endpoint.

### Corollary R12-EX3

No terminal H10 proof may use

    first equality-line tangent + the two leading endpoint coefficients

as a separator unless it also proves that every higher coefficient in the
same common-power completion vanishes.  That stronger assertion is false for
the explicit family (12) and for the inherited-face mechanism.

## 6. The first genuinely new obstruction is the non-common transgression

Equations (6)-(8) show where the source can first enter.  All grades above
`-ell*c` are homogeneous; the source occurs exactly at the finite grade
`-ell*c`.  A common-power tower can therefore account for endpoint
cancellations above that grade without contradiction.  The first possible
non-common affine obstruction is the coefficient at which the two powers stop
sharing one formal primitive.

R12-15 identifies, at AUTHOR-PROOF scope, an exact contact coordinate for that
failure.  With normalized contact units `Hbar,Kbar`, its recurrence gives

    m*D*h0*k0*c*A_c(n/m;Hbar)=-C,                      (15)

and `C=-H*kappa` for the radial source.  Orders `<c` are one common-power
jet.  Equation (15) is therefore the natural candidate for the first source
transgression, rather than the first escape tangent.

But (15) alone is source-compatible contact data.  To close H10 it must be
transported through the cap-preserving normal form of R12-10 and the exact
inverse-source/endpoint marks, producing a literal homogeneous certificate

    Delta^a*kappa^b*h0^N in J_h.                       (16)

Notes 01-02 of this branch prove that (16), once obtained on the surviving
small system, globalizes across all rank-drop/collision/nonreduced strata.
The unsupplied implication is that the transformed GLOBAL marks annihilate a
power of the first non-common transgression.

## 7. Computation record

Predictions were committed before execution.  The exact checker
`check_excess_common_power.py` reports

    1989 PASS, 0 FAIL

under SymPy 1.14.0.  It independently checks (1)-(2), the excess/source-grade
bookkeeping, triangular endpoint evaluation, and common-power controls (12)
for many coprime pairs.  The universal statements above are proved in the
text; the checker is regression evidence only.

## Status

**PIVOT, not stop.**  The tangent-only endpoint route is refuted.  The next
load-bearing target is the transported first non-common transgression (15) in
the complete marked homogeneous incidence algebra.
