# R9-05: complete coefficient-ring presentation and all-rank source criterion

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION; registration and independent review pending.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## Purpose

This note reconstructs the complete H10 endpoint/residual presentation without choosing independent endpoint gauges and without passing to a generic numerical fibre. It uses the registered translated bridge only for the finite support and exact inverse-image source marks. It makes no emptiness claim.

The construction deliberately keeps the raw translated `G` coefficient variables. Root-projection modes, homogeneous completion columns, and low/high endpoint constants are optional changes of coordinates on suitable strata; they are not used to define the universal presentation.

## 1. Fixed corner and coefficient base

Fix an admissible marked H6 corner with

    rho>h>=1, gcd(rho,h)=1, 1<m<n, gcd(m,n)=1,
    U,V>0,

and all of its H6 face/root/multiplicity data. Apply the registered translated bridge

    x=1+u*t^rho, y=t^-h.

For size `r=m,n` the translated support lies in the finite cone

    0<=i<=rU,
    rho*i-h*rV <= j <= rho*i,
    j == rho*i (mod h).                                  (1)

Let `S_F,S_G` be these finite monomial sets for sizes `m,n`.

Introduce variables for

- every coefficient `f_alpha`, `alpha in S_F`;
- all common-face/root parameters needed to write the prescribed H6 starting face and its multiplicities;
- the nonzero face scalars, `kappa`, and inverse variables enforcing the repository's nonvanishing hypotheses.

Let `A0` be the resulting polynomial ring over `C`, localized only by the explicitly required nonzero scalars via inverse variables. Let `I_F` contain **all F-only equations**: the translated inverse-binomial source zero marks, the prescribed starting face, highest-y row, endpoint coefficients, rectangle/strip marks transported by CP(5), and whichever precisely stated H9-alternative equations are being assumed on this corner. No `G` coefficient is eliminated here.

Put

    A=A0/I_F.                                             (2)

This is the coefficient ring of the full parameter family of admissible `F` data under the stated H9 branch. It is generally reducible and nonreduced. No fraction field is taken.

## 2. Raw G variables and every source mark

Write

    G=sum_(beta in S_G) g_beta u^(beta_u)t^(beta_t).       (3)

The original polynomial source marks for `Q` become, by the inverse binomial transform of the reviewed bridge, a finite affine-linear system in the SAME variables `g_beta`:

    B g = d.                                               (4)

Here the entries of `B` are integers/binomial coefficients and `d` belongs to the base ring `A`: prescribed starting-face coefficients such as `a_n R^n`, the full translated highest-y row, bottom coefficient `tau_n`, internal face zeros, and every other marked coefficient are retained in `d`. Although `d` can be nonlinear in the common-face parameters, equation (4) is linear in `g`.

This is the first key point: no endpoint coefficient is declared an independent gauge. Any relation between the upper and lower endpoint data already present in one polynomial remains present because both are equations on the same vector `g`.

## 3. Complete Jacobian block

For a monomial `f_(p,i) u^p t^i` of `F` and `g_(q,j)u^q t^j` of `G`, its contribution to

    J_(u,t)(F,G)=F_u G_t-F_t G_u

at row `(p+q-1,i+j-1)` is

    (p*j-i*q) f_(p,i) g_(q,j).                            (5)

Therefore every coefficient of `J(F,G)` is `A`-linear in the vector `g`. Let

    L_F g = s_kappa                                       (6)

be the finite system containing **every** possible `(u,t)` row in the Minkowski sum of the two finite supports, with

    s_kappa = coefficient vector of -h*kappa*t^(rho-h-1). (7)

Rows outside the single source monomial have right side zero. In particular (6) contains the entire negative block, every middle equation, the source row, the zero rows, and all upper rows. Nothing is discarded because an endpoint projection would later make it homogeneous.

Stack (4) and (6):

    P g = b,
    P = [ B ; L_F ],
    b = [ d ; s_kappa ].                                  (8)

All entries lie in the same coefficient ring `A`. This is the **complete endpoint/residual presentation**.

## 4. Exact equivalence to the marked translated Keller system

**Lemma 1.** For every geometric point `xi: A -> K` into an algebraically closed field extension of `C`, solutions of

    P(xi) g = b(xi)                                       (9)

are in bijection with translated Laurent polynomials `G` having exactly the fixed size-`n` source support/marks and satisfying the complete monomial Jacobian equation with `F(xi)`.

**Proof.** Equation (4) is exactly the invertible inverse-binomial mark transport of the registered bridge, so it is equivalent to all original `Q` coefficient marks. Equation (6) is coefficientwise equality of the finite Laurent polynomials `J(F,G)` and `-h*kappa*t^(rho-h-1)`. Conversely any marked translated pair supplies its raw coefficient vector and satisfies both blocks. No division or rank assumption is used. QED.

