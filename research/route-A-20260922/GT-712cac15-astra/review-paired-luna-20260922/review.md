# Independent audit: paired Kulikov trace/residue control

Date: 22 September 2026. Review mode: clean-room proof audit and exact
algebraic replay. No authoritative file, PLAN entry, proof-graph status or
route-ledger entry was edited.

## Freeze and scope

I audited the paired continuation at
`research/route-A-20260922/GT-712cac15-astra/`, freezing the new material at

```text
candidate commit: ea4b27ae8e48b578e93c20f2adc6e48eee7cada4
01 dependency:    18a3e6c916655ad1408047f18eb9412bc0144e0e
current main:     ea544de4ceb910b4720ed4ef919cd15f7d345565
```

The packet bytes at review were unchanged from `ea4b27ae`. Direct SHA-256
hashes were:

```text
01-global-etale-trace-control.md  d49a985c7dcdd923b09cc97a850d866d3d13bf533a51240ef76ba76196e41994
02-paired-residue-basis.md        48d9bd98888ef0bfff09ef6196a9bc578f9daa52144c149b4da449b034605b21
check_kulikov.py                  a904e5ab525b2501468c3477ebd0d27d550f5f8
check_paired_residues.py          77cb60589df2392ff731505fc5ec4b34b4ce8d66f614f2046566e5c0e2b0d6c3
paired-receipt.json               236fb2b2966426da13ba523fbf959faa2d2c09e0e447e0242905f2d9ae9535a6
receipt.json                      f615c238380afb2115f0435776b751078b4a96adfa9e48d6c8adc1c47f2d46a4
```

The first checker has Git blob `c9dace1ed79704a4d1b0595cd3baf407047ab25d`;
the paired checker has Git blob
`35fd4bf2a38241b98cf161c1f03e667862f1e6ff`. I read both author notes, both
checkers and receipts, the checkpoint/handoff and literature intake.

The review scope is the 01 geometric dependency and all load-bearing claims
in 02: global regularity of `h,g`, the complete cubic trace matrix and its
determinant, the normal-first residue sign and slope-infinity extension, the
compact-tube period argument and `H^2` dimension/basis, and the paired
Jacobian/four retained contracted fibres. This is not a review of the literal
plane Route-A theorem, source coverage, or unrestricted JC2.

## Verdict

**PASS WITH SCOPE.** I found no unsupported load-bearing bridge in the
specified explicit Kulikov model. The packet proves a paired trace/residue
control on the actual non-plane affine surface `X`, with the complete degree
three normalization and all three sheets. It does not produce a Keller pair
on `A^2`, and it does not refute the literal plane implication that remains
the Route-A target.

The independent exact replay below is separate from the packet checker. The
topological `H^2` dimension and the analytic de Rham period interpretation
are reconstructed in this review rather than certified by the finite script.

## 1. The 01 dependency is sufficient at its stated scope

The three quadrics have the unique common projective zero `[1:1:1]`. Their
linear terms span the cotangent space there, so one blowup resolves the net.
The pullback of a target line is `2H-E` on
`\\bar Y=Bl_[1:1:1] P^2`; it is ample on `F_1`, hence the resulting
basepoint-free morphism to `P^2` is finite, of degree

```text
(2H-E)^2 = 3.
```

The net determinant is the displayed cubic `R_h`. Its strict transform has
class `3H-2E`, equal to

```text
K_\\bar Y - pi^*K_P2 = (-3H+E)+3(2H-E).
```

The strict transform is a smooth section of the ruling: in the finite slope
chart its equation is

```text
t(t+1) z + 2(t^2-t+1) = 0,
```

and the two points represented by `z=infinity` are smooth in the reciprocal
chart. The blowup removes the common exceptional factor from the net
determinant, so there is no extra exceptional ramification component. Thus
the only ramification divisor is this smooth `P^1`, with generic index two;
degree three then gives residue degree one and a retained third sheet.

The chosen target line has nonsingular strict transform `Cbar` of class
`2H-E`. With

```text
Y = \\bar Y \\setminus Cbar,   X = Y \\setminus M,
```

`Y -> A^2_(U,V)` is the actual finite normalizer of the target ring in the
function field of `X`, and `X -> A^2` is everywhere etale. The divisor
`Cbar+Mbar` has class `5H-3E`, ample on `F_1`, so `X` is affine. The classes
`2H-E` and `3H-2E` form a unimodular basis of `Pic(\\bar Y)`, which gives
`Cl(X)=0`; the same independent boundary classes force every unit on `X` to
be constant. These are properties of this explicit surface, not properties
of a plane source.

For later use, the boundary intersection calculation is

