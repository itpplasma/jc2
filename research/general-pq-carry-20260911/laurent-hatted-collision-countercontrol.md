# Laurent/hatted source chart defeats the carry-free extension

12 September 2026. AUTHOR PROOF with exact characteristic-zero replay;
original unrestricted plane JC2 remains OPEN.

## Exact family

For every (etage3), take

    alpha=1,   Delta=beta-1,   p=4,
    x=z^beta,  w=z^Delta*t,   U=z*t^(beta-1),
    D=t^beta+d,               d in C.

The source action ((z,t)mapsto(zeta z,zeta t)) fixes (U). Activate all
three lower digits as nonzero multiples of (U). In the raw block with

    r=2*beta-5,

the multi-indices

    (nu_0,nu_1,nu_2)=(j,beta-1-2j,j),
    0<=j<=floor((beta-1)/2),

are all valid, have the same deficit (3(beta-1)), and therefore all land in
the block (k=beta+2). Their product is (U^(beta-1)). The contribution of
each such monomial is nonzero over characteristic zero and has the exact
canonical expansion

    U^(beta-1)D^(-(beta+2))
      =z^Delta*t sum_(j=0)^(beta-2)
        binom(beta-2,j)(-d)^(beta-2-j)D^(-(beta+2-j)).    (1)

Consequently the contribution reaches precisely (R_4,ldots,R_(beta+2)),
including a (z^Delta t) term in (R_4), while it is invisible to the
pre-scalar rows (R_1,R_2,R_3). The collision is multi-digit; its coefficient
is a nonzero polynomial in the three digit multipliers, so it survives for a
Zariski-open choice of nonzero multipliers.

## Why endpoint/source data do not repair this locally

The hatted digits are polynomial and vanish at the zero endpoint. Their x
degrees are

    deg_x Chat_0=3*beta-2,
    deg_x Chat_1=2*beta-1,
    deg_x Chat_2=beta,

all strictly below the (D^4) degree (4*beta-4). Thus source invariance,
zero-end hatted polynomiality and the displayed infinity degree loss coexist
with a first carrier contribution. The unscaled chart closure cannot simply be
transported through hatted rescaling.

This is not a complete solution of the pre-scalar equations: other terms in
the same Magnus column may cancel this contribution. It is not an actual
Keller pair, complete endpoint pair, or plane descent. It falsifies only the
unsupported bridge

    hatted polynomiality + source invariance
      => carry-free first source jet.                         (2)

The live G0 problem is therefore simultaneous cancellation in the Laurent /
hatted chart, including its digit-discriminant and singular components.

Replay: `check_laurent_hatted_collision_countercontrol.py`.
