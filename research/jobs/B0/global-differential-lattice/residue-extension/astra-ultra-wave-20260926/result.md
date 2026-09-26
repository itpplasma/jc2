# Residue extension after retaining the complete cusp conductor

2026-09-26. **Genuine narrowing / scoped no-go; author result, independent
review required.** Consumer `B0_NEW_GLOBAL_INPUT`; no state promotion.
Base HEAD: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.

The repaired same-pair control below has every cusp point retained, a
nontrivial conductor at each of them, and six positive finite missing
defects. Thus adding the complete within-factor cusp residue module to the
known exact-J controls does not yield the missing boundary sign. This is a
localized source, not a polynomial Keller counterexample.

## 1. Scope and first tested failure

Use the canonical `R=C[P,Q]⊂S=C[x,y]`, `K=Frac R`, `L=Frac S`, and integral
closure `A` only for the intended polynomial source. For the controls below
the source is explicitly `B=C[x,y,1/(x(x²+1))]`; it is never identified with
`S` or `A`. The complete common pair and full Jacobian are retained.

For the intended source, étaleness identifies completed local cusp germs.
The coprime cusp is analytically irreducible, and its other points are
smooth. Two distinct global factors therefore cannot meet in affine `S`;
their ideals are comaximal. This proves affine cross-factor Ext vanishing
(also as `S`-modules: a Bezout identity annihilates any cross-supported Ext).
It says nothing about a compactification or a within-factor conductor.

Test 1 was the proposed repair that residues should agree where components
meet after allowing the forced cusp twist. It fails on the identity source.
For `P=x,Q=y,T=y²−x³`, the toric chart `x=t²v,y=t³v` gives

    θ_H=(3y dx−2x dy)/(6T)=dv/[6tv(1−v)].

Multiplication by the forced exceptional factor `t` makes this logarithmic
near `t=0,v=1`. Its residues are `0` on `t=0` and `−1/6` on `v=1`.
Their values disagree at the crossing in this fixed local frame. This is
allowed: in SNC coordinates `(a,b)`, the forms `da/a,db/b` have independent
residues `(1,0),(0,1)`. Scalar gluing in `O_(D1∪D2)` is consequently the
wrong module for logarithmic residues, even after the calibrated twist.

## 2. Common compactification of the original complete control

Write

    z=x²+1, h=xy−1, g=h+8x²z⁴,
    P=z², Q=z³+h/(4x²z), J(P,Q)=1,
    Q²−P³=h g/(16x⁴z²).

The two factors are prime and comaximal in `B`. Compactify the SAME source
as `P¹_x×P¹_y`, with boundary `x=0,+i,−i,∞` and `y=∞`. The two curve
closures are the graphs `y_h=1/x`, `y_g=1/x−8xz⁴`. Their only contacts are:

| mark | local comparison | intersection length |
|---|---|---:|
| `x=0,y=∞` | `w_g−w_h=8x³z⁴/(1−8x²z⁴)`, `w=1/y` | 3 |
| `x=+i,y=1/i` | `y_g−y_h=−8xz⁴` | 4 |
| `x=−i,y=−1/i` | same | 4 |

At `x=∞` the graphs end at different `y` values, `0` and `∞`. Thus all
eleven boundary intersection conditions are explicitly retained. These
lengths describe the structure-sheaf normalization sequence, not equality
conditions on logarithmic residues. Blowing up this one compactification
resolves these contacts without changing the source or its marks.

They also compute the local cross-branch extension groups exactly. For
two graph branches `D_j:(w−f_j(x))=0` in the smooth completed surface,
resolve `O_(D1)` by multiplication with `w−f_1(x)`. Applying
`Hom(−,O_(D2))` gives

    Ext¹(O_(D1),O_(D2)) ≅ C[[x]]/(f_2−f_1).

Consequently the three groups above have lengths `3,4,4`. Their existence
does not select a nonzero extension class of the actual residue module.
At an SNC crossing the actual logarithmic residue image is the split
sum `O_(D1)⊕O_(D2)`, selecting zero in the cross-piece Ext group.

## 3. Test 2: repair by retaining every cusp point and conductor

Keep the SAME pair and source, and translate the target cusp centre:

    U=P−2=z²−2, V=Q, T*=V²−U³.
    N=4x²z⁴+xy−1,
    F=N²−16x⁴z²(z²−2)³,   T*=F/(16x⁴z²).            (1)

The multiplier in (1) is a unit of `B` and is never discarded. The entire
divisor now has ONE prime factor. Indeed, as a quadratic in `y`, `F` has
discriminant `64x⁶z²(z²−2)³`. The quartic

    f(x)=z²−2=x⁴+2x²−1

is squarefree, so it is not a square in `C(x)`. Gauss's lemma over the UFD
`C[x,1/(xz)]` proves irreducibility of `F` in `B`.

The complete normalization over `B` is

    C~=Spec C[x,1/(xz),t]/(t²−f(x)),
    U=t², V=t³, y=1/x+4xz(t³−z³).                    (2)

The displayed ring is smooth. It is finite over the curve ring, since `t`
is integral; their fraction fields agree because `t=V/U`. It therefore is
the normalization, including `t=0`. Its smooth projective completion is
the genus-one double cover of `P¹_x` branched at the four simple roots of
`f`; it has two points at infinity, with `t~±x²`.

