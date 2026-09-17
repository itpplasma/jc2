# JC2 — R25 terminal normalization-defect / conductor frontier

17 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse or genuine polynomial Keller counterexample has been obtained.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either construct `A,B in C[U,V]` satisfying

```text
A(P,Q)=x,  B(P,Q)=y,  P(A,B)=U,  Q(A,B)=V,
```

or exhibit an exact characteristic-zero polynomial Keller pair with a rigorous noninvertibility certificate. Formal, rational, local, finite-degree, or jet substitutes are not terminal success.

## Canonical chain

```text
reviewed minimal-counterexample reduction to literal RNS
 -> R23 pre-parameter nonsplitting
 -> R24 polynomial common-prefix globalization
 -> R24 polynomial approximate root H_+ in C[x,y]
 -> R25 raw first native boundary generically saturated       [CLOSED PRODUCER]
 -> Keller flatness + Wang intersection                       [LITERATURE-PROVED]
 -> A=C[P,Q] -> B=C[x,y] is etale                            [PROVED]
 -> doubled source = diagonal x off-diagonal via D/kappa      [PROVED]
 -> target membership of H_+ in strongest R24 sector          [REFUTED, AUTHOR-PROOF]
 -> Delta_H+ survives in actual off-diagonal etale algebra    [AUTHOR-PROOF]
 -> terminal (2,3) specialization = nodal normalization defect[AUTHOR-PROOF]
 -> transport defect through full conductor/companion scheme  [PRIMARY OPEN]
 -> SAME-MAP global incompatibility or constructive survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read first:
- `research/r24-common-prefix/01-global-polynomial-prefix.md`;
- `research/r24-common-prefix/02-terminal-newton-and-controls.md`;
- `research/r25-terminal-algebraization/05-flatness-equalizer-collapse.md`;
- `research/r25-terminal-algebraization/06-etale-diagonal-idempotent.md`;
- `research/r25-terminal-algebraization/07-terminal-embedding-obstruction.md`;
- `docs/conductor-companion-intersection.md`;
- `docs/proof-graph-r25.yaml`, `docs/route-ledger.md`, `docs/literature.md`.

## Standing RNS sector

The positive route reduces a degree-minimal hypothetical nonautomorphism to

```text
H=x^u y^v,  u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa,
```

with `U,V` in literal closed native rectangles.

The current theorem is scoped to primitive normal `(1,2)`, `u=2d` even, `v>u`, maximal-span squarefree face, and a simple nonzero face root. Put `delta=2v-u`.

## Banked R24/R25 gains

R24 constructs an actual polynomial approximate root

```text
H_+ in C[x,y]
```

with corner `x^u y^v` and `P-H_+^r` of strictly lower ordinary degree. This is original-ring information but was not by itself a legal Keller descent.

R25 then proves for any polynomial `h` under the Keller hypothesis

```text
h in C(P,Q)
iff h in C[P,Q]
iff Delta_h=0 in B tensor_A B,
A=C[P,Q], B=C[x,y].
```

The doubled source is etale and splits explicitly. With sequential divided differences and determinant `D`,

```text
D^2=kappa D,
e=D/kappa,
C_off=(1-e)(B tensor_A B)
     = C[x1,y1,x2,y2]/(Delta_P,Delta_Q,D).
