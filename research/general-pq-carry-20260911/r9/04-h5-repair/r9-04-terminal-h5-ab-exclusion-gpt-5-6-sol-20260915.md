# R9-04 terminal H5 A/B exclusion by a corrected two-row dual

**Status: AUTHOR PROOF; independent review required.**

This file claims a complete author proof of the exact H5 two-endpoint exclusion on the two requested arithmetic families

    A: n=4m-1,
    B: 2n=5m-1,

under the already reviewed literal-H5 hypotheses stated below. It does NOT self-promote the result to repository `PROVED HERE`; integration requires independent review. The proof does not use the disputed Omega formula.

Base main frozen at start of the worker: `2eee20e8262c66033c8242ba76061f175d71436d`.
Branch: `worker/r9-04-h5-repair-20260915`.

## 1. Exact scope

Assume characteristic zero and coprime integers `1<m<n`. Work at the literal H5 marked shape with:

1. original support

       E_h={(a,b)>=0 : 2a-b<=6h, 2b-3a<=6h},

   for sizes `h=m,n`;
2. both prescribed outer faces of H5;
3. the common finite slope-three initial form `H^m,H^n`, with H monic degree six and simple at zero;
4. complete polynomial descent of the SAME original plane pair `F,G`;
5. constant nonzero plane Jacobian `kappa`, together with the H5 nonzero endpoint parameters.

These are exactly the literal-H5/common-H hypotheses carried by the independent R6 review and the reviewed H9 fixed-shape classification. The reviewed R6 scaling normalization may be used to put the finite marked root at `u=1`; it does not delete a nonzero stratum.

The proof below is an exclusion inside this scope. It is not a claim that every JC2 corner has the H5 shape.

## 2. Common original row coordinates

Put

    s=m+n,
    h=mn,
    K=h-s,
    E=3s-2,
    I=6s+1=2E+5,
    ell0=6K+4,
    ell3=6K+1,
    p0=K+2/3.                                             (1)

For an original spectral row `P(u)t^ell`, write

    P(u)=u^q(u-1)^v sum_(r=0)^D a_r(u-1)^r.              (2)

The companion original-plane lemma derives (2) directly from

    x^a y^b=u^a t^(2a-b),

not from a disputed endpoint formula. At the finite endpoint

    a_r=[delta^r](1+delta)^(-q)F_ell(delta),              (3)

while at the polar endpoint, with `X=epsilon/(1-epsilon)`,

    sum_(r=0)^D a_r X^(D-r)
      =(1+X)^(v+D)B_ell(X/(1+X)).                        (4)

Thus both endpoint calculations recover coefficients of the SAME original row polynomial.

For `ell0` one computes

    D0=3E,       base0=0,       D0-E=2E.                 (5)

For `ell3` one computes

    D3=3E+4,     base3=0,       D3-E=2E+4=I-1.           (6)

Let

    a0 := a_E in row ell0,
    a3 := a_E in row ell3.                               (7)

These are two literal coefficients of the same original global defect row module.

## 3. All common source-free modes use the same global parameter

A complete source-free mode is the algebraic function

    C F^alpha                                                (8)

in an algebraic extension of the original function field. It is used only as a nuisance direction; it is never asserted to be a polynomial.

If its finite normalized order is

    d=3n-3m alpha,

then the SAME mode has polar normalized order exactly `2d`:

    delta^(3n) C F^alpha
       =C delta^d f^alpha,

    epsilon^(6n) C F^alpha
       =C epsilon^(2d) fbar^alpha.                       (9)

Hence endpoint resonance constants are not independent.

For any product of m complete modes with total finite order d, all nonlinear terms collapse to ONE direction

    delta^d f^(n-d/(3m))                                 (10)

and simultaneously to

    epsilon^(2d) fbar^(n-d/(3m)).                        (11)

Therefore arbitrarily early source-free modes and all their nonlinear products produce only one aggregate scalar at each total order.

At the first finite source order `d=E`, (10) has angular exponent

    m*(n-E/(3m))=K+2/3=p0,                               (12)

so the entire nuisance entering the first finite source coefficient is

    C H^p0.                                               (13)

The same nuisance is the polar total-order `2E` primary direction.

## 4. Finite source column from the original Jacobian

Use the original finite chart

    x=(1+delta)delta^(-6)z^2,
    y=delta^3/z,

and normalize `f=delta^(3m)F`, `g=delta^(3n)G`. Direct differentiation of the original plane Jacobian gives

    (3m f-delta f_delta)g_z
      -(3n g-delta g_delta)f_z
      =kappa delta^E.                                    (14)

