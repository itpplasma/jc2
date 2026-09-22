# Independent audit: frozen nine-sheet nonzero-edge control

22 September 2026. Fresh Luna reconstruction of the frozen Astra packet. I
did not edit the author packet, `PLAN.md`, the proof graph, the route ledger,
or any authoritative status file.

## Freeze and verdict

The audited candidate is author commit `3f1ec8a6`, over base
`7eaa23fb92a3698f3f251ae50090d587387d5072`.

```text
nine-sheet-control.md  3e1ada7da3d826cfde8442cfc06902e82fbcd08badffb8ce139d6fe26935cd2a
check_nine_sheet.py    96889a148a32bf30c1e119b04a9a0784906743023fe8897f711e997ffccf2fd6
```

The frozen checker was rerun from the repository root and exited 0. Its exact
permutation, lattice, Euler, polynomial, and framing assertions all passed.
I also replayed the group/orbit/lattice and polynomial calculations in a
separate short exact-arithmetic command; those checks passed independently.

```text
VERDICT: PASS
```

This is a scoped pass for the claimed actual end-action control. It is not a
Keller-source theorem or a JC2 conclusion.

## Reviewed scope

I audited, in dependency order:

* the explicit polynomial target and its two-pair end
  `C_(4,23)(T(3,4))`;
* the birationality/finite-normalization certificate and the smoothness of
  every finite normalization branch;
* the based companion and cable presentations, including both literal
  peripheral inclusions;
* the common transitive degree-nine action of the full amalgam, all peripheral
  orbits and lattices, and the retained/missing fillings;
* both Seifert-orbifold Euler computations, the transfer relation, the solid
  torus `Q`, the regular cable filling, and the solid torus `N`;
* the missing-cap lattice, source-sphere filling, unknot identification,
  preferred-longitude sign, and surgery coefficient `n=-3`; and
* the nonzero companion invariant `X`, `S_edge`, the framing formula, and the
  numerical transverse equality.

The scope stops before extension across finite target singularities, a finite
normalization containing the original polynomial plane, finite-branch
source Euler/defect identities, or a globally regular Keller coframe.

## Reconstruction and evidence

### 1. Polynomial target and end

For

```text
p=t^12+t^7,
q=t^16+(4/3)t^11+(2/9)t^6-(4/81)t,
```

the binomial expansion of `p^(4/3)` gives the displayed truncation

```text
q=p^(4/3)-(5/243)t^-4+(8/729)t^-9+O(t^-14).
```

With `z=p^(1/12)`, inversion gives
`t=z(1-(1/12)z^-5+O(z^-10))`; hence the first two relevant terms are
`-(5/243)z^-4+(1/243)z^-9`. The gcd chain is
`gcd(12,16)=4`, `gcd(12,16,-4)=4`, and
`gcd(12,16,-4,-9)=1`. Thus the three leading clusters and four strands per
cluster are resolved by the `z^-9` term, giving the two-pair data
`(m,r,s,beta)=(4,3,4,-9)` and `a=4*4*2-9=23`. The lower terms are below the
actual separation scale on a sufficiently large face, so this is the actual
braid, not only its puncture permutation. The target writhe is
`w_Q=(16-4)12+3(-9+12-16)=105`, so
`c_inf=w_Q-16+1=90`, and `B=ma-c_inf=2`.

The certificate

```text
H(p,q)=q^3-p^4+(5/81)pq
      =(1/81)t^23+(58/2187)t^18+(86/6561)t^13
       -(28/19683)t^8-(64/531441)t^3
```

is nonconstant. Therefore the field degree
`[C(t):C(p,q)]` divides `12`, `16`, and `23`, hence is one. Since `t` is
integral over `C[p,q]` from the monic equation `T^12+T^7-p=0`, the
normalization is finite and is `C[t]`. Finally,
`p'=t^6(12t^5+7)`; `q'(0)=-4/81` and `q'` modulo `12t^5+7` is `80/81`.
Thus `gcd(p',q')=1`, so each finite normalization branch is smooth (finite
image singularities can still be multi-branch). These calculations establish
the claimed actual polynomial target, while making no finite-singularity
extension claim.

