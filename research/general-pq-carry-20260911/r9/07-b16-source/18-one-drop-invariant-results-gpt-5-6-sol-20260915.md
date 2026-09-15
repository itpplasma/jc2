# R9-07 corrected one-active-drop invariant-fibre controls

Status: EXACT finite controls plus AUTHOR interpretation. No all-degree theorem is claimed.

Checker: `check_r9_07_gcd2_one_drop_invariant.py`.

## Lawful reduction

On the orbit slice

    q=y^d+y^(d-2)+m,
    d=2n+1>=5,                                            (1)

weighted parity gives

    b=B_d m,
    c=C_d,
    S_(2d)=K_d m^2+T_d.                                   (2)

The sparse exact reconstruction verifies these forms in the sampled degrees. The registered nonzero-axis coefficient is consistent with `K_d!=0` there.

Thus the top residual of any full one-drop solution fixes

    chi_res=m^2=-T_d/K_d.                                 (3)

The leading branch used by the quadratic algebra is

    theta^2=d/3,
    lambda=1/[4(1-2theta)],
    xi=(d-theta)/(2(2d-1)),                               (4)

and the conjugation `theta->-theta` covers the other branch. Hence

    psi0=(-3)^(2d-1) xi^2.                                (5)

The ACTUAL source fibre on this orbit slice is exactly

    C_d^(2d-1)
      = psi0 B_d^(2d-2) chi_res^(d-1).                    (6)

No representative equation `c=-3b` is imposed after setting the drop to one.

## Exact finite outcome

For each

    d=5,7,9,11,13,

all of `B_d,C_d,K_d` are nonzero and the exact field discrepancy

    Delta_d = C_d^(2d-1)
              - psi0 B_d^(2d-2) chi_res^(d-1)             (7)

is nonzero in

    K_d=Q[theta]/(theta^2-d/3).

The checker performs exact rational-pair arithmetic and finishes below one second in the executed run. Because a nonzero quadratic-field element remains nonzero under its conjugation, each sampled computation covers BOTH paired leading/source roots.

Therefore the actual fixed-invariant source fibre is absent on the one-active-drop gcd-two boundary in these five degrees. This conclusion is the corrected source statement; it supersedes the withdrawn interpretation of checkpoint 15.

## Prediction audit

Prediction 1 — PASS in every sample: `S_(2d)` is affine in `chi=m^2` and `K_d!=0`.

Prediction 2 — PASS: the top row fixes a unique `chi_res`.

Prediction 3 — PASS in every sample: the source invariant equality (6) fails exactly at `chi_res`.

Prediction 4 — PASS for nonvanishing; the reduced rational pairs are arithmetically large and do not expose a trustworthy low-degree closed form by inspection.

Prediction 5 — not triggered: no sampled `Delta_d` vanished.

## What this proves and what it does not

It proves five exact finite source-boundary exclusions. It does NOT prove the one-drop boundary uniformly in odd `d`, and it says nothing by itself about multi-drop gcd-two points or the gcd-one `m0!=0` sector.

The all-degree one-drop target has now been reduced to three scalar coefficient functionals of the one-mode high equation:

    B_d(theta), C_d(theta), chi_res(d,theta).

A uniform proof needs a recurrence/product formula for their combination (7), or a different algebraic argument proving (7) cannot vanish for legal `theta^2=d/3`.

## PERSISTENCE DECISION

FOLLOW THROUGH on a symbolic one-mode recurrence, with a hard stop if it merely reproduces the full coefficient recursion. In parallel, keep the main mission broader: even a uniform one-drop theorem would not close B16. If the scalar recurrence becomes intractable, preserve these exact exclusions and return to the general source relation-module/gcd-one lanes rather than over-invest in a boundary family.
