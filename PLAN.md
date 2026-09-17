# JC2 — R25 same-map node-coupling frontier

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
 -> selected target component pullback / exact K           [AUTHOR-PROOF]
 -> endpoint scalar + residue normalization exact          [AUTHOR-PROOF]
 -> first transverse conductor layer                       [CLOSED-COMPATIBLE]
 -> target-only Chau/Bezout node exclusion                 [REFUTED-CONTROL]
 -> SAME-MAP node coupling OR higher invariant             [PRIMARY OPEN]
 -> SAME-MAP global incompatibility / constructive survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read R24 notes `01`--`02`, R25 terminal-algebraization notes `05`--`12`,
`docs/conductor-companion-intersection.md`, `docs/proof-graph-r25.yaml`, the
route ledger, and literature.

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

## Equalizer algebra and negative target descent

R24 gives an actual `H_+ in C[x,y]` with `P-H_+^r` of lower ordinary degree.
For polynomial `h` under the Keller hypothesis R25 gives

```text
h in C(P,Q) iff h in C[P,Q] iff Delta_h=0 in B tensor_A B,
A=C[P,Q], B=C[x,y].
```

With the divided-difference determinant `D`,

```text
D^2=kappa D,
C_off=C[x1,y1,x2,y2]/(Delta_P,Delta_Q,D).
```

At `z=h(t)+t^delta W`, target membership of `H_+` would force
`C[A(W),B(W)]=C[W]`. Abhyankar-Moh then forces degree divisibility, impossible
for coprime `1<r<s`. Thus in the strongest R24 sector

```text
H_+ notin C[P,Q],
H_+ notin C(P,Q),
Delta_H+ != 0 in C_off.
```

## Quadratic-cubic terminal survivor

Normalize

```text
A=W^2,
B=W(beta W^2+b),
g=beta W^2+b, beta*b!=0.
```

Then

```text
Cond(C[A,B],C[W])=g C[W],
dim_C C[W]/C[A,B]=1.
```

The represented source boundary maps with degree one to the target
normalization. Put `n=delta-1`. The terminal expansion is

```text
P=W^2+a_* t^n+O(t^(n+1)),
Q=beta W^3+bW+(3/2)beta a_* W t^n+O(t^(n+1)),
a_* beta b !=0.
```

For `g(omega)=0`, the equal-`t` off-diagonal collision arc has

```text
W_1= omega-(3a_*/(4omega))t^n+O(t^(n+1)),
W_2=-omega+(3a_*/(4omega))t^n+O(t^(n+1)),
Delta_H+=2C'(alpha)omega+O(t),
beta P+b=-(beta a_*/2)t^n+O(t^(n+1)),
g(W_k)=-(3beta a_*/2)t^n+O(t^(n+1)),
(beta P+b)/g(W_k) -> 1/3.
```

The selected target component is

```text
d_i(X,Y)=Y^2-X(beta X+b)^2.
```

Direct substitution gives

```text
d_i(P,Q)=-a_* b g(W)t^n+O(t^(n+1)),
e_j=n=delta-1.
```

The endpoint Bezout identity sharpens the scalar to

```text
a_* b = kappa/(n alpha),
d_i(P,Q)=-[kappa/(n alpha)]g(W)t^n+O(t^(n+1)).
```

The target hypersurface residue pulls back with exactly ramification factor
`n`. Thus the complete first transverse conductor/residue layer is internally
compatible; another first-order scalar mismatch is not a producer.

## Exact full-conductor factor

Factor the reduced nonproper equation as `d=d_i*d_rest` and put

```text
R_i(W)=d_rest(A(W),B(W)).
```

Then

```text
d(P,Q)=-[kappa/(n alpha)]g(W)R_i(W)t^n+O(t^(n+1)),
K(W) ~ R_i(W),
K(omega)=K(-omega).
```