Putting `tau=delta^(-1)`, `P=tau^(3m)f`, `Q=tau^(3n)g` turns this into

    J_(z,tau)(P,Q)=-kappa tau.                            (15)

After the complete source-free terms are separated, the first nonhomogeneous coefficient `phi tau^(2-3m)` satisfies

    3m H^m phi'-(2-3m)mH^(m-1)H'phi=kappa.               (16)

With

    R=mH^m phi,

this is

    3R'-2(H'/H)R=kappa.                                  (17)

The first source coefficient of the normalized defect `G^m-F^n` is

    H^K R.                                                (18)

On families A and B, rationality plus (17) force R to have no finite poles, to vanish at every distinct root of H, and to have degree four. No explicit family Omega polynomial is involved.

Let `r4` be its leading coefficient. The monic formal branch `H^(2/3)` solves the homogeneous equation. Descending at infinity in (17) gives

    R-r4 H^(2/3)=-(kappa/9)z+O(1).                       (19)

Therefore, with

    h3=[z^ell3]H^p0,                                     (20)

one has

    [z^ell0]H^K R=r4,

    [z^ell3]H^K R=r4*h3-kappa/9.                         (21)

Including the arbitrary nuisance (13), the MOST GENERAL two finite first-source coordinates are

    (a0,a3)_finite
      =(r4+C,
        (r4+C)h3-kappa/9).                               (22)

This already retains every earlier complete mode and every nonlinear product through the single aggregate scalar C.

## 5. Polar image through the selected coordinate

At the polar endpoint the complete homogeneous mode at order e is

    C_e epsilon^e fbar^((6n-e)/(6m)).                    (23)

Its leading angular factor is

    lambda_c^(3n-e/2),
    lambda_c=(z-c)^2(z-4c)/z.                            (24)

Since `lambda_c` has odd divisor orders at `z=0` and `z=4c`, an actual rational homogeneous coefficient can occur only for even e. Thus after the total order `2E`, the next possible one is `2E+2`.

At total polar order `2E`, every nonlinear product of all earlier modes collapses by (11) to one complete direction with exponent `p0/m`. Its critical-row coordinate is its aggregate scalar, while its deficit-three coordinate must be computed with the FULL Mobius reversal.

For the size-m spectral deficits 1,2,3, the exact row degrees are

    d1=1,       d2=3,       d3=4.                         (25)

Writing their reversals as `Q1,Q2,Q3`, the three deficit-three terms of the complete power become after stripping `X^(2E)`

    Q3,
    Q2 Q1,
    (1+X)Q1^3.                                           (26)

The final outer factor in the cubic term is the contribution omitted in the disputed Omega proof. Its selected `X^4` coefficient is essential. The complete selected coefficient is exactly

    h3=[z^ell3]H^p0.                                     (27)

Hence the ENTIRE primary polar image, including every nonlinear product of earlier modes, is

    C0*(1,h3)                                             (28)

for one aggregate scalar `C0` determined by the same original `F,G`.

The next even mode begins at order `2E+2`, has top spectral degree `ell0-2`, and reaches `ell3` only through deficit one. Exact reversal gives after stripping `X^(2E)`

    X^2 Q1(X),

which has degree at most three. It therefore has zero coefficient in the selected residual `X^4` slot. It also cannot reach `ell0`. Every later mode has top spectral degree at most `ell3-1`.

Finally, the direct polar source begins at order

    I=2E+5.                                               (29)

But `a3` is recovered at reversed order `I-1`, so the direct source cannot contribute to it. Its spectral top is `ell3`, so it cannot contribute to `ell0` either.

Therefore, through the two selected common coordinates, the entire polar side has the form

    (a0,a3)_polar=C0*(1,h3).                              (30)

No secondary mode, later mode, or direct source alters these two entries.

## 6. Corrected dual and contradiction

Define

    Lambda(a0,a3)=a3-h3*a0.                              (31)

Because (7) are COMMON original row coefficients, the finite and polar calculations must give the same value of Lambda.

From (22),

    Lambda_finite=-kappa/9.                               (32)

From (30),

    Lambda_polar=0.                                       (33)

Hence

    kappa=0.                                              (34)

This contradicts the H5 nonzero-source hypothesis.

### Theorem A/B — AUTHOR PROOF

Under the exact literal-H5 hypotheses of section 1, there is no nonzero-source solution on either

    A: n=4m-1,

