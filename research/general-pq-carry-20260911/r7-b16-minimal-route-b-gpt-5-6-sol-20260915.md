# B16 minimal Route B: only the nonzero-source sector is load-bearing

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF, unreviewed** of the
dependency theorem and exact saturation reformulation below. This note does
**not** prove the remaining nonzero-source exclusion. B16 therefore remains
OPEN. The point is to replace a strictly stronger open target by the exact
one needed for B16.

Branch: `worker/r7-b16-ci-gpt-5-6-sol-20260915`.
Base: main `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
Checker: `check_r7_b16_minimal_route_b.py`.

```text
TERMINAL CLAIM: B != 16 (hence B > 20 by the quoted GGV dichotomy).
ESTABLISHED:
  (i) the reviewed B1 necessary implication B=16 => a corrected normalized
      polynomial GGV solution with mu0 != 0;
  (ii) the corrected five initial conditions and residue identity;
  (iii) exact fixed-degree exclusion for d<=4 in the corrected system.
FIRST GAP: for every d>=5, exclude corrected normalized polynomial
  solutions with b*eta != 0, where b=mu2=A'(0), eta=[y^2]A.
FALSIFIER: one complete corrected polynomial solution with b*eta != 0.
FORBIDDEN INFERENCES: replace eta by the miner variable c_res=q(0);
  prove only b=0 and call that necessary; discard m=0; use a partial-row
  solution; infer the all-d theorem from fixed degrees; promote any R8
  AUTHOR PROOF without independent review.
CHECK: direct expansion of the original corrected square through y^3,
  zero-stratum and weight guards. Literature applicability is cited from
  the repository audit rather than machine-checked.
```

## 1. Notation: separate the two historical variables called c

Use

    m   = mu3 = q(0),
    b   = mu2 = A'(0),
    eta = [y^2]A = A''(0)/2.

The free variable called `c` in the residual miner is **m**, of weight d.
The Route-B geometric variable historically called `c` is **eta**, of
weight 2d-2. They are different coordinates. In particular the sector
relevant below is `b*eta != 0`; it includes the stratum m=0 and therefore
must never be saturated by miner `c=m`.

The corrected normalized square is

    B = m q/4 - b y/6,
    E = 6(A-q^2/4+B)^2 - 4yAA' - 6B^2
        + b y q^2 - 3 mu1 y^2 q + 6 mu0 y^3 = 0,            (1)

with

    q(0)=m, q'(0)=0,
    A(0)=-m^2/4, A'(0)=b,
    m A''(0)=-6 mu1.                                       (2)

No division by m, b or eta will be used.

## 2. The source identity is exactly mu0=b*eta/3

Write locally

    q=m+q2*y^2+O(y^3),
    A=-m^2/4+b*y+eta*y^2+O(y^3).

Direct expansion of the ORIGINAL square (1) gives

    [y^2]E = -m(m*eta+3*mu1),
    [y^3]E = -2(b*eta-3*mu0).                               (3)

The corrected fifth initial condition in (2) is

    2m*eta=-6mu1,

so it is exactly `mu1=-m*eta/3` as a polynomial identity, including m=0.
The cubic row of (3) then gives

    mu0 = b*eta/3.                                          (4)

Equation (4) is integral: no zero stratum was divided out. Consequently,
inside the corrected normalized solution scheme,

    mu0 != 0    <=>    b*eta != 0.                           (5)

The weights agree:

    wt(b)=2d-1, wt(eta)=2d-2,
    wt(b*eta)=4d-3=wt(mu0).                                 (6)

This is the exact principal open selected by the B16 source condition.

## 3. Minimal B16 theorem

**Theorem 1 (minimal Route-B implication; AUTHOR PROOF).** Assume the
reviewed/quoted B1 statement recorded in `docs/b16-proof/b16-proof.md`,
Section 3.1: a noninvertible Keller pair with B=16 produces a monic
corrected normalized polynomial solution (1)-(2) with `mu0 != 0`.
Assume further that, for every degree delivered by B1, the corrected
system has no polynomial solution with `b*eta != 0`. Then B is not 16.
By GGV Corollary 7.12, B>20.

Proof. Suppose B=16. B1 produces a corrected normalized polynomial
solution with mu0!=0. By (4), b*eta=3mu0!=0, contradicting the assumed
nonzero-source exclusion. Thus B!=16. The quoted dichotomy B=16 or B>20
then gives B>20. QED.

The theorem does **not** consume the dictionary `(Res_j) <=> (C_d)`,
r-collapse, the literal chart, or the c=0/contact classifications. It is a
pure Route-B proof once B1 is granted.

The reviewed ODE work already disposes of the edge/small degrees: d=0 has
no mu0!=0 branch; d=1 is incompatible with monicity plus q'(0)=0; and the
corrected d=2,3,4 systems have no mu0!=0 solution. Therefore the exact
remaining paper target may be stated as

> **(NB_d)** For every d>=5 and both leading roots, the corrected normalized
> polynomial GGV system has no solution with b*eta!=0.

If one prefers to leave the small-degree result as an input rather than
fold it into the statement, impose (NB_d) for all d>=2; Theorem 1 is
unchanged.

## 4. Exact residual-ideal formulation

Let

    S_d = K_d[q_1,...,q_(d-2),c_res]

be the miner parameter ring, where `c_res=m`, and let

    I_d=(R_(2d),...,R_(4d-4))

be the complete descending residual ideal. Let `b_d` and `eta_d` denote
the polynomials reconstructed by the unit descending recurrence for
`A'(0)` and `[y^2]A`, respectively. Set

    s_d = b_d*eta_d.                                         (7)