The retained/missing marks also come from the finite normalization of the
SAME surface map. Explicitly, `Frac B=C(x,Q)` and the integral closure of
`C[P,Q]` in this field is `A_control=C[x,Q]`: it is normal and finite free
of rank four, with equation `x⁴+2x²+1−P=0`. Moreover
`B=A_control[1/(xz)]`. Thus the omitted divisors `x=0,+i,−i` are actual
missing divisors, and (2) is the normalized base change of this finite
map. Although `A_control` is an affine plane, it is NOT a replacement
Keller source: its coordinate Jacobian is `J_(x,Q)(P,Q)=4xz`, and the
original volume form is `dx∧dy=4xz dx∧dQ`.

All FOUR points `t=0` are retained: there `z²=2`, hence `xz≠0`. They map
to the cusp centre `(U,V)=(0,0)`. At each, the completed plane curve ring
is `C[[t²,t³]]`, with normalization `C[[t]]`, conductor `t²C[[t]]`, and
delta invariant one. The cusp-log residue image is exactly

    C[[t²,t³]] + t^(−1) C[[t²,t³]] = t^(−1) C[[t]],

because `res θ_E=1/6`, `res θ_H=−1/(6t)`. This is precisely the same
local module and forced cusp-exceptional twist as for the identity map;
there are no missing cusp-zero holes left in this repaired control.

For the generator `T*` in `B`, retain its residue differential and unit:

    η_(T*)=dx/(T*)_y=2xz dx/t³=dt/t²,    H_(T*)=1.

For the polynomial prime equation `F`, these become

    η_F=dx/(8x³zt³), H_F=1/(16x⁴z²),
    H_F dt=t²η_F.                                  (3)

Both conventions give exactly the same defect. Every missing point is:

| missing mark | number | `t` value | `ord η_F` | `ord H_F` | Δ |
|---|---:|---|---:|---:|---:|
| `x=0` | 2 | `+i,−i` | −3 | −4 | +1 |
| `x=+i,−i` | 4 | `+sqrt(−2),−sqrt(−2)` on each | −1 | −2 | +1 |
| `x=∞` | 2 | infinity, pole order 2 | 9 | 8 | +1 |

At each retained cusp point `ord η_F=−2`, `ord H_F=0`. These are all
zeros/poles in (3): `div η_F` and `div H_F` have degree zero, as required
on the genus-one normalization. The map `t:C~bar→P¹` has degree four;
its six finite ramification points and two infinite ones all have index
two. The complete Riemann–Hurwitz count is `8`, as it must be.

This does not rely on a disjoint collection of curve examples. On the SAME
`P¹_x×P¹_y` the new irreducible curve has two boundary branches of contact
three at `(0,∞)`, ordinary nodes at each `(±i,1/(±i))`, and two branches
of contact five at `(∞,∞)`. The latter have `y~−12x⁵` and `y~−8x⁹`.
Together with its four retained cusps, these account for delta invariant
`3+1+1+5+4=14`; its bidegree `(16,2)` has arithmetic genus fifteen, giving
geometric genus one. These data retain every branch on a single common
compactification; no fictitious node source was substituted.
The same resolution of the two completed branch modules computes boundary
cross-branch Ext lengths `3,1,1,5` for this repaired one-factor control.

## 4. What the corrected extension question still needs

After SNC resolution, the local residue sequence has independent residue
pieces. A meromorphic two-generator lattice always extends with a
sufficient finite boundary twist: choose a local frame for the locally
free SNC logarithmic cotangent sheaf and clear the finitely many poles of
both rational generators. This is also true of (1)–(3). Existence of such
an extension, even with every retained cusp conductor specified, imposes
no sign by itself. An unspecified twist or unrelated compactification
cannot supply the missing source theorem.

A concrete hypothesis absent here is extension of the SAME differential
frame over every finite source prime of the original affine plane. In a
polynomial Keller source, `dP,dQ` and their inverse frame are regular in
`Ω¹_(C[x,y])` at all such primes. In this control the dual derivation has

    D_U(x)=Q_y=1/(4xz),

which has poles at `x=0,+i,−i`; generically `Q` itself has pole orders two,
one, one there. Thus this source fails a full transition-matrix condition,
not merely a determinant condition: its determinant is still exactly one.
Equivalently, the matrix fails the intersection of the finite-prime DVR
lattices that recovers the fixed affine polynomial cotangent lattice.

**First gap:** no theorem here transports this finite-source regularity,
on a compactification with the complete marked `A²` boundary, to an upper
bound on the clean finite missing defects at infinity. The repaired
localized control shows that retained cusp conductors and residue-extension
existence are insufficient inputs to that implication.

**Conditional suffix:** an independently proved source theorem excluding
positive clean finite defects would combine with archived
`Δ=e/gcd(e,I)−1` and the reviewed positive lower bound in its exact
literal-RNS scope. None of those source-global exclusions is proved here.

**Next distinct test:** prescribe the boundary twist from the fixed
polynomial `Ω¹_(A²)` frame and its actual birational transition matrices,
including all exceptional components, rather than from residue modules
alone. Prove a restriction at clean finite missing branches or produce an
exact same-pair counterexample to that prescribed restriction. The failed
mechanisms above should not be repeated as independent progress.

`certificate.py` checks exact differentiation, irreducibility inputs,
normalization equations, local branch orders, and polynomial identity /
triangular calibrations; a nonconstant-J mutation is deliberately rejected.
It is a finite exact oracle, not a proof of a universal source statement.
Archived inputs were recovered with `git show` at commit
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`; hashes are in `freeze.json`.
No shared state, rules, scripts, or other worker artifacts were edited.
