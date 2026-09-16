# R9-07 CRITICAL repair: one-drop scaling does not preserve `c=-3b`

Status: FAILED INFERENCE / SCOPE REPAIR. This checkpoint invalidates the claimed actual-source interpretation of checkpoints 12 and 15. The finite checker remains a correct computation on its stated algebraic slice, but that slice is not the normalized B16 source fibre after setting the drop to one.

## The error

On the one-active-drop family let the drop coefficient be `u` of weight two. The monic-preserving weighted action is

    u -> t^2 u,
    m -> t^d m,
    b -> t^p b,
    c -> t^(p-1)c,
    p=2d-1.                                                (1)

At the ACTUAL source representative one has

    b=xi^2,
    c=-3b.                                                 (2)

But after a nontrivial scaling,

    c_t/b_t = (c/b)/t = -3/t.                             (3)

Therefore choosing `t` so that `u_t=1` does NOT preserve `c=-3b` unless that scaling happens to have `t=1`.

The invariant preserved by (1) is instead

    psi=c^p/b^(p-1)=psi0=(-3)^p xi^2.                     (4)

Checkpoints 12 and 15 normalized `u=1` and then imposed `c=-3b`. That combines two gauge choices using only one scaling parameter and is unjustified.

## Consequence for the finite checker

`check_r9_07_gcd2_one_drop_sparse.py` exactly proves what it computes:
for `u=1`, the additional algebraic slice `c=-3b` has nonzero top residual at the sampled odd degrees. It does NOT prove that the actual fixed-invariant fibre (4) is empty there.

Accordingly:

- the finite nonzero values from checkpoint 15 are withdrawn as B16/source evidence;
- no all-degree conjecture is inferred from them;
- the timeout and sparse-arithmetic implementation facts remain valid workflow controls only.

No earlier fixed-source result before checkpoint 12 is affected: the exact dictionary, `psi` fibre, scaling quotient, zero-source norm reconstruction, origin jet at the actual representative, and gcd-two source section in checkpoint 09 were all derived without first setting an unrelated coefficient to one.

## Correct one-drop source target

Weighted homogeneity gives, with `d=2n+1`,

    b=B_d * m * u^n,
    c=C_d * u^(2n).                                       (5)

The correct fixed-source condition on this orbit is

    (C_d u^(2n))^p
      = psi0 (B_d m u^n)^(p-1).                           (6)

Since `p-1=4n`, the powers of `u` are

    left:  2n p = 2n(4n+1),
    right: n(p-1)=4n^2,

so (6) simplifies, on `u!=0`, to

    C_d^p * u^(2n)
      = psi0 * B_d^(p-1) * m^(p-1).                      (7)

Equivalently, with the scale-invariant one-drop parameter

    rho = m^2/u^d,

one must rewrite (7) together with the residual equation without making a second gauge choice. The unsquared representative equation (2) may be imposed only before using the scaling action, not after `u=1`.

## Repair strategy

There are two safe options:

1. stay in the ACTUAL representative (2), retain `u` as a variable, and use `b=xi^2,c=-3xi^2` to determine the allowed monomials;
2. set `u=1`, but impose only the invariant equation (4)/(7), keeping the resulting finite set of possible `m` values and both root branches.

Option 2 is computationally cleaner and exactly matches the fibre target from checkpoint 02.

## PERSISTENCE DECISION

PIVOT TO THE INVARIANT ONE-DROP FIBRE. Reason: the previous finite source interpretation used two incompatible normalizations. Next executable step: on the `u=1` high reconstruction compute `B_d,C_d` and the residual polynomial in `rho=m^2`; impose the invariant equation `C_d^p=psi0 (B_d m)^(p-1)` rather than `C_d=-3B_dm`, and test/derive the resulting polynomial gcd with every root retained. No conclusion from checkpoints 12/15 is used until this repair is implemented.