### 2. Full based amalgam action

The companion presentation
`<x,y | x^3=y^4=h_0>` has
`m_0=xy^-1` and `ell_0=h_0m_0^-12`; the abelianizations are respectively 1
and 0, and `h_0=m_0^12ell_0`. For the `(4,23)` cable, with
`b=m_0^6ell_0`, the determinant `4*6-23=1` gives the presentation

```text
<q_c,t,h | [q_c,h]=[t,h]=1, q_c^4=h>,  b=q_c t,
m_0=b^4h^-1, ell_0=b^-23h^6,
m_1=t, ell_1=ht^-92.
```

The outer formulas recover `b=m_0^6ell_0`, and the inner formula is
`h=92m_1+ell_1`; their homology gives `m_0=4m_1` and `ell_1=4ell_0`.
Thus the action below is on the actual amalgam with the same connector frame.

With

```text
x=(0 1 2)(3 4 5)(6 7 8),  y=(1 2 3 4)(5 6 7 8),
q_c=(1 3 6 5),             t=(0 1),
```

and `h_0=h=1`, right-to-left composition gives
`sigma=m_0=xy^-1=(0 1 5 6 3)`, `b=q_ct=sigma^-1`,
`b^4h^-1=sigma`, `b^-23h^6=sigma^-12`, and
`ell_1=t^-92=1`. The companion generators are transitive on all nine sheets.
The cable subgroup has orbit
`O_*={0,1,3,5,6}` and four singleton orbits. The inner peripheral subgroup
has the missing orbit `{0,1}` and seven singleton orbits. The missing meridian
cycle has length `e=2`; all retained normal cycles have length one. The
peripheral action therefore extends by the standard meridional fillings to a
degree-nine branched cover of the target 3-sphere, with exactly the stated
missing/retained marking.

### 3. Lattices and Seifert fillings

On `O_*`, closure of `m_0^i ell_0^j` is exactly
`5 | (i-2j)`, so the full source lattice is

```text
Lambda_0=<M=(5,0), U=(2,1)>.
H=(12,1)=2M+U,
h_*=(23,4)=3M+4U.
```

The singleton boundary lattices are full, and their normal fillings really
map to the target `m_0` or `m_1` as stated. There is no degree-only replacement
of an edge map.

For the companion cover, the order-three generator has only 3-cycles and
there is one fixed point for the order-four generator. Hence the lifted base
has one cone of order four and five boundary components. The exact Euler
calculation is

```text
9(1/3+1/4-1)=-15/4=2-2g-5-(1-1/4),  g=0.
```

Filling the four singleton leaves is regular for the companion fibre. Transfer
of the target relation `h_0=12m_0` gives nine lifted fibres on the left, while
the four fixed `m_0` lifts vanish as filled leaf meridians and only `M` remains
on the right; hence `9[H]=12[M]`. A one-cone Seifert solid torus has
`H=4 eta`, so `M=3 eta`, `U=-2 eta`, and `h_*=eta`. Its primitive meridian is
`s_Q=2M+3U`, mapping to `(16,3)`. In the source edge lattice,
`det((2,3),(3,4))=-1`; hence attaching `Q` is a regular filling for the
cable fibre, not merely a numerical degree match.

On `O_*`, the cable order-four generator has one 4-cycle and one fixed point;
the base has four inner and one outer boundary and

```text
5(1/4-1)=-15/4=2-2g-5-(1-1/4),  g=0.
```

After the three retained inner fillings and the regular outer `Q` filling,
the remaining piece `N` is Seifert over a disk with one order-four cone,
hence is a solid torus. This uses the actual source edge slope and does not
assume a source-sphere filling in order to infer the solid-torus type.

### 4. Cap, source sphere, and framing

