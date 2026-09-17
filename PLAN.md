# JC2 — R25 conductor-weighted collision frontier

17 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse or genuine polynomial Keller counterexample has been obtained.

## Terminal contract

For arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, either construct `A,B in C[U,V]` with all four inverse identities, or exhibit an exact characteristic-zero polynomial Keller counterexample with a rigorous noninvertibility certificate. Formal, rational, local, finite-degree, or jet substitutes are not terminal success.

## Canonical chain

```text
minimal-counterexample reduction -> literal RNS
 -> R23 pre-parameter nonsplitting
 -> R24 polynomial common prefix and H_+ in C[x,y]
 -> raw first native boundary generically saturated          [CLOSED]
 -> Keller flatness + Wang intersection                      [LITERATURE-PROVED]
 -> A=C[P,Q] -> B=C[x,y] etale                              [PROVED]
 -> doubled source diagonal/off-diagonal split by D/kappa   [PROVED]
 -> H_+ target membership in strongest R24 sector            [REFUTED, AUTHOR-PROOF]
 -> Delta_H+ survives in C_off                               [AUTHOR-PROOF]
 -> (2,3) terminal defect = nodal normalization generator    [AUTHOR-PROOF]
 -> ord_t Delta_H+ = 0 on terminal node collision            [AUTHOR-PROOF]
 -> intrinsic node conductor g divides full H_i              [AUTHOR-PROOF]
 -> first coefficient of (beta P+b) Delta_H+                 [PRIMARY OPEN]
 -> SAME-MAP global incompatibility / constructive survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read first: R24 notes `01`--`02`, R25 terminal-algebraization notes `05`--`08`,
`docs/conductor-companion-intersection.md`, `docs/proof-graph-r25.yaml`, the ledger and literature.

## Standing sector
The RNS survivor is

```text
H=x^u y^v,  u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1)J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa,
```

with literal native rectangles. Current theorems below use primitive `(1,2)`, `u=2d` even, `v>u`, maximal-span squarefree face, and a simple nonzero face root `alpha`; `delta=2v-u`.

## Banked equalizer algebra
R24 constructs an actual polynomial approximate root

```text
H_+ in C[x,y]
```

with corner `x^u y^v` and `P-H_+^r` of strictly lower ordinary degree.

For every polynomial `h`, R25 proves under the Keller hypothesis

```text
h in C(P,Q)
iff h in C[P,Q]
iff Delta_h=0 in B tensor_A B,
A=C[P,Q], B=C[x,y].
```

With sequential divided-difference determinant `D`,

```text
D^2=kappa D,
e=D/kappa,
C_off=(1-e)(B tensor_A B)
     = C[x1,y1,x2,y2]/(Delta_P,Delta_Q,D).
```

Thus `H_+ in C[P,Q] iff Delta_H+=0 in C_off`.

## H_+ target descent is impossible at this scope
At

```text
z=h(t)+t^delta W
```

R24 has `P=A(W)+O(t)`, `Q=B(W)+O(t)`, `deg A=r`, `deg B=s`, and

```text
H_+(tz,t^-2/z)
 = sum_(j=0)^(delta+1) d_j(z)t^(j-delta),   d_0=C.
```

A `W^m` term from row `j` has order at least

```text
j-delta+m delta = j+(m-1)delta.
```

If `H_+=Theta(P,Q)`, target membership removes negative terminal powers and the constant term must be

```text
Theta(A,B)=a+C'(alpha)W.
```

Hence `C[A,B]=C[W]`. Abhyankar-Moh then forces `deg A|deg B` or `deg B|deg A`, impossible for coprime `1<r<s`. Therefore

```text
H_+ notin C[P,Q],
H_+ notin C(P,Q),
Delta_H+ !=0 in C_off.
```

Do not reopen direct H_+ target membership in this sector.

## (2,3) terminal normalization defect
Normalize

```text
A=W^2,
B=W(beta W^2+b),
g=beta W^2+b,       beta*b!=0.
```

Then

```text
R_i=C[A,B] subset C[W],
Cond(R_i,C[W])=g C[W],
dim_C C[W]/R_i=1.
```

For the terminal `H_+` coefficient `h_0=a+cW`, `c=C'(alpha)!=0`,

```text
[h_0]=c[W] !=0,
g(h_0-a)=cB.
```

At the node preimages `W=+omega,-omega`, `g(omega)=0`,

```text
h_0(omega)-h_0(-omega)=2c omega !=0.
```

## New transport gain
Without assuming target membership,

```text
H_+(t,W)=S_-(t)+a+cW+O(t),
```

where every negative-power coefficient in `S_-` is independent of `W`. Hence on any two distinct terminal sections

```text
ord_t Delta_H+ = 0.
```

In particular, on the actual `(2,3)` node collision,

```text
Delta_H+=2c omega+O(t),
```

so the off-diagonal class is a local unit.

The terminal target curve has normalization `C[W]`; for the represented boundary component the map to target normalization has degree one. After affine coordinates,

```text
psi_j(W)=W.
```

The intrinsic node conductor divides the full target conductor:

```text
H_i(W)=g(W)K(W),
h_j(W) ~ H_i(W)=g(W)K(W).
```

The extra factor `K` records meetings with other nonproper components.

## Primary producer
At either node preimage,

```text
ord_t Delta_H+ = 0,
ord_t(beta P+b) >= 1.
```

Flatness forbids the target multiple

```text
(beta P+b) Delta_H+
```

from vanishing identically, since that would annihilate a nonzero doubled-source class by a nonzero target element.

Compute its **first positive valuation and leading coefficient on the true off-diagonal collision branch**. Equivalent one-copy observable:

```text
R=(beta P+b)(H_+-a)-cQ.
```

Its terminal constant term vanishes; it is not assumed to be a target polynomial or legal shear.

Exact tactics: solve `Delta_P=Delta_Q=D=0` one order beyond the terminal node
with both source expansions; compute the first nonzero coefficient of
`(beta P+b)Delta_H+`; compare its order with `h_j=gK`; turn an incompatibility
into the same-map contradiction, otherwise preserve the coefficient as
constructive collision data. Do not restart generic conductor theory or the
unrestricted row staircase.

## Blocked inferences

Do not use:
- centered terminal cokernels without transporting native spaces;
- approximate-root status/integrality as target membership;
- target torsion searches: flatness eliminates them;
- nonzero `C_off` as a finite-etale contradiction without properness;
- `g` as the whole full conductor unless `K` is controlled;
- local formal recentering as a polynomial source automorphism;
- conductor specialization without the actual collision class;
- formal/rational/common-power controls as polynomial Keller examples.

## Evidence

Retained exact checks: R24 global-prefix `660/660`, R24 terminal-Newton `78/78`, R25 terminal-saturation `97/97`, R25 first-native/control `28/28`, raw-shift replay `11/11`.
The embedding obstruction, unit collision valuation, and conductor-factor transport are **AUTHOR-PROOF** pending independent review. No repository-wide gate or formal proof is claimed by this connector run.

## Exact next action

Compute the first nonzero coefficient of `(beta P+b)Delta_H+` on the true `(2,3)` off-diagonal branch and compare its valuation with `h_j=gK`.

Terminal verdict: **OPEN**.