```

Every `Delta_h` is supported on `C_off`, so

```text
H_+ in C[P,Q]  iff  Delta_H+=0 in C_off.              (E)
```

The former centered first-boundary cokernel is not a native invariant: retaining the raw terminal shift makes that restricted map generically surjective. Do not restart the row staircase.

## New R25 theorem: H_+ does not descend

At the terminal coordinate

```text
z=h(t)+t^delta W
```

R24 has

```text
P=A(W)+O(t),   Q=B(W)+O(t),
deg A=r,       deg B=s.
```

Assume `H_+=Theta(P,Q)`. Its exact R24 expansion is

```text
H_+(tz,t^-2/z)=sum_(j=0)^(delta+1) d_j(z)t^(j-delta),
d_0=C.
```

Because `d_j` is regular at the simple nonzero root `alpha`, a `W^m` contribution from row `j` has order at least

```text
j-delta+m delta = j+(m-1)delta.
```

Therefore the constant `t`-coefficient has the forced form

```text
h_0(W)=a+C'(alpha)W,      C'(alpha)!=0.
```

Target membership also guarantees there are no negative terminal powers. Taking constant terms in `H_+=Theta(P,Q)` gives

```text
Theta(A(W),B(W))=a+cW,    c!=0,
```

hence

```text
C[A(W),B(W)]=C[W].
```

The Abhyankar-Moh epimorphism theorem then forces `deg A | deg B` or `deg B | deg A`, impossible for coprime `1<r<s`. Thus, in the standing sector,

```text
H_+ notin C[P,Q],
H_+ notin C(P,Q),
Delta_H+ !=0 in C_off.                                (N)
```

This closes the direct equalizer branch negatively, not JC2.

## Explicit (2,3) terminal conductor datum

For the R24 quadratic-cubic survivor normalize

```text
A=W^2,
B=W(beta W^2+b),      beta*b!=0,
g=beta W^2+b.
```

Then

```text
R0=C[A,B] subset C[W],
Cond(R0,C[W])=g C[W],
dim_C C[W]/R0=1.
```

The class of `W` generates the normalization quotient. For `h_0=a+cW`,

```text
[h_0]=c[W] !=0,
g(h_0-a)=cB.
```

At the two normalization points `W=+omega,-omega`, `g(omega)=0`,

```text
h_0(omega)-h_0(-omega)=2c omega !=0.
```

This is concrete collision/conductor data on the actual terminal normalization.

## Primary producer — transport the normalization defect globally
Do **not** spend the next wave reducing `Delta_H+` abstractly modulo `(Delta_P,Delta_Q,D)`; (N) already decides its nonvanishing at this scope.
The live task is to connect the explicit terminal defect to the same original finite normalization and retained companion used in `docs/conductor-companion-intersection.md`.

Exact tactics:
1. Identify the nonproper target component and normalization coordinate for the selected terminal branch.
2. Transport all terminal coordinate changes exactly and locate the intrinsic factor `g` inside the full target conductor factor `H_i`.
3. Compute the valuation/support of the actual `Delta_H+` class on the off-diagonal component joining the two terminal normalization points.
4. Insert those values into the proved same-map identity
   `h_j(w)=H_i(psi_j(w))/psi_j'(w)`.
5. Compare the resulting finite companion intersection with the retained source curves and the complete resolved map at infinity.
6. In parallel, solve any surviving exact collision system constructively; only a genuine polynomial Keller pair plus noninvertibility certificate counts as a counterexample.
A successful contradiction must be same-map and global. A local node, finite Frobenius algebra, or nonzero `C_off` alone is insufficient.

## Blocked inferences

Do not use:
- centered terminal-coordinate cokernels as native invariants without transporting native spaces;
- approximate-root status or integrality as target membership;
- target torsion/annihilator searches: flatness eliminates them;
- nonzero `C_off` as a finite-etale-cover contradiction without properness;
- conductor specialization without transporting the concrete class;
- a local formal recentering as a polynomial source automorphism;
- `gcd(A',B')=1` as injectivity or ring equality;
- formal/rational/common-power controls as polynomial Keller examples.

## Evidence and scope

Scoped retained exact checks:
- R24 global-prefix checker: `660/660` PASS;
- R24 terminal-Newton checker: `78/78` PASS;
- R25 terminal-saturation checker: `97/97` PASS;
- R25 first-native/control checker: `28/28` PASS;
- raw-shift replay: `11/11` PASS.
The terminal embedding obstruction and nodal conductor calculation are **AUTHOR-PROOF** pending independent review. No repository-wide gate or formal proof is claimed by this connector run.

## Exact next action
Transport the nonzero terminal normalization class, starting with the explicit `(2,3)` relation

```text
g(h_0-a)=cB,
```

into the full target conductor/companion geometry of the same original Keller map, and compute the first nonzero off-diagonal/end valuation. The immediate goal is a same-map incompatibility at infinity, not another local row identity.

Terminal verdict: **OPEN**.