```text
Cbar^2 = 3,   Cbar.Mbar = 4,   Mbar^2 = 5,
intersection matrix [[3,4],[4,5]],   determinant = -1.
```

The two rational curves meet in four transverse points. Their union has
`H_1(Cbar union Mbar)=C^3` and `H_2(Cbar union Mbar)=C^2`. The restriction
map `H^2(\\bar Y)->H^2(Cbar union Mbar)` is the displayed unimodular
intersection matrix. The Gysin sequence and Poincare duality therefore give

```text
H^1_dR(X)=0,       dim H^2_dR(X)=3.
```

This is the cohomological input used by the paired basis claim; it is not a
claim that `X` is `A^2`.

## 2. Global regularity of `h` and `g`

Put

```text
F(t;U,V)=4U-4Vt^3+(1-U-2V)(t-1)^3,
h=1/F_t,             g=t/F_t.
```

The incidence equation is the complete projective-slope presentation of the
degree-three normalizer, not a monic affine truncation. On the finite slope
chart, `F_t` is a unit away from the ramification divisor `M`, so both
functions are regular on `X`. With `w=1/t` and
`G=w^3F(1/w)`, the equation `G=0` gives

```text
F_t = -G_w/w,
h = -w/G_w,
g = -1/G_w.
```

At a slope-infinity point of `X`, `G_w` is a unit because the original finite
map is etale there; hence these are regular and agree with the finite-chart
expressions. The possible zero of `G_w` is precisely the removed
ramification locus, not an omitted retained point. This verifies the global
claim, including the exceptional curve and slope infinity.

## 3. Complete trace matrix and determinant

Writing `F=a t^3+b t^2+c t+d`, with

```text
a=1-U-6V,  b=3U+6V-3,  c=-b,  d=5U+2V-1,
Delta=disc_t(F)=-432D,
```

the full cubic root-sum identities are

```text
Tr(h^2) = 2(b^2-3ac)/Delta,
Tr(hg)  = (9ad-bc)/Delta,
Tr(g^2) = 2(c^2-3bd)/Delta.
```

They include all three conjugates, including the retained sheet. Direct
substitution gives exactly

```text
1/(12D) * [[2V ell, W], [W, 2U ell]],
ell=U+2V-1,
W=U^2+7UV-U+2V^2-V.
```

The identity `W^2-4UV ell^2=D` then gives
`det=-1/(144D)`. The packet checker independently recomputes the traces in
the full `3 x 3` companion multiplication matrix; my clean-room oracle
recomputes the same result from the root-sum formulas without importing that
checker. Both exact executions pass.

## 4. Residue sign, normal factor and infinity extension

On the dense chart `F_V != 0`, use `(t,U)` on `Y` and set `r=F_t`. Then

```text
dV=-(F_t dt+F_U dU)/F_V,
Omega=dU wedge dV=(F_t/F_V) dt wedge dU,
dr=F_tt dt + (F_tU-F_tV F_U/F_V)dU.
```

Consequently, with the stated normal-first convention,

```text
omega_j = h^(2-j) g^j Omega
        = (dr/r) wedge [-t^j dt/(F_V F_tU-F_U F_tV)] + regular.
```

The polynomial identity

```text
F_V F_tU - F_U F_tV = 12 H(t),
H=t^4-2t^3+7t^2-4t+2,
```

therefore gives precisely

```text
rho_j = -t^j dt/(12H(t)),       j=0,1,2.
```

The minus sign is correct: changing from `(t,U)` to `(t,r)` gives
`dt wedge dU = -dr wedge dt/(F_V F_tU-F_U F_tV)`. No extra factor two is
inserted. The normal index has already appeared as the simple vanishing of
`Omega` along the ramification divisor, while `h` and `g` each have their
simple normal pole.

At `t=1/w`, with `\\widetilde H(w)=w^4H(1/w)` and
`\\widetilde H(0)=1`,

```text
rho_j = w^(2-j) dw/(12 \\widetilde H(w)).
```

This is regular at the retained point at infinity for `j=0,1,2`. The
degree-three mutation `j=3` has a pole there, which is a useful sign/index
control and is rejected by the packet checker. Since the forms are global
sections of `Omega_Y^2(M)` and the displayed residue is regular on
`M=\\bar M\\setminus(Cbar\\cap Mbar)`, equality from the dense coordinate
chart extends across any point where `F_V=0`.

## 5. Period independence and the `H^2` basis

The four roots `r_i` of `H` are distinct (`disc(H)=16256`) and are exactly
the four transverse points `Cbar intersect Mbar`. For a small positive loop
`gamma_i` in `M` around `r_i`,

