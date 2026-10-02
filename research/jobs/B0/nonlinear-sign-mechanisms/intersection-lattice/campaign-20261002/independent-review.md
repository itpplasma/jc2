# Independent Luna review: intersection-lattice

**Disposition: local claims pass; global source claim remains open.** The original
archived49 `n=1` polynomials and marks are preserved. The local Newton branches,
contact orders, blowup counts, integral boundary data, and residue defect are
internally consistent and follow from the stated source. They establish no global
inequality for the complete original RNS source.

## Frozen review inputs

- Review base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
- Worktree patch digest: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- The target subtree had no uncommitted changes. The worktree had unrelated
  untracked paths outside this subtree; none is an input to this review.
- Author packet `freeze.json` records its own initial base
  `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3` and patch digest
  `ed04ebe05cdcc5c66a2970297e079f13dbf0ffc83f46b0e88e8d4da83d9e516c`.
  Its artifact hashes were independently checked:

  - `result.md`: `755ae8780ad2c8b8c5e0ddf03b1ccb7fadbebd3b445c2fc64bae44f8658c9d13`
  - `certificate.json`: `9e3610ec321e0ff08ebdb2f7b919e3aa22940b8e8aba9ed06e9414cfed6dd7c9`
  - `inputs.json`: `6b064a672362b6503bbd1114a42a17bc9fb8b9a619120dcb8e5f8a0feb14f863`
  - `check.py`: `242ce823898a41b700a519ea094863d1983c7b4aef43102f520a6d73dbed920f`
  - `review.patch`: `ed04ebe05cdcc5c66a2970297e079f13dbf0ffc83f46b0e88e8d4da83d9e516c`

- `inputs.json` pins four historical inputs at archive commit
  `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, with hashes, respectively:
  `64c8ac7bd66c5056dfe26553352bce66b219f78ee41ededb862db7d8055dd2dd`,
  `5b7c9a4a5bef60314471e7429992d73ee825e65a09d77259fd7fc95ef3835ae1`,
  `7d6f92297f260e4f8f6684613577c4f40ba37a9234d3b25981c8762ff390c2b1`, and
  `c72521bc037147938dc13873ccb64b10297d63944afa5c11a2eeba94a5402c1f`.
  Its remaining listed input hashes are already preserved verbatim in the
  checksummed `inputs.json`; no local edit to those inputs was used.

## Independent mathematical audit

Keep exactly
`f=x^12*y^2/4-(1-x^2)^3`,
`A=x^10*y^2/4+3-3*x^2+x^4`, `B=A*(1-f)-1`, `h=16*x*y^2*f^2`,
`a=B+h`, `b=-x^3*y/2+h`, `P=h^2+a`, `Q=h^3+(3/2)h*a+b`, and `T=Q^2-P^3=fH`.
The packet retains the original selected factor and its marks. As stated, this is
an RNS polynomial control with `J(P,Q)=1 mod f` and `H|f=x^-6`, while
`J(P,Q)(0,0)=0`; it is not a Keller pair. Nothing here licenses replacing its
complement or transferring it to an actual constant-J source.

At either marked point, `t=1/x`, `q=-x^3*y/2`, `p=t^2-1`, and `g=q^2-p^3`
give `f=t^-6*g` and `dx wedge dy=(t/q) dt wedge dg`. Since `q=+i` or `-i` is a
unit, `(t,g)` are regular parameters. Substitution into the unchanged `T/f`
gives the claimed closure `F=t^28*H`; its restriction at `t=0` is
`-3072*g^7*(g-1)^2`, so the local Weierstrass degree at `g=0` is seven.

The lower hull vertices in `(g,t)` are `(0,34),(1,24),(5,4),(7,0),(9,0),
(11,6)`. The three negative-slope edges have slopes `-10,-5,-2`. Their edge
polynomials are `1+3v`, `v*(v^4+3v^2+3)`, and `v^5*(1-3072v^2)`.
The nonzero roots are simple: the first is `-1/3`; the middle has four simple
roots since its derivative has no common root with `v^4+3v^2+3`; the last has
two simple roots `v=+-1/sqrt(3072)`. Their counts total seven, matching the
Weierstrass degree, so the local complementary germ is complete. The positive
and horizontal hull edges do not add branches through `(t,g)=(0,0)`. Thus the
contact multiset with `f` is `10,5,5,5,5,2,2`, with total 34 at each point.
The two q-values are distinct points on the same `E3`, so each requires its own
ten successive free blowups; after the first three blowups at `x=infinity,y=0`,
the two arms separate all seven branches at contact levels 2, 5, and 10.

The partial boundary has 25 curves: the two retained axes, `E1,E2,E3`, and ten
curves on each arm. Starting from the unimodular `P1 x P1` boundary basis, these
ordinary point blowups preserve an integral basis. The listed intersection
matrix and determinant 1 are compatible with this sequence, and the canonical
orders are consistent with adjunction and the coordinate volume form. Along
the last divisor on either arm, `ord(omega)=11`, `ord(f)=4`, and `ord(H)=6`;
the residue defect is therefore `11-4-6=1`. The all-local-branches repair does
not alter that invariant defect.

The global intersection ledger remains incomplete. Initially
`f.H=(12,2).(88,22)=440`. The three `x=infinity,y=0` blowups remove
`2*22+2*20+2*18=120`; the two fully resolved local clusters remove
`34+34=68`. The strict transforms therefore retain intersection 252. Neither
this packet nor its certificate assigns all remaining finite and boundary
intersections to globally marked complementary primes.

## Scope and first unsupported step

No derived inequality applies to the complete original RNS source. The local
calculation shows that this non-Keller control survives the specified integral
and proximity constraints at both positive-defect points. It neither
contradicts a theorem for constant-J sources nor establishes that a hypothetical
Keller source has the same global incidence data. The first unsupported step
for the proposed next producer is to derive, from both full polynomial output
equations together with the global constant-Jacobian condition, a restriction
on the complete globally marked intersections and account for all remaining
252 units. Affine disjointness of the selected factor from the whole
complement, and a complete marking of that complement, are also not established
by the local cluster calculation.

**Exact no-go scope:** no local integral-lattice, characteristic-adjunction,
or complete complementary-branch proximity obstruction at these two points
rules out this preserved control or forces its positive defect to vanish. The
global marked-boundary inequality for a complete RNS Keller source remains
unproved and is not tested by the unfinished ledger.
