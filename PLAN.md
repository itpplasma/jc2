# JC2 — R25 full-conductor node-meeting frontier

17 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse or genuine polynomial Keller counterexample has been obtained.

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
 -> ord_t((beta P+b)Delta_H+)=delta-1, coefficient exact  [AUTHOR-PROOF]
 -> decide/control extra full-conductor factor K            [PRIMARY OPEN]
 -> SAME-MAP global incompatibility / constructive survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read R24 notes `01`--`02`, R25 terminal-algebraization notes `05`--`09`,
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

For the terminal coefficient `h_0=a+cW`, `c=C'(alpha)!=0`,

```text
[h_0]=c[W] !=0,
g(h_0-a)=cB.
```

The target normalization is `C[W]`; the represented source boundary maps to
it with degree one. After affine boundary coordinates, `psi_j(W)=W`.
The full target conductor and companion have

```text
H_i(W)=g(W)K(W),
h_j(W) ~ g(W)K(W).
```

`K` records meetings with other nonproper components.

## Exact equal-t collision arc and weighted coefficient

Put `n=delta-1`. R24 gives

```text
P=W^2+a_* t^n+O(t^(n+1)),
Q=beta W^3+bW+(3/2)beta a_* W t^n+O(t^(n+1)),
a_*!=0.
```

Let `g(omega)=0`. Use the same transverse `t` on both source copies and solve
`Delta_P=Delta_Q=0` near `W_1=omega`, `W_2=-omega`. The tangent matrix

```text
[ 2omega  2omega ]
[ -2b     2b     ]
```

has determinant `8bomega!=0`, so the off-diagonal arc exists uniquely.
Its first shifts are

```text
W_1= omega-(3a_*/(4omega))t^n+O(t^(n+1)),
W_2=-omega+(3a_*/(4omega))t^n+O(t^(n+1)).
```

The common negative part of `H_+` cancels because both copies use the same `t`.
Hence

```text
Delta_H+=2c omega+O(t),
beta P+b=-(beta a_*/2)t^n+O(t^(n+1)),
```

and

```text
(beta P+b)Delta_H+
 = -beta a_* c omega t^(delta-1)+O(t^delta).
```

The leading coefficient is nonzero. Also

```text
g(W_1)=-(3beta a_*/2)t^(delta-1)+O(t^delta),
(beta P+b)/g(W_1) -> 1/3.
```

Do not use the one-copy observable `(beta P+b)(H_+-a)-cQ` without separately
controlling the possible common negative terminal part of `H_+`.

## Primary producer — the extra conductor factor K

The remaining sharp dichotomy is

```text
K(omega)K(-omega) != 0:
    the node is intrinsically isolated inside the full nonproper curve.
    Compare the exact companion leading scalar on both branches with the
    1/3 interior-deformation ratio above.

K(omega)K(-omega) = 0:
    another nonproper component meets the node.
    Classify and exploit that forced same-target meeting.
```

Order alone is not a contradiction in the first case: both the intrinsic
companion zero and the weighted collision have order `delta-1`.

## Blocked inferences

Do not use centered terminal cokernels without transported native spaces;
approximate-root status as target membership; target torsion searches;
nonzero `C_off` as a finite-etale contradiction; `g=H_i` without controlling
`K`; local recentering as a plane automorphism; generic conductor theory
without the concrete collision class; or formal/rational controls as Keller
examples.

## Evidence

Retained exact checks: R24 global-prefix `660/660`, terminal-Newton `78/78`,
R25 terminal-saturation `97/97`, first-native/control `28/28`, raw-shift
`11/11`. New R25 results remain **AUTHOR-PROOF** pending independent review.
No repository-wide gate or formal proof is claimed by this connector run.

## Exact next action

Decide whether `K(omega)K(-omega)=0`. If nonzero, compute the retained
companion leading scalar at both node branches and compare it with the exact
`1/3` deformation ratio. If zero, use the forced additional nonproper-component
meeting.

Terminal verdict: **OPEN**.
