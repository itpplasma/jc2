# Uniform closure of the unscaled polynomial source chart

12 September 2026. AUTHOR PROOF with exact characteristic-zero replay;
original unrestricted plane JC2 remains OPEN.

## Chart and statement

Put

    Delta=beta-alpha>0,   x=z^beta,   w=z^Delta*t,
    gcd(alpha,beta)=1.

Assume the lower coefficients of the monic approximate root and every complete
D-adic digit are in the unscaled nonnegative source chart:

    D=t^beta+d(z,t),       d in C[x,w],   deg_t d<beta,
    C_h in C[x,w],         deg_t C_h<beta.               (1)

The coefficients and all fixed Magnus modes are otherwise arbitrary, including
zero strata and coincident raw deficit indices. Assume the complete canonical
tail has

    R_1=...=R_(p-1)=0,
    R_p=sigma(z)t+rho,

and that the source-compatible carrier has a nonzero first term

    sigma(z)=eta*z^Delta+O(z^(Delta+beta)),   eta != 0. (2)

Then these equations are incompatible.

## Proof

At fixed (t), setting (z=0) in (1) gives

    D_0=t^beta+d_0,
    C_(h,0)=c_h,

with all (d_0,c_h) constant in (t). Every raw block (F_k), being a
polynomial in the digits with fixed Magnus coefficients, is therefore
constant in (t) at order zero. Division by the monic (D_0) has zero
quotient, so (R_(k,0)=F_(k,0)). The first (p-1) rows give

    F_(h,0)=0,       1<=h<p.                              (3)

The first possible (t)-dependent source monomial in (1) is (w=z^Delta t):
the (x)-terms begin at order (z^beta), while (w^a) begins at order
(z^{a Delta}). Thus the coefficient of (z^Delta) in every raw block is
at most linear in (t). Division by (D_0) again has zero quotient, and the
order-(z^Delta) coefficient of (R_k) equals that of (F_k), including
(k=p). A moving (D) does not change this conclusion: its order-(z^Delta)
perturbation is also at most linear in (t), and it multiplies only the
zero-order quotient, which is already zero.

The complete raw boundary identity is

    F_p=-(1/p) sum_(h=1)^(p-2) h*C_h*F_h.                (4)

Take its order-(z^Delta) coefficient. By (3), the order-zero (F_h) terms
vanish. By the first (p-1) canonical equations, the order-(z^Delta)
coefficients of (F_h) also vanish. Hence

    [z^Delta]F_p=0,

and therefore ([z^Delta]R_p=0). This contradicts the nonzero coefficient
(eta t) required by (2).

No parameter is inverted, no coefficient-zero stratum is discarded, no tail
after (R_p) is truncated, and no endpoint condition is used.

## Frontier effect and exact boundary

This closes the entire unscaled nonnegative polynomial source chart uniformly
in (beta,p,q), including genuinely (t)-dependent multi-digit and moving-
(D) states. It strictly strengthens the beta=2 source-linear closure as a
family theorem.

It does **not** prove that an actual residual Keller branch lies in (1).
Signed-strip/original-plane hatted coefficients can produce Laurent powers in
the unscaled (z)-chart, and the project is not allowed to identify that
hatted chart with (1) without an explicit descent theorem. Therefore the live
G0 gap is reduced to the Laurent/hatted source chart, its discriminant and
singular strata, and the G1 fixed-field attachment problem.

Replay: `check_unscaled_source_polynomial_chart_closure.py`.
