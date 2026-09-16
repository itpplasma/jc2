# R9-08: eliminate K — a universal linear connection for the square C^2

Status: AUTHOR DERIVATION / exact reformulation of the full `m=0,c=0,b!=0` scalar system. No emptiness claim is made here.

Start from checkpoint 08. For reduced

    T=N/P,
    D=P-2yN,

there are polynomials K,C satisfying simultaneously

    D K-y C^2=1,                                          (1)

and

    y P^2 K'
      +[P^2+yPP'-6y^2N^2]K=P+3yN.                       (2)

Here

    q=2 sqrt(b) y C,
    deg C=d-1,

and the marked origin multiplicity is retained.

## 1. Eliminate K exactly

Put

    W=C^2.                                                (3)

Equation (1) gives

    K=(1+yW)/D.                                           (4)

Differentiate (4), substitute into (2), and clear D^2. After cancellation of the common nonzero factor y, divide by P^3 and use

    T=N/P,
    T'=(N'P-NP')/P^2,
    R=1-2yT=D/P.                                          (5)

The result is the exact linear first-order equation

    y R W' + 2 H_T W + J_T =0,                           (6)

where

    J_T=2yT'+T+2yT^2,                                    (7)

    H_T=1-yT-3y^2T^2+y^2T'+6y^3T^3.                     (8)

No root, residue, discriminant or m=0 contact classification is used in this elimination.

For a direct algebra check before dividing by P^3, the constant term in W is exactly

    P^3 J_T
      =P[2y(N'P-NP')+NP+2yN^2],                         (9)

and the W' coefficient is `yP^3R`; these independently identify (6).

## 2. Exact equivalence, not only necessity

Conversely, suppose a rational T with the marked origin/infinity shape admits a polynomial W satisfying (6), with W a square `C^2`, and assume

    D | 1+yW.                                             (10)

Define K by (4). Then K is polynomial, and reversing the calculation gives the linear connection equation (2). Equation (1) is automatic. Checkpoint 08 then reconstructs

    A=b y P K,
    q=2sqrt(b)yC,

and the original square through the reviewed syzygy and normalizations.

Thus the full target can be stated as:

> find a reduced rational T for which the unique marked polynomial solution W of (6) is a square of degree `2d-2` and simultaneously satisfies the integral Pell divisibility (10).

Equation (6) alone is not advertised as sufficient; the divisor `D|(1+yW)` remains load-bearing.

## 3. Square form and the critical divisor

If `W=C^2`, equation (6) becomes

    J_T=-2 C [yR C'+H_T C].                              (11)

This immediately explains, without root classification, why the full residual critical polynomial carries the q/y factor. After clearing denominators it recovers the known necessary divisibilities at contacts/noncontacts. It is not by itself a new degree bound.

The useful new viewpoint is global: (6) is linear in W. Once T is fixed, polynomial W is unique whenever the corresponding homogeneous rational kernel is absent; squarehood is therefore a single global condition rather than independently chosen root multiplicities.

## 4. Relation to the previous beta_T obstruction

Checkpoint 02 showed that differentiating the reconstructed scalar beta_T merely rewrites the full residual. Equation (6) is different in role: it eliminates the cancellation polynomial K while retaining the source square W. It does not assert that the divisor of beta_T is independently obstructed.

## 5. Next global attack

The coefficient

    H_T=R + y J_T/2 + yT(2yT-1)(6yT-1)/2

is an explicit rational function of T and J_T. The square problem can therefore be attacked in either of two equivalent ways:

1. **parity of the unique polynomial W** — propagate the infinity recurrence and prove some finite zero has odd multiplicity;
2. **adjoint/source functional** — find a rational differential functional annihilating the image of the linear operator in (6) but not the marked square source.

A pure local pole count is not enough; the existing CRT controls show long local prefixes can be compatible while the global termination fails.

## Persistence decision

**FOLLOW THROUGH, with v=1 in parallel.** First test whether (6) has an algebraic adjoint first integral after multiplying by a monomial in P,D,y. If that collapses to the old beta_T identity, record the collapse immediately. Otherwise use it to obtain a global parity/moment obstruction that covers arbitrary pole mass. The v=1 exact pair remains the fallback concrete lane.
