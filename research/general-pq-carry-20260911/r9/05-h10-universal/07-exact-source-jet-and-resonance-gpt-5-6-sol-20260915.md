# R9-05: first-source jet and resonance, with the polynomial-normalization scope made explicit

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION; corrected scope; registration and independent review pending.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## Scope correction

The first committed version of this note implicitly treated every higher homogeneous completion as a **global polynomial function of `F`**. That is not available universally: the reviewed H9/H10 machinery permits effective-root/fractional formal kernels, and subtracting their complete tails need not preserve polynomiality or the opposite endpoint. The repository explicitly forbids assigning an inherited marked endpoint to such a remainder.

Accordingly, the pure sourced ODE and polynomial jet theorem below are valid under the following stated hypothesis:

> **PN (polynomial/global normalization).** There exists a globally polynomial defect `Dtilde` obtained from `G^m-Lambda F^n` by subtracting commuting corrections that are actual global polynomial functions of `F` (or otherwise proved polynomial marked corrections), such that every spectral row above the first source row is removed and the source bracket is unchanged.

Without PN, equations (4)--(9) below remain valid for the corresponding **formal/local normalized coefficient**, but the inference that its coefficient `C(u)` is an actual polynomial carrying the opposite endpoint is not licensed. This is precisely the same-gauge lift gap left open at the end.

## 1. Setup under PN

Use the native marked H6 data

    J(F,G)=-h*kappa*t^(a-1),  a=rho-h>0,
    F=A_m R^m t^(mW)+lower,
    G=A_n R^n t^(nW)+lower,
    K=mn-m-n,
    L_*=K W+a.                                            (1)

Choose `Lambda` so the top terms cancel in

    Dcal=G^m-Lambda F^n.                                  (2)

Under PN write the first sourced row of the globally polynomial normalized defect as

    Dtilde=C(u)t^(L_*)+lower.                             (3)

## 2. Exact equality operator

Commuting subtraction preserves

    J(F,Dtilde)=m G^(m-1)J(F,G).                          (4)

At degree

    mW+L_*-1=(m-1)nW+a-1                                (5)

there is no higher `Dtilde` row. Coefficient comparison therefore gives

    m A_m R^(m-1)[L_* R'C-W R C']
      =-m h kappa A_n^(m-1)R^(n(m-1)),                   (6)

hence

    W R C'-L_* R'C=c_* R^(K+1),                          (7)
    c_*=h kappa A_n^(m-1)/A_m !=0.                       (8)

For a purely formal normalization, (7) is still the correct local equality operator for the normalized coefficient, but `C` must not be called a global polynomial without PN or an equivalent lift theorem.

## 3. Polynomial local valuation theorem under PN

Let `beta!=0` be a root of `R` of multiplicity `mu>0`. If `C` is polynomial, then:

- if `W=a mu`, equation (7) has **no polynomial solution**;
- if `W!=a mu`, every polynomial solution has

      ord_beta C=K mu+1,                                 (9)

  and that jet is forced nonzero.

Indeed the right side has order `(K+1)mu`; a nonresonant left term with `nu=ord_beta C` has order `mu+nu-1`, forcing `nu=Kmu+1`. Its leading scalar is

    W(Kmu+1)-L_*mu=W-a mu.                               (10)

If `W=a mu`, lower order would force the same forbidden `nu=Kmu+1`, higher order starts too late, and at exactly that order (10) vanishes, again starting too late. Thus the equality case is a logarithmic-resonance obstruction, not a cancellation loophole.

## 4. Same-row polynomial kernels cannot alter the jet

A polynomial homogeneous kernel `H` satisfies

    W R H'-L_*R'H=0,                                     (11)

so locally any nonzero rational kernel has order

    Kmu+a mu/W.                                           (12)

If `a mu/W=1`, the sourced polynomial equation is already impossible. If it is an integer greater than one, every polynomial kernel starts after the protected jet. If it lies strictly between zero and one, (12) is not an integer and no polynomial kernel has the protected order. Therefore under PN the `(Kmu+1)` jet is nonzero and invariant modulo all **polynomial same-row kernels**.

## 5. Deck degree floor under PN

With the native row minimum `i_min` of note 04, a polynomial coefficient carrying the protected jet has degree at least

    i_src=i_min+h(Kmu+1).                                (13)

Higher local-order polynomial additions cannot reduce this floor: a polynomial with exact divisibility `(u^h-lambda)^(Kmu+1)` has degree at least `h(Kmu+1)` after the fixed deck prefactor.

## 6. Conditional positive-lag consumer

If, in addition to PN, the **same global normalized defect** has every opposite-end order `<I` equal to zero, then `Lag>0` from note 04 is contradictory. The protected source jet forces an opposite term at normalized order at most

    R_opp=mn M1+B L_*-A i_src < I.                       (14)

This is a rigorous consumer only under the same global normalization. It does not authorize separate endpoint gauges.

## First gap after correction

The missing positive-lag theorem is now sharply identified:

> prove PN (or a replacement giving the same polynomial source jet) for the actual H9 alternative **with the same opposite endpoint**, or derive the protected source class directly in the raw complete matrix of notes 02/05 without subtracting fractional/formal kernels.

The universal `Lag<=0` sector is unaffected and still requires the exhaustive stacked/determinantal route.

## Persistence decision

**PIVOT the positive-lag lane to the raw-matrix formulation; retain FALLBACK B universally.** Reason: the resonance calculation is correct at polynomial-normalization scope, but universal PN is not established and cannot be smuggled in through formal effective-root subtraction. The next executable step is to express the first-source jet as a left functional on the raw stacked presentation, where no remainder inherits an endpoint by assumption.
