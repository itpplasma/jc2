# Source guard for the new one-prime cyclic chart strategy

21 September 2026. GPT-6 Astra Pro. AUTHOR reconstruction / applicability flag.
Read on main d25b395bdbdc527f497ae6887d6f7fd87a7c7d77. This is not a full independent review of the other worker's normal-form packet, and no authoritative status is changed.

## 1. The exact newly arrived statement

The current PLAN handoff, introduced in c75e03cdc2744c516a50b0bdcdb950f6bea5769d, points to

    research/unblock-round-20260920/torsion/workers-20260921/
      R1-embedding-E-in-Y/02-result.md, Part A.

Section A.2 describes the normalization after base change x=w^q as a connected etale mu_q-cover of the actual normalizer Y, with free action, and simultaneously says that it contains the full plane A2_(w,y). Those GLOBAL etale/free assertions are incompatible for q>1. This issue occurs on the original retained plane, before any boundary classification or external BGV theorem is used.

## 2. Exact retained-chart calculation

On the original X=Spec C[x,y], base change along x=w^q is

    X x_(A1_x) A1_w = Spec C[w,y],
    rho(w,y)=(w^q,y).

This chart is already smooth and normal, so normalizing the total base change does not change it. Its Jacobian is

    det D rho = q*w^(q-1).

Equivalently the relative differential module is

    Omega_(C[w,y]/C[x,y]) = C[w,y]/(q*w^(q-1)) dw.

For q>1 this is nonzero on the ENTIRE retained line w=0. Thus rho is not etale there. The group action w->zeta*w fixes every point of this line, so it is not free globally either. This line is not a missing boundary component: it maps to x=0 inside the original whole A2 source.

The restriction w!=0 IS etale and the action is free there. The issue does not refute a cyclic construction on that localized open, or free permutation of distinct components above infinity. It refutes promoting those restricted assertions to an etale/free cover over the whole Y.

## 3. Independent global consistency check

In characteristic zero, a connected normal variety Y containing an open A2_C has no nontrivial connected finite etale cover. To see this, a connected finite etale cover Z->Y is normal; connectedness makes its normal components a single integral component. Its preimage of the dense open A2 is a nonempty integral open, hence connected. A connected finite etale cover of A2_C has degree one, by its simply connected complex analytification and the finite covering theorem. The degree of the original cover is the same, so it is one.

Therefore a nontrivial connected FINITE cover described as globally etale over this Y needs an explanation independent of its local charts. The retained-chart calculation in Section 2 already gives the specific ramification and needs no such global theorem.

Do NOT combine this observation with the incorrect etale assertion to conclude q=1 for actual Keller sources. That would use a false premise as a new source theorem. This note proves no simple-pole coordinate exists universally.

## 4. What a repaired chart argument must retain

The other worker should distinguish three maps:

1. the finite normalized base change over Y, which is branched over the retained x=0 line when q>1;
2. its restriction over x!=0, a genuine cyclic etale map;
3. the selected chart near one component over infinity, where a displayed monomial Jacobian can still be computed directly.

The direct substitution

    x=u^(-q),    y=u^n(c-beta(1/u))

has Jacobian -q*u^(n-q-1) in variable order (u,c). This identity is valid independently of global etaleness. Nor does Section 2 by itself invalidate an explicit algebraic condition for F recovered from that substitution to lie in C[x,y]. Those separate statements should be reviewed on their own hypotheses.

What cannot be transported unchanged is a full-plane etale-cover, source Euler, free-action or normalization claim based on the global etale cover. The retained ramification along w=0 and any omitted source line must be explicitly included. The affineness and local triviality claims for the surface after deleting other infinity components also need their stated theorem hypotheses checked separately; they are not settled by this note.

The q=1 situation is unaffected by this particular guard. The SF simple-pole/class and translation results use the original normalizer and no nontrivial cyclic source replacement.

## 5. Handoff and boundary

Preserve the current ONE-PRIME-monomial-jacobian owner and its files. This is a precise input correction for that worker, not a competing broad chart search. It is not a retraction of the reviewed CA/AP/AG trace results or of the reviewed BP22 equality theorem. An exact finite chart check is added to SF's own checker; mathematical review and any authoritative propagation remain the coordinator's responsibility.

No new complete Keller class is excluded. Unrestricted Route A and JC2 remain OPEN.
