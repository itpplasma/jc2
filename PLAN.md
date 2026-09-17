# JC2 — R25 exact-K node-meeting frontier

17 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse or genuine polynomial Keller counterexample has been obtained.

Status (controller, 17 Sep 23:01): test the Chau/projective node-meeting producer against an exact target-side control and the full conductor budget; finish this run.

## Terminal contract

For arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, either produce all four polynomial inverse identities or an exact characteristic-zero polynomial Keller counterexample with a rigorous noninvertibility certificate.

## Canonical chain

```text
minimal counterexample -> literal RNS
 -> R23 nonsplitting
 -> R24 polynomial H_+
 -> raw first native boundary saturated                    [CLOSED]
 -> Keller flatness + Wang                                 [LITERATURE-PROVED]
 -> doubled source diagonal/off-diagonal split             [PROVED]
 -> H_+ target membership in strongest R24 sector          [REFUTED]
 -> Delta_H+ nonzero in C_off                              [AUTHOR-PROOF]
 -> (2,3) nodal normalization defect                       [AUTHOR-PROOF]
 -> equal-t off-diagonal collision arc                     [AUTHOR-PROOF]
 -> first weighted collision coefficient exact             [AUTHOR-PROOF]
 -> selected target component pullback exact               [AUTHOR-PROOF]
 -> K ~ d_rest(A,B), K(+omega)=K(-omega)                  [AUTHOR-PROOF]
 -> absolute first companion-scalar comparison             [CLOSED-COMPATIBLE]
 -> decide actual extra-component meeting / higher invariant [PRIMARY OPEN]
 -> SAME-MAP global incompatibility / constructive survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read R24 notes `01`--`02`, R25 terminal-algebraization notes `05`--`10`,
`docs/conductor-companion-intersection.md`, `docs/proof-graph-r25.yaml`,
the route ledger, and literature.

## Standing sector

```text
H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1)J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa.
```

Current results below use primitive `(1,2)`, `u=2d` even, `v>u`,
maximal-span squarefree face, simple nonzero root `alpha`, and
`delta=2v-u`.

## Equalizer algebra and negative target-descent theorem

R24 gives an actual `H_+ in C[x,y]` with `P-H_+^r` of lower ordinary degree.
R25 proves, for polynomial `h` under the Keller hypothesis,

```text
h in C(P,Q) iff h in C[P,Q] iff Delta_h=0 in B tensor_A B,
A=C[P,Q], B=C[x,y].
```

With divided-difference determinant `D`,

```text
D^2=kappa D,
C_off=C[x1,y1,x2,y2]/(Delta_P,Delta_Q,D).
```

At `z=h(t)+t^delta W`,

```text
P=A(W)+O(t), Q=B(W)+O(t), deg A=r, deg B=s,
H_+=sum_(j=0)^(delta+1)d_j(z)t^(j-delta), d_0=C.
```

A `W^m` contribution from row `j` has order at least `j+(m-1)delta`.
If `H_+=Theta(P,Q)`, the constant term is
`Theta(A,B)=a+C'(alpha)W`, so `C[A,B]=C[W]`.
Abhyankar-Moh then forces degree divisibility, impossible for coprime
`1<r<s`. Therefore

```text
H_+ notin C[P,Q],
H_+ notin C(P,Q),
Delta_H+ != 0 in C_off.
```

## (2,3) normalization and full conductor

Normalize

```text
A=W^2,
B=W(beta W^2+b),
g=beta W^2+b, beta*b!=0.
```

Then

```text
R_i=C[A,B] subset C[W],
Cond(R_i,C[W])=g C[W],
dim_C C[W]/R_i=1.
```

The target normalization is `C[W]`; the represented source boundary maps to it
with degree one. The full target conductor and companion have

```text
H_i(W)=g(W)K(W),
h_j(W) ~ g(W)K(W).
```

## Exact collision coefficient

Put `n=delta-1`. R24 gives

```text
P=W^2+a_* t^n+O(t^(n+1)),
Q=beta W^3+bW+(3/2)beta a_* W t^n+O(t^(n+1)),
a_*!=0.
```

For `g(omega)=0`, the equal-`t` off-diagonal collision arc through
`W_1=omega`, `W_2=-omega` has

```text
W_1= omega-(3a_*/(4omega))t^n+O(t^(n+1)),
W_2=-omega+(3a_*/(4omega))t^n+O(t^(n+1)),
```

