# Universal t-independent digit closure for every beta

12 September 2026. AUTHOR PROOF with exact bounded replay. Original unrestricted
plane JC2 remains OPEN.

This closes one full family-level slice of the arbitrary-(p,q) producer problem
for every beta at least 2. It does not address t-dependent digits, endpoints,
or plane descent.

## 1. Statement

Let

    D = t^beta + d(x),   beta >= 2,
    A = D^p + sum_{h=0}^{p-2} C_h(x) D^h,

and let every effective Magnus coefficient a_r be a constant in C. Put u = D^-1
and form the formal block series

    Phi(u) = sum_r a_r u^(-r)
        (1 + sum_{h=0}^{p-2} C_h(x) u^(p-h))^(r/p)
      = sum_k F_k u^k.

Every F_k belongs to C[x], hence has t-degree zero. Since D is monic in t,
Euclidean normalization leaves it unchanged for every beta:

    R_k = F_k.                                                   (1)

The full D-adic boundary syzygy gives, mode by mode and with no specialization
of the a_r,

    F_p = -(1/p) sum_{h=1}^{p-2} h C_h F_h.                     (2)

Therefore

    R_1 = ... = R_(p-1) = 0  ==>  R_p = 0.                     (3)

In fact R_(p-1) = 0 is unnecessary in (3). For p=2, the sum is empty, so
R_2 = 0 identically on this slice.

## 2. Frontier effect

The actual normalized tail requires R_p = sigma t + rho with sigma nonzero.
Thus no branch with a nonzero scalar carrier can have all approximate-root digits
independent of t for any beta at least 2. This conclusion is uniform in p and q,
in the moving polynomial d(x), in all effective Magnus zero strata, and in all
digit zero strata.

The argument is a direct consequence of the exact full-remainder boundary
syzygy; it does not infer anything from leading D-degree and does not discard
later tails. The source-compatible t-dependent digit families remain separate
and are tested by the moving-D controls.

## 3. Scope and non-claims

This is a coefficient-field/approximate-root family theorem. It does not
construct an actual Keller pair, prove source-root endpoint compatibility, or
establish original-plane polynomial descent. It is not a proof of JC2 and does
not close the arbitrary producer outside the stated t-independent beta>=2 slice.

Replay: `check_beta2_t_independent_digit_closure.py`.