There is no one-sided `K` zero. If `K(omega)!=0`, the first companion scalar is
compatible on both branches and its absolute normalization is not invariant.
If `K(omega)=0`, another actual nonproper component passes through the same
target node and meets both normalization branches.

## New exact control: target geometry does not exclude the meeting

The proposed next shortcut was to exclude that second component using Chau's
`(2,3)` polynomial parametrizations, the common point at infinity, projective
Bezout, and the full target conductor formula. Note 12 gives an exact falsifier.
Set

```text
d_0=Y^2-X(X-1)^2,
d_c=(Y+c(X-1))^2-X(X-1)^2,
c != 0,+2,-2.
```

Both are irreducible nodal cubics with `(2,3)` polynomial parametrizations and
the same point at infinity. They share the node `(1,0)`, simultaneously on the
two normalization branches of `D_0`. On `D_0^nu`,

```text
d_c(phi_0(W))=c(W^2-1)^2(2W+c).
```

Hence

```text
I_aff(D_0,D_c)=5,
I_infty(D_0,D_c)=4,
5+4=9=3*3.
```

The full conductor on `D_0^nu` is

```text
H_0(W) ~ c(W^2-1)^3(2W+c),
deg H_0=7=2*delta(D_0)+I_aff(D_0,D_c)=2+5.
```

Therefore **Chau/common-infinity + Bezout + the full target conductor count do
not exclude an extra component through the node**. This is a target-side
control, not a Keller map. Any meeting-branch contradiction must use coupling
that only exists because all curves come from the SAME original Keller map.

## Primary producer

The live dichotomy is now

```text
(A) d_rest(omega^2,0)=0:
    another actual nonproper component passes through the node.
    Target-only projective counting is refuted. Work on the SAME finite locally
    free normalization X -> A^2: calculate exact local fiber lengths and
    retained-companion intersections over the common node for the selected
    points W=+/-omega and for boundary points representing the other component.
    Retain e_j=delta-1 and (C18)-(C19), and compare the total with rank mu.

(B) d_rest(omega^2,0)!=0:
    the node is isolated. First-order data are saturated. Derive a genuinely
    scaling-invariant higher collision/companion jet or an independent global
    SAME-MAP obstruction.
```

For branch (A), the falsifier is note 12: if the calculation collapses to
Bezout, C11, or another identity already realized by the two target cubics,
then it contains no Keller-specific information and the mechanism is retired.
Do not replace a local finite-flat fiber length by a ramification index without
proving that equality at the relevant boundary/singular point.

## Blocked inferences

Do not use centered terminal cokernels without transported native spaces;
approximate-root status as target membership; target torsion searches;
nonzero `C_off` as a finite-etale contradiction; `g=H_i` without controlling
`K`; local recentering as a plane automorphism; an absolute companion scalar as
a scaling-invariant obstruction; generic conductor theory without the concrete
collision class; Chau/common-infinity/Bezout as a target-only node exclusion;
or formal/rational/target-curve controls as Keller examples.

## Evidence

Retained exact checks: R24 global-prefix `660/660`, terminal-Newton `78/78`,
R25 terminal-saturation `97/97`, first-native/control `28/28`, raw-shift
`11/11`, selected-component pullback `7/7`, node-meeting target control `11/11`.
The new target control was also symbolically replayed in this run. New R25
positive results remain **AUTHOR-PROOF** pending independent review. No
repository-wide gate or formal proof is claimed.

## Exact next action

Compute the SAME-MAP finite-flat fiber over the common node. Determine, rather
than assume, the local lengths contributed by the two selected boundary points,
by boundary points of any additional component through the node, and by the
retained companion. Combine those exact lengths with (C18)-(C19),
`e_j=delta-1`, and the off-diagonal collision class. A strict rank-`mu`
incompatibility is useful; an identity reducible to C11 is a dead end. In
parallel, keep the isolated-node higher invariant as the fallback producer.

Terminal verdict: **OPEN**.
