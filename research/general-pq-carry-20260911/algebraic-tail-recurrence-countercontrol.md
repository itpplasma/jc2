# Algebraic tail recurrence does not force vanishing

12 September 2026. AUTHOR PROOF with exact SymPy replay; original unrestricted
plane JC2 remains OPEN.

## Statement

Let (K=mathbb C(z)), let (Ain K[t]) be monic of degree (n=eta p), and
let

    S = sum_r a_r A^(r/p)

be a finite Magnus expression on one algebraic branch. Since (S) belongs to
(K(t,A^{1/p})), it is algebraic over (K(t)) of degree at most (p). The
vectors (S,partial_tS,ldots,partial_t^pS) are therefore linearly
dependent over (K(t)). After clearing denominators, some nonzero operator

    L = sum_(j=0)^d P_j(z,t) partial_t^j,
    d <= p,

with (P_jin K[t]) annihilates (S).

If (P_j=sum_l p_(j,l)(z)t^l) and

    S = B + sum_(N>=N0) T_N(z)t^(-N),

then, for all sufficiently large (N), comparison of the negative Laurent
coefficient of (L(S)) gives

    sum_(j,l) p_(j,l)(z)
      (-N-l+j)_(under j) T_(N+l-j)(z) = 0.              (1)

The polynomial part (B) contributes only finitely many nonnegative powers,
which is why the recurrence is asserted only in the tail.

## Exact hostile control

Take

    A=t^(beta*p)+c,       S=A^(1/p),       c != 0.

Then

    S=t^beta (1+c t^(-beta*p))^(1/p)

has infinitely many nonzero negative Laurent coefficients

    [t^(-beta*(p*j-1))]S
      = binom(1/p,j)c^j,       j>=1.                     (2)

They are constants in the coefficient variable, hence lie in the trivial
source-character class and are regular at both coefficient-field ends. They
nevertheless satisfy the first-order algebraic differential equation

    (t^(beta*p)+c) partial_t S - beta*t^(beta*p-1)S = 0.  (3)

Thus a finite differential recurrence, even together with source covariance
and two-ended coefficient regularity, does not force the remaining trivial
character coefficients to vanish.

This control is not a Keller pair and does not satisfy the prescribed scalar
carrier. It falsifies only the implication

    finite algebraic recurrence + source character
      => vanishing of all allowed tail constants.                (4)

## Frontier effect

The complete-tail algebraicity route remains useful: it replaces infinitely
many formal integration constants by finite algebraic initial data. But a
separate argument using the full plane identities, both proper-power endpoints,
and original-plane support must annihilate those initial data or force
composition/degree loss. Recurrence order or endpoint regularity alone cannot
be that argument.

Replay: `check_algebraic_tail_recurrence_countercontrol.py`.
