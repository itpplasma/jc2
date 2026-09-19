# Luna review — q=3 full-coupling face implication

19 September 2026. **PASS WITH SCOPE.** This is an independent proof audit of
74-q3-full-coupling-face-implication.md and its checker. No PLAN or
proof-graph edit was made.

## Frozen review packet

Current base:

    c6fe97d9bfccad4f99d0d52d00af15e44bb7f253

Reviewed candidate:

    5a4f8fab15bb23154cd654ea43db1b4d9806ef6d84094c2c1b3d431c5c0e99de  74-q3-full-coupling-face-implication.md
    7fa85a0fa0a595061d9d0cb54d3be7ae0813a0cbae1241462e4caf1c24738958  check_q3_full_coupling_face.py

The frozen six-file reference manifest used for this audit has digest
b9ca05d52499f1f1bc3745da78b816bc05a3110a90026b4bc70ad22362b768c2.
Referenced bytes include note 20, notes 71/72, and packet 13.

## Exact replays

The candidate checker passed:

    python3 research/r30-general-polar-rules/check_q3_full_coupling_face.py
    PASS q=3 full P,Q leading-face coupling

The packet-13 consumer also passed:

    python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
    PASS R27 smallest-q3 polar budget

An independent symbolic replay with arbitrary lower-weight terms passed for
s=3,5,7: after multiplying the affine Jacobian by T^(4s+7), the lower terms
contribute zero at T=0, while the face term is exactly

    4*Z*(s*C_P'*C_Q-2*C_P*C_Q').

## Audit

### Hypotheses and support

The repaired note now explicitly assumes

    wt_T(P) >= -8,  wt_T(Q) >= -4s,

and the nonzero top Q coefficient beta. This is the necessary repair. The
closed rectangles alone do permit lower-weight monomials: the checker
enumerates nonempty lower-weight sets in both rectangles. Thus the note no
longer presents support as proving the leading-face expansion.

The RNS convention also normalizes the P northeast coefficient to one. Read
as a standalone theorem, that normalization should remain part of the stated
hypotheses; within the declared RNS source scope it is already an input.

### Weighted Jacobian calculation

For

    P=T^(-8)(C_P+O(T)),  Q=T^(-4s)(C_Q+O(T)),

the chart determinant is T^(-2) Z^(-1), and direct differentiation gives

    J_(x,y)=4*T^(-4s-7)*Z*
             (s*C_P'*C_Q-2*C_P*C_Q') + higher weight.

The exponent is correct. Since the exact Keller Jacobian is one, the
coefficient in parentheses must vanish. A lower-weight term cannot cancel it:
each such term raises the relevant T exponent by at least one after
differentiation. No scale or orientation error was found.

### Laurent factorization and degree strata

Equation

    s*C_P'*C_Q-2*C_P*C_Q'=0

integrates in characteristic zero to C_P^s=kappa*C_Q^2. In the Laurent UFD
C[Z,Z^(-1)], gcd(2,s)=1 gives common-power factors, including all Laurent
unit exponents. With the normalized P face

    C_P=p0*Z^(-4)+p1*Z^(-3)+Z^(-2),

the span argument is valid: p0 nonzero forces a two-term square root and

    p0=alpha^2, p1=-2*alpha,
    C_P=Z^(-4)(Z-alpha)^2.

If p0=0 and p1 is nonzero, the span is one and cannot be a square. The
remaining p0=p1=0 branch is exactly C_P=Z^(-2), C_Q=beta*Z^(-s), which has
no root in C*. The explicit s=3 coefficient elimination reproduces this
dichotomy and is algebraically consistent.

### Scope boundary

The candidate proves the following conditional repair:

    leading faces + finite nonzero P-face root + full J(P,Q)=1
      => packet-13 maximal-span coupled face.

It does not prove the leading-face inequalities or the finite-root premise
from the literal RNS rectangles, nor does it derive the direct m=1 scalar,
lambda nonvanishing, constant prefix, or the retained lower-band coefficient
image. It also explicitly remains in r=2, (u,v)=(2,3), and gcd(2,s)=1;
no even-s or nonprimitive extension is implicit.

## Verdict

**PASS WITH SCOPE.** The repaired leading-face lemma and its explicit
degree-drop branch are mathematically sound at their stated hypotheses, and
the lower-weight support repair removes the original quantifier error. The
source-to-chart bridge remains open exactly at proving those leading-face and
finite-root hypotheses, then the direct residual/prefix/native-image data.

Reopening condition: supply a source-faithful derivation of the leading-face
inequalities and a finite nonzero face root from the intended RNS passport,
followed by a separate lower-row argument for lambda and the retained prefix.