or

    B: 2n=5m-1.                                          (35)

The proof does not divide by `r4`, `A1`, beta, either root of the A quadratic, or any unspecified coefficient. It retains all zero strata. The two family-A conjugate roots are therefore covered simultaneously.

The result does not rely on the old family-specific `Omega_A` or `Omega_B`; those formulas are discarded.

## 7. Arithmetic labels and small cases

The reviewed H9 fixed-shape classification states, at its explicit conditional H5 scope, that every surviving coprime H5 case belongs to one of

    A: n=4m-1,
    B: 2n=5m-1,
    C: n=3m-1.                                            (36)

It also independently excludes `(m,n)=(2,3)` at that scope.

The permitted arithmetic is explicit:

- A: `m>=2`; `gcd(m,4m-1)=1`; smallest label `(2,7)`.
- B: integrality forces m odd; with `m>1`, `m>=3`; any common divisor of m and n divides `2n-5m=-1`; smallest label `(3,7)`.
- C: `m>=2`; `gcd(m,3m-1)=1`; smallest label `(2,5)`.

The families are pairwise disjoint in the permitted range:

- A=C would force `m=0`;
- B=C would force `m=1`;
- A=B would force `3m=1`.

Thus no small/intersection label is silently dropped.

The exact fixed-case checker additionally replays the corrected dual at `(2,7)` for BOTH roots of `2b^2-5b+5` and at `(3,7)` for family B; all give the source discrepancy `-kappa/9`. These computations are controls, not the universal proof.

## 8. Composition with reviewed family C

The independent Opus review

    controller-uniform/reviews/r7-h10-family-c-three-notes-opus.md

has verdict CONDITIONAL-PASS and proves, under its stated hypotheses (A),(C),(D),

    n=3m-1 is empty for every m>=2.                        (37)

Its transfer to the exact R6 two-endpoint system is additionally conditional on the independently reviewed R6 hypotheses (H1)-(H3). None of its unsupported general positive-defect machinery is needed for (37).

Consequently, combining:

1. the reviewed H9 necessary classification (36) and its `(2,3)` exclusion;
2. the present AUTHOR PROOF excluding A and B;
3. the independently reviewed family-C exclusion (37);
4. the independently reviewed R6 equivalence between the literal two-window system and the complete marked H5 Keller identity;

closes the H5 fixed-shape two-endpoint mission **conditional on those explicitly inherited H5 hypotheses**, pending independent review of the new A/B proof.

No unrestricted H9, H10, or JC2 theorem is promoted here.

## 9. Adversarial controls

The proof survives the named hostile controls for specific reasons:

- The critical six-overlap source is resonant: accepted. The dual uses two rows and annihilates the full primary resonance instead of counting six equations against five parameters.
- Formal nonterminating source germs exist: accepted. Complete powers are used only as algebraic nuisance directions, never called global polynomials.
- Full marked contact relaxations can be nonempty: accepted. The contradiction uses the homogeneous windows and common original row coefficients, exactly the rows those controls fail.
- The false mod-three global lift argument is not used. All row transfer comes from original plane monomials.
- Zero-source compositions have `kappa=0` and are not excluded by any intermediate step; the final contradiction uses precisely `kappa!=0`.
- Fixed-pair checks are never used for the universal quantifier.

## 10. Independent replay files

Core author-proof files on this branch:

- `r9-04-original-plane-row-transfer-gpt-5-6-sol-20260915.md`;
- `r9-04-complete-mode-quotient-dual-gpt-5-6-sol-20260915.md`;
- `r9-04-finite-source-column-gpt-5-6-sol-20260915.md`;
- `r9-04-same-global-mode-order-link-gpt-5-6-sol-20260915.md`.

Executable controls:

- `check_r9_04_h5_repair_original_plane.py`: 11,889 exact checks in the recorded worker run, no Groebner basis;
- `check_r9_04_h5_family_dual_regressions.py`: exact `(2,7)` both-A-root and `(3,7)` dual controls.

The first brute-force high-degree expansion attempt exceeded the worker cap and is honestly preserved in `r9-04-failed-heavy-expansion-check-gpt-5-6-sol-20260915.md`; no result from it is evidence.

## Persistence decision

**FOLLOW THROUGH TO INTEGRATION / H10 EXTRACTION.** The requested A/B mathematical contradiction has an independently replayable author proof. The next branch-local action is to extract the precise reusable positive-lag theorem for H10 and write an integration proposal without editing shared dashboards or main.
