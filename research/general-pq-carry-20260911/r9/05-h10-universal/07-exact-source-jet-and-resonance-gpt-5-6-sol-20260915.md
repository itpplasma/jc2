# R9-05: exact first-source jet and the resonance exclusion

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION; registration and independent review pending.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. Setup

Use the native marked H6 data and notation of note 04:

    J(F,G)=-h*kappa*t^(a-1),  a=rho-h>0,
    F=A_m R^m t^(mW)+lower,
    G=A_n R^n t^(nW)+lower,
    K=mn-m-n,
    L_*=K W+a.                                            (1)

Choose `Lambda` so the top term cancels in

    Dcal=G^m-Lambda F^n.                                  (2)

Subtract the exact higher homogeneous completion terms that are functions of `F`; they commute with `F` identically. Denote the resulting defect by `Dtilde`. Its first sourced spectral row is `L_*` by note 04. Write

    Dtilde=C(u)t^(L_*)+lower                              (3)

at that stage.

No opposite-end assumption is used in this note.

## 2. Exact equality operator at the sourced row

The bracket identity survives every commuting subtraction:

    J(F,Dtilde)=J(F,Dcal)=m G^(m-1) J(F,G).               (4)

At `t` degree

    mW+L_*-1=(m-1)nW+a-1,                                (5)

only the top row of `F`, the row (3), the top row of `G^(m-1)` and the explicit source can contribute, because every higher row of `Dtilde` has been removed.

Using the convention `J(F,D)=F_u D_t-F_t D_u`, coefficient comparison gives

    m A_m R^(m-1) [ L_* R' C-W R C' ]
      = -m h kappa A_n^(m-1) R^(n(m-1)).                 (6)

Since

    n(m-1)-(m-1)=mn-m-n+1=K+1,                           (7)

we obtain the exact first-source ODE

    W R C'-L_* R' C
      = c_* R^(K+1),                                     (8)

where

    c_* = h kappa A_n^(m-1)/A_m !=0.                     (9)

This is the complete coefficient equation at the first sourced defect row; no leading-coefficient heuristic is used.

## 3. Local valuation theorem

Let `beta!=0` be a root of `R` of multiplicity `mu>0`; put `x=u-beta` and

    R=r x^mu+O(x^(mu+1)),  r!=0.                         (10)

Let `nu=ord_beta C` for a polynomial solution `C`.

If the leading factor in the left side of (8) does not cancel, its order is

    mu+nu-1,                                              (11)

while the right side has order

    (K+1)mu.                                              (12)

Therefore necessarily

    nu=K mu+1.                                            (13)

At that order the leading scalar multiplying the first nonzero coefficient of `C` is

    W(K mu+1)-L_* mu
      =W-a mu.                                            (14)

### Theorem 1 — exact resonance alternative

At every nonzero root of multiplicity `mu`:

1. if `W=a mu`, equation (8) has **no polynomial solution**;
2. if `W!=a mu`, every polynomial solution satisfies

       ord_beta C=K mu+1,                                (15)

   and its `(K mu+1)`-jet is forced nonzero by `c_*`.

### Proof

If `W!=a mu`, (11)--(14) force (15) and determine a nonzero leading coefficient because the right side of (8) has nonzero leading coefficient.

Suppose `W=a mu`. If `nu<K mu+1`, equality of orders would require the coefficient of the earlier left term to vanish:

    W nu=L_* mu.

Using `L_*=KW+a` and `a mu=W` gives `nu=K mu+1`, contradiction. If `nu>K mu+1`, the left side starts strictly later than the nonzero right side. At `nu=K mu+1`, (14) is zero, so the left side again starts later than the right side. All possibilities are impossible. QED.

Thus the equality `W=a mu` is not a cancellation loophole; it is a local logarithmic resonance obstruction.

## 4. Homogeneous kernels cannot alter the forced jet

A homogeneous addition `H(u)t^(L_*)` at this row satisfies

    W R H'-L_* R'H=0.                                    (16)

Locally at `beta`, any nonzero rational solution has order

    ord_beta H=L_* mu/W
                 =K mu+a mu/W.                           (17)

For a polynomial homogeneous kernel this order must be a nonnegative integer.

- If `a mu/W=1`, Theorem 1 already excludes the sourced equation.
- If `a mu/W>1`, every polynomial kernel vanishes to order at least `K mu+2` and cannot change the forced `(K mu+1)` jet.
- If `0<a mu/W<1`, the displayed order cannot differ from `K mu` by a positive integer; hence no polynomial kernel has order `K mu+1`.

Therefore, whenever (8) is polynomially soluble, the recovered coordinate

    jet_(beta,K mu+1)(C)                                 (18)

is well defined modulo **all polynomial homogeneous kernels** and is nonzero.

This is the exact finite-end source coordinate needed by the source-lag route. It is stronger than merely knowing the index `K mu+1`: its coefficient is protected against same-row homogeneous completion.

## 5. Deck/global degree consequence

On a native deck row, let `i_min` be the minimum `u` exponent from note 04. A polynomial coefficient with the protected local jet (18) is divisible in the deck variable by

    u^i_min (u^h-lambda)^(K mu+1)                        (19)

up to a factor nonzero at the selected root. Consequently it has global `u` degree at least

    i_src=i_min+h(K mu+1).                               (20)

Adding a term of higher local order cannot reduce this lower bound: a nonzero polynomial divisible by `(u^h-lambda)^(K mu+1)` and not by the next power has degree at least `h(K mu+1)` after the fixed `u^i_min` factor.

Equation (20) is therefore an invariant degree floor attached to the nonzero source jet, not merely the highest degree of one arbitrarily chosen basis vector.

## 6. Positive-lag consumer

In the opposite-end notation of note 04, the degree floor (20) has normalized distance

    R_opp=mn M1+B L_*-A i_src,                            (21)

and `Lag=I-R_opp`.

If an exact global normalization of the defect by commuting `F`-functions has already imposed that every opposite-end coefficient of normalized order `<I` vanishes, then `Lag>0` contradicts Theorem 1 and (20): the protected nonzero source jet forces a monomial at normalized order at most `R_opp<I`.

This is a rigorous **conditional positive-lag consumer**. The condition is important: independently choosing finite-end and opposite-end homogeneous gauges is forbidden. Universal H10 still needs to prove that the same global commuting normalization has the required opposite-end vanishing, or else work with the full stack of note 05.

## Persistence decision

**FOLLOW THROUGH for the positive-lag subroute; keep FALLBACK B for universal H10.** Reason: the finite source coordinate and the dangerous equality resonance are now exact and kernel-stable. The remaining positive-lag issue is same-gauge two-end normalization, not local source cancellation. Nonpositive-lag corners remain untouched and still require the exhaustive stacked/determinantal route.