Together with the registered converse reconstruction of the translated bridge, (9) is therefore equivalent to the original marked polynomial pair on this fixed corner/H9 branch.

## 5. Where completion columns and nonlinear forcing live

Suppose on some locally closed rank stratum of `B` one solves a pivot block of (4), writing

    g = g_part(F,face data)+K_B(F) c.                     (10)

Then (6) becomes

    (L_F K_B)c = s_kappa-L_F g_part.                      (11)

The columns of `K_B` are the **homogeneous completion columns**. The term `s_kappa` is the actual Jacobian source. The term `-L_F g_part` is the **earlier nonlinear forcing**, because `g_part` contains the prescribed common-power face and endpoint data. Equation (11) is exactly the desired split, but it is derived from (8), not postulated.

Different pivots or root-projection bases can change `(g_part,K_B,c)` while leaving (8) invariant. Thus source-lag or cokernel calculations made after such a split are valid only on the stated stratum and must be pulled back to (8) before a universal conclusion.

## 6. All-rank source-membership criterion

Let `N=|S_G|` and let `r` range from `0` to `min(N,number of rows of P)`. Write

    Pplus=[P | b].                                        (12)

For a matrix `M`, let `I_k(M)` denote the ideal of all `k x k` minors, with `I_0(M)=A`.

At a geometric point `xi`, the complete system is solvable exactly when

    rank P(xi)=rank Pplus(xi).                             (13)

Hence the rank-`r` solvable locus is cut out by

    I_(r+1)(P)=0,
    I_(r+1)(Pplus)=0,
    I_r(P) != 0                                           (14)

inside `Spec A`. This statement includes rank drop, collisions and nonreduced base structure; only the final geometric-point test passes to residue fields.

**Lemma 2 (exact saturation criterion).** The rank-`r` solvable locus is empty iff

    1 in ( I_(r+1)(P)+I_(r+1)(Pplus) ) : I_r(P)^infinity (15)

in `A`, equivalently after pulling back to `A0` and adjoining `I_F`.

**Proof.** The saturation by `I_r(P)` removes exactly the closed locus where every `r` minor vanishes. The remaining closed equations are exactly (14). Hilbert's Nullstellensatz over `C` gives emptiness of the geometric locus iff the saturated ideal is the unit ideal after the already explicit nonzero-scalar localizations. This is a finite algebraic criterion; no generic-rank step occurs. QED.

If one does not invert `kappa` but instead keeps the open Keller condition `kappa!=0`, the same statement may be recorded without localization as a certificate

    kappa^N in I_F + I_(r+1)(P)+I_(r+1)(Pplus)
                  after saturation by I_r(P)              (16)

for some finite `N`; conversely such a certificate excludes that rank stratum on `kappa!=0`. This is the precise form of the `kappa^N` fallback proposed in the R9 mission.

## 7. Universal H10 rephrasing

For the fixed marked corner and exact H9 branch, H10 is equivalent to proving (15), or (16) with `kappa` retained, for **every possible rank r** of the complete matrix (8). The universal H10 mission is then the finite-but-parameterized assertion that these certificates can be constructed for every admissible corner and terminate uniformly or by a strictly decreasing marked reduction.

This formulation does not itself produce those certificates. It prevents three invalid shortcuts:

1. maximal rank at a generic `F` does not control special fibres;
2. a one-row left functional on an endpoint-projected matrix does not prove source nonmembership in (8) unless its stratum and pullback are checked;
3. collision and nonreduced strata are not lost, because they live in `Spec A` before any field-of-fractions passage.

## 8. Relation to the bottom affine moment

The independently reconstructed bottom moment in `01-bottom-affine-moment-independent-gpt-5-6-sol-20260915.md` is an `A`-linear functional of the raw `g` after adjoining the finite scalar root and finitely many coefficients of the formal unit power `F^q`. Its derivative has forced nonzero source `h*kappa*tau_m^q`. Therefore it supplies an additional exact consequence of (8), but not by itself a left annihilator of `P`: the remaining task is to couple this bottom functional to the finite-end sourced primitive/rows on the same raw coefficient variables.

## Persistence decision

**FOLLOW THROUGH.** Reason: the coefficient-ring problem and all-strata source-membership criterion are now exact without generic gauges. The next executable step is to express the reviewed finite-place source primitive/equality operator as a linear functional of the same raw `g_beta`, compare it with the bottom moment, and test whether their difference annihilates all homogeneous completion columns. If it does not, the recorded fallback is to use the determinantal saturation criterion (15) rather than a single functional.