The missing peripheral lattice is exactly

```text
<m_M=(2,0), lambda=(-90,-1)> in (m_1,ell_1),  index 2.
```

Here `lambda=-ell_1-90m_1` is the prescribed cap image. Since `B=2` and
`e=2`, the primitive cable fibre is
`h_*=m_M-lambda`. Transfer of `m_0=4m_1` through the distinguished cable
cover, with the three retained meridians killed, gives `M=4m_M`: the sole
outer degree-five transfer curve is `M`, while the inner transfer is the
degree-two missing curve `m_M` after the singleton meridians vanish. Combining
this with `M=3h_*` yields in `H_1(N)`

```text
4m_M=3(m_M-lambda),  m_M=-3lambda,  h_*=-4lambda.
```

The regular fibre of the one-cone solid torus has multiplicity four in its
primitive core class. Since `(m_M,lambda)` is a basis of the degree-two source
boundary lattice, `h_*=-4lambda` therefore makes `lambda` primitive in
`H_1(N)`. The literal `lambda` filling is `S^3`; the cap core is an unknot.
The null boundary slope in this source sphere is
`ell_K=m_M+3lambda`, with
`pi_*(ell_K)=(-268,-3)` and
`det(pi_*(lambda),pi_*(ell_K))=2>0`. Thus it is the preferred longitude in
the inherited orientation and
`m_M=ell_K-3lambda`, i.e. `n=-3`. Filling by `m_M` is consequently the
literal `-3` surgery on the unknot. The restored retained cores remain
marked; drilling the seven of them recovers the same nine-sheet end cover.
The linking sum is forced, not assigned:
`sum_i lk(K_cap,R_i)=90(-3)+2=-268`.

### 5. Nonzero edge and transverse equality

The single companion component has
`(D,delta,nu)=(9,5,1)`, `Delta=48-23=25`, and

```text
X=48*5-25*9=15 != 0,
S_edge=D*delta/X=3,
n=e*S_edge/(B*S_edge-m*e)=6/(6-8)=-3.
```

Thus `n+e=-1`. The cap knot is the unknot, so `tau=0` and the one-strand
transverse unknot has `sl=-1`; the numerical value is exactly
`n+e=sl(beta_M)=2 tau(K_cap)-1`. The displayed Laurent chart
`x=t, y=-t^-2+c t^-3` has `q=1`, `e=2`, writhe zero, and framing `-3`,
which independently demonstrates the local chart arithmetic. It is only a
local control, not a global finite map, and the packet does not use it as one.

## Required audit record

```text
REVIEWED SCOPE:
  The explicit polynomial two-pair end, full based cable/companion amalgam
  action, all peripheral lattices and retained fillings, Seifert solid-torus
  calculations, source-sphere cap filling, and nonzero-edge framing/equality.
  The scope is an actual end-action control, not a Keller-source realization.

FIRST BAD BRIDGE: none within this scope.

EVIDENCE:
  The frozen exact checker passed; independent exact permutation/lattice/
  polynomial replays passed; the displayed group, transfer, Euler, filling,
  orientation, and framing equations reconstruct consistently.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES:
  All Sections 1--6 of nine-sheet-control.md, including the falsified
  implication that complete end/action/cap data alone force a strict
  transverse violation.

UNNECESSARY DEPENDENCIES:
  None load-bearing within the reviewed scope. The finite checker is support
  only; the all-integer lattice claims follow from the displayed congruences.

NON-CLAIMS:
  No extension across finite target singularities; no complete finite
  normalization containing the original polynomial plane; no finite-branch
  source Euler/defect ledger; no globally regular Keller coframe; no actual
  Keller pair; no unrestricted JC2 conclusion.

REOPENING CONDITION:
  Reopen if the based cable/companion connector or orientation changes, if a
  retained filling is replaced by degree/count data, or if the end-action
  control is promoted to a claim about a global Keller source without an
  explicit finite-singularity/source extension.
```