Because the descending presentation is equivalent to the corrected
polynomial equation at its stated scope, (NB_d) is exactly

    V(I_d) intersect D(s_d) = empty.                          (8)

By the Nullstellensatz this is equivalent to either of

    (I_d : s_d^infinity) = S_d,                              (9)

or, after adjoining one variable z,

    1 in ( I_d, z*s_d-1 ) subset S_d[z].                     (10)

This is the **minimal B16 saturation**. It is strictly weaker than

    b_d in radical(I_d),                                    (11)

which is the `(C_d)`/`(Res_j)` target. Indeed (11) also excludes the
entire stratum `b_d!=0, eta_d=0`, while (8)-(10) deliberately retain it.
Nothing in B1 requires eliminating that stratum because there mu0=0.

It is also wrong to replace (7) by `b_d*c_res`: that would remove m=0,
whereas m=0 and b*eta!=0 is one of the live Route-B source strata. The
checker explicitly retains the generic m=0 low jet.

## 5. Consequences for the current proof architecture

**Corollary 2 (critical-path pruning).** For the theorem B!=16 itself,
none of the following is required:

1. uniform b-rigidity `(C_d)`;
2. uniform `(Res_j)`;
3. the `eta=0, b!=0` Route-B contact sector;
4. a proof that the full residual ideal is supported only at the origin;
5. the prefix complete-intersection theorem `CI_d`.

Each remains mathematically useful for stronger goals, Route A, or the
post-B16 JC2 program. But any proof of (NB_d) for all d>=5 closes B16
without them.

This matters because the R7/R8 residual branches have repeatedly hit their
hardest obstruction precisely on low-coordinate support needed to force
`b=0`. That obstruction is stronger than B16's paper obligation. The live
B16 worker should instead consume the `bc!=0` results, with historical
Route-B `c=eta`, and ignore the eta=0 contact hard core unless a later JC2
step needs it.

The strongest current bc!=0 lane already treats exactly this source-open
sector: multiplicity budgets, many-point trace restrictions, dense-drop
families, effective neighborhoods, and field rigidity. Those results are
AUTHOR PROOF unless separately reviewed; this note does not promote them.
Their remaining general-complex sector is therefore now the **only**
uniform Route-B mathematical gap needed for B16.

## 6. Failed stronger detour and why it is not load-bearing

A tempting stronger route is to prove that the prefix

    J_d=(R_(2d),...,R_(3d-2))

is a zero-dimensional complete intersection. If true, its conditional
Hilbert series has top weight `d(2d-3)`, while

    wt(b^(d-1))=(d-1)(2d-1)=d(2d-3)+1,

so `b^(d-1)` would vanish modulo J_d and B16 would follow. The exact d=4
calibration realizes this mechanism, and current R8 work proves a monic
free high-coordinate cover inside J_d. But arbitrary low-coordinate
support remains open. More importantly, Theorem 1 shows that this whole
stronger program is unnecessary for B16: it is enough to kill `b*eta`.

No claim that CI_d is false is made here. The claim is only dependency:
CI_d solves more than the B16 paper needs.

## 7. First gap and controls

**First gap.** Prove (NB_d) for arbitrary complex data, all d>=5 and both
leading roots. Equivalently prove (9) or (10). Current sector theorems do
not yet cover the general complex many-point/squarefree locus; finite-degree
unit ideals do not supply the uniform theorem.

Controls:

- m=0 is retained; saturation by miner c_res is forbidden.
- eta=0,b!=0 is retained and is intentionally irrelevant to B16 because
  mu0=0 there.
- both leading roots remain in K_d; no conjugacy shortcut is used.
- q=y^3+m, A=-q^2/4 has b=eta=mu0=0 and remains a legitimate normalized
  control.
- no coefficient, root discriminant, eta, b or m is divided out in the
  derivation of (4).
- no fixed-degree computation is extrapolated.
- the completion, finite-row, near-Keller, extreme-row, triangular,
  composition and Abhyankar controls are upstream applicability controls;
  no new map from them into (NB_d) is asserted.

`check_r7_b16_minimal_route_b.py` derives (3)-(6) directly from the
original square and tests the m=0 retention guard. Literature/source
applicability is not replaced by symbolic algebra.