```text
integral_gamma_i rho_j = -2 pi i * r_i^j/(12 H'(r_i)).
```

Take a small normal circle bundle over `gamma_i`; it is a compact torus
`T_i` in `X`. The logarithmic expansion gives, with the compatible product
orientation,

```text
integral_T_i omega_j
  = -(2 pi i)^2 * r_i^j/(12 H'(r_i)).
```

The four period columns have rank three: a relation among `j=0,1,2` would
give a degree-at-most-two polynomial vanishing at all four distinct `r_i`.
If a linear combination of the `omega_j` were exact on `X`, its integral over
each closed torus would vanish by Stokes. Thus the three classes are
independent in analytic, hence algebraic, de Rham cohomology. The 01
Gysin/Poincare calculation gives `dim H^2_dR(X)=3`, so they form a basis.

This is stronger than a nonzero local residue-density assertion: the actual
compact source cycles have nonzero periods. It still says nothing about
whether an analogous period exists for a literal polynomial-plane trace
pole.

## 6. Paired Jacobian and four retained contracted fibres

On `Y`, implicit differentiation gives

```text
partial_U h = -12H/(F_V F_t^2),
dh wedge dg = (12H/F_t^4) Omega.
```

Since `g=t h`, this is equivalently

```text
dh wedge dg = 12 Phi(h,g) Omega,
Phi(h,g)=g^4-2g^3h+7g^2h^2-4gh^3+2h^4.
```

To check the contracted curves, write

```text
F=F_U U+F_V V+F_0,
B=F_V F_0' - F_tV F_0 = -12t^2(t-1)^2.
```

On the affine incidence line at fixed `t`,

```text
F_t=(12H(t) U+B(t))/F_V(t).
```

For each root `r_i` of `H`, both `F_V(r_i)` and `B(r_i)` are nonzero, so
`F_t=B(r_i)/F_V(r_i)` is nonzero at every affine point of that line. The
projective line has one point at target infinity; the strict-transform
equations of `Mbar` and `Cbar` have resultant `-6H(t)` and are transverse.
Therefore at `H(r_i)=0` their unique boundary points coincide, and the
remaining fibre is `P^1` minus one point, namely `A^1`, entirely contained
in `X`. On it `h=F_V(r_i)/B(r_i)` and `g=r_i h` are constant. These are
genuine retained critical curves for `(h,g)`, not zeros only on the removed
prime.

The independent oracle checks the `B` identity, the two coprimality tests,
the boundary resultant/transversality, and the Jacobian formula directly.

## 7. First bad bridge and surviving suffix

There is no first bad bridge inside the reviewed packet at its stated
explicit-surface scope. The first unsupported extension remains exactly the
one identified by the author:

```text
global coframe + factorial/unit-free affine surface + one missing f=1 prime
  ==> the literal plane trace regularity / coordinate-generation conclusion.
```

The surface is a classical non-plane Kulikov surface. It has `H^2_dR(X)=C^3`
and the pair `(h,g)` contracts four retained `A^1` fibres, so neither the
paired trace system nor the period basis supplies polynomial source
coordinates. The packet therefore does **not** refute a theorem retaining
`X=C[x,y]`, `J(P,Q) in C*`, the actual complete normalization, and all
source-coordinate compatibility. It also does not prove trace regularity for
that literal plane, chart coverage, or unrestricted JC2.

The author literature note correctly leaves novelty of the explicit adapter
unresolved and the receipts correctly say that the full repository gate and
Lean were not run. The only presentation recommendation is to keep the
notation `Y=\\bar Y\\setminus Cbar` explicit whenever saying “complete
normalizer,” and to call `H^2_dR` cohomology rather than `H_2` if the latter
notation is used elsewhere. Neither is a mathematical repair.

## Clean-room execution

The packet checkers were run as:

```text
python3 -B research/route-A-20260922/GT-712cac15-astra/check_kulikov.py
python3 -B research/route-A-20260922/GT-712cac15-astra/check_paired_residues.py
```

Both returned their recorded exact-identity PASS statuses. The independent
oracle, which imports no packet checker, was run as:

```text
python3 -B research/route-A-20260922/GT-712cac15-astra/review-paired-luna-20260922/independent_oracle.py
```

Environment: Python 3.14.6, SymPy 1.14.0. It returned
`PASS-clean-room-paired-identities` with 20 exact checks. Its SHA-256 is
`430cfac751652ea54ede59126f9b03c7627ecba29bc6bb34ca018656fa21cbb9`.

```text
full repository gate: NOT RUN
Lean:                 NOT RUN
Route-A source-plane adapter: OPEN
unrestricted JC2:     OPEN
```
