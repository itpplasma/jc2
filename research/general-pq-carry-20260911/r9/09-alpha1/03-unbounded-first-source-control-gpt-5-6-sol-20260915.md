# R9-09 lemma B: no depth-uniform bounded v-row prefix in the a=e=1 alpha=1 family

Status: AUTHOR PROOF on this worker branch; not registered. This independently reconstructs the negative mechanism advertised by the unregistered `r8-alpha1-long-prefix-control-gpt-6-astra-pro-20260916.md`.

Use `B` for chart depth. Work in the physical source fiber `sigma=tau=1`; failure of a bounded-prefix strategy already on this fiber is enough to refute that strategy as a universal proof.

## Arithmetic family

Assume `a=e=1`, `B>=4`, and the alpha=1 central arithmetic. Then

    P=1, K=B-1, c=B-2, L=Bc,
    R=BQ+1, m=(B-1)Q+1, n=cR.                            (B1)

Reverse the tied face with `z=r^Q v^R` as

    F0=r v U(z),   G0=r^c V(z),
    U(0)=u, V(0)=w, chi=-cuw !=0.                        (B2)

The face identity is

    J(F0,G0)=chi*r^c.                                    (B3)

Let `ell>=1` be the least index for which either `U_ell` or `V_ell` is nonzero.

## Lemma B1: both first nonconstant coefficients are nonzero

The coefficient of `z^ell` in (B3) gives

    (ell*m-c) u V_ell = (ell*n+c) w U_ell.               (B4)

Since `m>c` for the admissible family, both integer multipliers are nonzero. Therefore minimality of `ell` implies

    U_ell !=0 and V_ell !=0.                              (B5)

### Proof

Direct differentiation of (B2) gives

    -c U V + z(m U V' - n U' V)=chi.

At the first positive index all convolution terms involving two positive indices vanish, yielding (B4). If one of `U_ell,V_ell` vanished, so would the other, contradicting minimality. QED.

## Lemma B2: an exact full-support control with arbitrarily late first residual row

Define

    F*=F0+u v(v+1),
    G*=G0+w((r+v+1)^c-r^c).                              (B6)

These corrections lie strictly below the tied face: the F correction has r-degree zero and v-degree <=2; the G correction has r-degree <=c-1 and v-degree <=c after cancellation of `r^c`. Hence all face ties, including zeros, remain untouched.

Let

    D*=J(F*,G*)-chi(r+v+1)^c.

Then

    ord_v D* = ell R.                                     (B7)

Thus every COMPLETE coefficient row `[v^h]D*=0` for `0<=h<ell R`, not merely selected monomials, while `D*` is nonzero.

### Proof

Put `Flow=u r v`, `Glow=w r^c`, `DeltaF=u v(v+1)`, and `DeltaG=w((r+v+1)^c-r^c)`. One checks directly

    J(Flow+DeltaF, Glow+DeltaG)=chi(r+v+1)^c.

Subtracting this identity and using (B3) yields the exact residual formula

    D*=J(F0-Flow,DeltaG)+J(DeltaF,G0-Glow).               (B8)

By minimality of `ell`, `F0-Flow` starts at v-degree `1+ell R` and `G0-Glow` starts at v-degree `ell R`; differentiation in v lowers degree by one, so no row below `ell R` occurs. At the first possible row direct differentiation gives

    [v^(ell R)]D* =
      -u(c+ell Q)V_ell r^(c+ell Q-1)
      -c w(1+ell R)U_ell r^(1+ell Q)
         ((r+1)^(c-1)-r^(c-1)).                          (B9)

The coefficient of `r^(c+ell Q-1)`, after using (B4), is

    -w U_ell * [
      (c+ell Q)(ell n+c)/(ell m-c)
      + c(c-1)(1+ell R) ].                               (B10)

Every rational factor inside brackets is positive as an ordinary rational number for the positive integer label parameters; hence the bracket is a nonzero rational scalar in characteristic zero. By (B5), (B10) is nonzero. Therefore the first residual row is exactly `ell R`, proving (B7). QED.

## Consequence

Already for the `B=4,K=3,a=e=1` label, admissible `Q` is unbounded and `R=4Q+1`. Therefore no argument that inspects a v-row prefix bounded independently of Q can exclude all completions: the exact controls (B6) pass every row before `ell R` while preserving the full face support. The same statement holds for the wider a=e=1 family whenever an actual profile exists.

This does NOT construct a completion: (B9) proves the control eventually fails. It proves only that the universal mission cannot be closed by a bounded row prefix.

## Route decision

PIVOT TO FALLBACK B for the unrestricted family. The first unavoidable source/compatibility order may migrate linearly with Q, so the next target is an order-by-order recurrence or finite relative module whose definition is uniform in `(B,Q)`, not a fixed row cutoff. The `B=8` certificates remain calibrations for the shape of such a recurrence.
