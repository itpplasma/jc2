# A ramification requirement for the first sharp noncoprime residue map

21 October 2026. Author derivation, not an independent review or a settled literature-novelty claim. Compared before writing against current JC2 `PLAN.md` (including 21 Oct R30 duplicate warning), `residue-curve-function-field-20261021/result.md` §§1–4, `noncoprime-sharp-index-singularity-20261021/result.md`, and `parshin-infinity-ledger-20261021/result.md`. Current PLAN records marked **singularity**, but does not state the **nonimmersed residue-map parametrization** conclusion proved here. Historical archive and external literature novelty require further audit.

## Result and win gate

**Candidate sharper necessary restriction at a precisely specified stratum.** Suppose `P,Q ∈ C[x,y]` are algebraically independent, `E` is an affine missing prime of the **full** normalization of `C[P,Q]` in `C(x,y)`, with `v_E(x)=-M<0<v_E(y)=a`, and `v_E(J(P,Q)-κ)>=1`, `κ≠0`. Assume

```
d=gcd(M,a)>1,       a-M=d,        e_E=a-M+1=d+1.
```

By the existing sharp-index toric chart, set `b=a/d, m=M/d`, choose `c∈C*`, `t=x^b y^m-c` and residue parameter `u=res_E(t^d/(x^r y^s))` with `bs-mr=1`. Both residue outputs are polynomials `p_0(u)=res_E(P)`, `q_0(u)=res_E(Q)`.

**Conclusion** (strictly stronger than the old `h_P=h_Q=0` at the marked point):

```
p_0'(0)=q_0'(0)=0.
```

Thus not only is the target image singular at `γ(0)`, but the **dicritical residue map** `γ:Ebar=P1_u → Γbar` has zero differential at `u=0`. If its tangential degree `f=1`, this is the normalization parametrization and excludes an **ordinary node at the marked point**. For `f>1`, the zero derivative may instead come from ramification of `Ebar → Γbar^ν`, so a nodal image is not excluded without controlling the tangential covering.

**BEFORE/AFTER:** Previously, sharp `d>1,a-M=d` profiles with the image singular at `γ(0)` were allowed, even if the chosen residue map was immersed (e.g. the two branches of an ordinary node). This result conditionally excludes the immersed marked branch class. Non-Keller cusp hosts from the existing residue-curve packet have `γ'(0)=0` and survive. It neither proves an exact Keller counterexample nor resolves unrestricted JC2, and it is not a first-principles independent reconstruction of the original full-normalization chart.

## Proof: a one-pole deficit at the first sharp layer

Import **only** the already-derived exact sharp toric coordinates and source-polynomial support lemma from `residue-curve-function-field-20261021/result.md` §1. For `C=(a-M)/d=1`, the local volume is

```
dx∧dy = K(t) t^d u^(-2) dt∧du,       K(0)∈C*.
```

Every polynomial source output `F∈C[x,y]` with `v_E(F)>=0` has a t-adic expansion

```
F=Σ_(n≥0) t^n F_n(u),     F_n∈u^(-floor(n/d)) C[u].
```

This holds for the **same** two complete source polynomials `P,Q`, and all their coefficients are Laurent polynomials in the same `u`.

Suppose `(p_0'(0),q_0'(0))≠(0,0)`. By a constant invertible target linear transformation (transporting the Jacobian scalar and the target curve equation) choose `p_0'(0)≠0` and `q_0'(0)=0`.

Write `P=Σ t^i p_i(u), Q=Σ t^j q_j(u)`. In the chart,

```
dP∧dQ = Σ_(n≥0) t^n W_n(u) dt∧du,
W_n=Σ_(i+j=n+1) [i p_i q_j' - j p_i' q_j].
```

The Keller residue condition `J=κ+O(t)` and the displayed source volume imply

```
W_0=...=W_(d-1)=0,
W_d=κ K(0) u^(-2)             (nonzero double pole).
```

But the polynomial coefficient cone forces `W_d` to have at most a *simple* pole:

1. At order zero, `W_0=p_1 q_0'-p_0' q_1=0`. Since `p_1,q_1∈C[u]` (as d>1), `q_1(0)=0`.
2. At order `d-1`, the only potential negative powers of `u` in `W_(d-1)` are from `p_d,q_d`, each of which has at most a simple pole. The other pairs `1≤i,j≤d-1` are polynomial. The polar coefficient from `d p_d q_0'` vanishes since `q_0'(0)=0`. The polar coefficient from `-d p_0' q_d` can therefore vanish only when the `u^-1` coefficient of `q_d` is zero, because `p_0'(0)≠0`. Thus **q_d is regular at u=0**.
3. At order `d`, terms with one index `d+1` have at most simple poles, since `p_(d+1),q_(d+1)∈u^-1 C[u]`. Terms whose indices lie in `[1,d-1]` are polynomial. The only other pairs are `(i,j)=(d,1),(1,d)`. Here `q_d` is regular, and the potential double pole of `p_d' q_1` is reduced to at most simple because `q_1(0)=0`. Consequently `W_d∈u^-1 C[u]`, contradicting `W_d=κ K(0)u^-2`.

Thus `p_0'(0)=q_0'(0)=0`, as asserted. QED, conditional on the already established toric source chart and its coefficient cone.

This is a **degree-free** argument within the sharply fixed `a-M=d` stratum; it uses a *single* original polynomial source, both outputs, and the constant Jacobian residue. There is no finite-jet approximation inference: it is a universal coefficient obstruction for maps satisfying the exact first required Jacobian coefficient.

## Falsifiers, known controls, and limitations

- The existing sharp cusp constructions choose `p_0=u^p, q_0=A^-1 u^q` with `p,q>1`. Both derivatives vanish at u=0; hence they satisfy the conclusion to arbitrary finite Keller order. They are **not** counterexamples.
- For each `d>1`, there is an exact **nodal negative control** with the same source valuations and sharp `e=d+1`, but nonconstant Jacobian residue. Take `t=x^2 y-1`, `z=x t^d`, `p(z)=z(z-1)`, `q(z)=z(z-1)(z-2)`, and define `P=p(z)`, `Q=q(z)+t^(d+1)`. The boundary image has an ordinary node at p=q=0, with preimages z=0 and z=1 and `p'(0)=-1,q'(0)=2`. However
```
J_(x,y)(P,Q)=(d+1) z^2 p'(z),
```
so the Jacobian residue vanishes at z=0 rather than being a nonzero constant. The exact `check.py` verifies this family. The image is indeed a missing prime of the new full normalization by the finite-normalization DVR argument already used in `unconditional-realization-20261021`: residues generate a transcendental curve field, `v(x)<0`, and the map is dominant.
- A smooth target image is already excluded by the older result at **all** `a-M>0,d>1` sharp layers. The new content here is the **residue-map derivative**, at `a-M=d` only. It can be identified with the normalization derivative only when the tangential degree is one. Do not promote as a universal exclusion of nodes at larger `C` or across multiple E.
- This is not a theorem that any source with `e=d+1` is impossible; cuspidal profiles survive the condition, and actual Keller realization remains entirely open.

## Next question

Can the coefficient-cone filtration be used to show `γ'(0)=0` for all `C=(a-M)/d>1`, or impose a lower bound on the **ramification order** of `γ` as a function of `C,d`? Unlike a new global reciprocity ledger, this could eliminate explicitly classified *unramified marked nodal preimages* or low-contact boundary strata. First test all `C=2` controls and prior archived restrictions before attempting a universal theorem.

**Status:** author proof; independent reconstruction required. Literature novelty and precise compatibility with archived graph node R30 and Orevkov-style local fibre-length theorems have not been established.