and

```text
Delta_H+=2C'(alpha)omega+O(t),
beta P+b=-(beta a_*/2)t^n+O(t^(n+1)),
g(W_1)=g(W_2)=-(3beta a_*/2)t^n+O(t^(n+1)),
(beta P+b)/g(W_k) -> 1/3.
```

## New exact selected-component pullback

The selected target component is

```text
d_i(X,Y)=Y^2-X(beta X+b)^2.
```

Direct substitution of the terminal endpoint gives

```text
d_i(P,Q)=-a_* b g(W)t^(delta-1)+O(t^delta).            (1)
```

Hence the represented source boundary has exact divisorial ramification index

```text
e_j=delta-1,
```

consistent with `J_(t,W)(P,Q)=kappa*t^(delta-2)/z`.

Factor the fixed reduced nonproper equation as `d=d_i*d_rest` and set

```text
R_i(W)=d_rest(A(W),B(W)).
```

Then

```text
d(P,Q)=-a_* b g(W)R_i(W)t^(delta-1)+O(t^delta),
```

so the conductor-companion theorem identifies

```text
K(W) ~ R_i(W)=d_rest(A(W),B(W)).                       (2)
```

Since

```text
(A(omega),B(omega))=(A(-omega),B(-omega))=(omega^2,0),
```

one gets, after any fixed scalar normalization,

```text
K(omega)=K(-omega).                                    (3)
```

Thus there is no one-sided `K` zero. Either the node is isolated from every
other nonproper component, or another actual component passes through the same
target node and therefore meets both normalization branches of `D_i` there.

The exact regression `check_selected_component_pullback.py` replays the seven
displayed quadratic-cubic identities (`7/7 PASS` in this run). It does not prove
the universal conductor theorem.

## Primary producer — global node meeting versus a genuinely invariant higher jet

The old first-order scalar branch is now exhausted:

```text
K(omega)!=0:
    h_j^raw(W_1)=h_j^raw(W_2)
      =(3/2) beta a_*^2 b R_i(omega)t^(delta-1)+O(t^delta).
```

This is compatible with the same `1/3` deformation ratio on both branches.
Moreover its absolute scalar changes when a defining equation of a target
component is rescaled. Therefore **do not** seek a contradiction from that
absolute first companion coefficient again.

The live dichotomy is now

```text
(A) d_rest(omega^2,0)=0:
    another nonproper component passes through the node and contributes on
    both nodal branches. Exploit its global polynomial parametrization,
    common point/branch data at infinity, and the complete conductor
    intersection matrix.

(B) d_rest(omega^2,0)!=0:
    the node is isolated in the full nonproper curve. First-order companion
    data are locally compatible; derive a scaling-invariant higher jet
    (for example a logarithmic-derivative/branch-ratio invariant) or a global
    intersection-at-infinity obstruction.
```

Chau's 2004 theorem remains relevant here: every nonproper component has a
polynomial parametrization whose coordinate-degree ratio is the global
`deg P : deg Q`, and all components have the same point at infinity. Those are
inputs for the next global intersection calculation, not by themselves a
node-meeting exclusion.

## Blocked inferences

Do not use centered terminal cokernels without transported native spaces;
approximate-root status as target membership; target torsion searches;
nonzero `C_off` as a finite-etale contradiction; `g=H_i` without controlling
`K`; local recentering as a plane automorphism; an absolute companion scalar as
a scaling-invariant obstruction; generic conductor theory without the concrete
collision class; or formal/rational controls as Keller examples.

## Evidence

Retained exact checks: R24 global-prefix `660/660`, terminal-Newton `78/78`,
R25 terminal-saturation `97/97`, first-native/control `28/28`, raw-shift
`11/11`, selected-component pullback `7/7`. New R25 results remain
**AUTHOR-PROOF** pending independent review. No repository-wide gate or formal
proof is claimed.

## Exact next action

First attack whether an additional nonproper component can pass through
`(omega^2,0)`. Use Chau's polynomial parametrization and common infinity branch
together with the exact affine intersection contribution forced simultaneously
at `W=+/-omega`; compute the projective intersection budget rather than merely
counting components. If that does not exclude the meeting, feed its exact
intersection multiplicities into (C18)--(C19). In the isolated-node branch,
compute only scaling-invariant higher collision/companion data.

Terminal verdict: **OPEN**.
