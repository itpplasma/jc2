# Independent Luna review: repaired D18 G3 proof

**VERDICT: PASS**

## Frozen inputs

Reviewed `proof.md` with SHA-256
`3bae0b34d2ae9cf1b909147b0063f8e38f21164546d38a53813fb3bc11ea2acf`,
and the frozen `candidate.patch` with SHA-256
`c57dab3e7682f3403823636810a8d05a7b331ab40c3f1c04b9aeab4e95ab69b8`.
The stated base `cd38ce690f49f54f976d10c424cb0df70f7a04f8` exists in the
checkout. The cited local primary PDF has SHA-256
`c3828c7911619aff1c3ffa86bdb00f3822ab30c4f4af23f6abdb2baff6a4afab`.
I independently read its Corollary 1.6 and proof (arXiv:1605.09430v2,
printed p. 5), the preceding definition of `L`, the exact chart proof and
its prior review, and the D18 corner-bridge reconciliation.

## Reviewed scope

Under the stated common original-plane chart hypotheses in `C[f,u]`,
including the finite Laurent expansions, E1 exponent bounds, exact
u-degrees `(18,27)`, ordinary degrees `(72,108)`, and constant nonzero
Jacobian, the proof establishes

`beta4 = [f^4] beta = 0`, `[f^2] b17 = 0`,
`[f^3] c26 = 0`, and `[f^2] c26 = 0`.

The first two are precisely the local G3 equalities needed for the
successor-window criterion in the existing D18 chart review. This is a
conditional chart result: it applies to a pair already admitted to the
specified D18 chart/cell. It does not establish chart admission from an
arbitrary row-8c source.

## Findings

The total-degree eliminations are valid. In `P`, the degree-74 and
degree-73 terms successively force the `f^2` and `f^1` coefficients of
`b18` to vanish, leaving a nonzero constant coefficient `b`; no term
with `j <= 17` reaches degree 72. The same descending argument in `Q`
forces the `f^3`, `f^2`, and `f^1` coefficients of `c27` to vanish and
leaves its nonzero constant coefficient `c` at degree 108. The possible
degree-109 contribution involving a beta term is covered by the already
vanished degree-111 coefficient.

For weight `w(f)=1, w(u)=-1`, the chart terms have weight at most 2,
with equality only from `f^3u` and `beta4 f^2`. The coefficient bounds
and the just-proved top-coefficient vanishings therefore give the stated
weight-36 P face and show that its full support lies in `i-k <= 36`.
Its face polynomial is
`H(T)=(T+beta4)^17(b(T+beta4)+a)`, `T=fu`, `a=[f^2]b17`, with degree
18 and leading coefficient `b != 0`. Thus a nonmonomial `H` really is
a nontrivial exposed Newton edge in coordinates `(x,y)=(u,f)`; the
orientation is slope `+1`.

The endpoint issue in the earlier review is repaired. It is not necessary
that the constant term of `H` be nonzero. If `beta4 != 0`, `H` has a root
at the nonzero value `T=-beta4`; hence it cannot be the only monomial of
degree 18. If `beta4=0` but `a != 0`, then
`H=T^17(bT+a)` is also nonmonomial. Consequently, if either desired G3
equality fails, the exposed face is a genuine slope-one edge.

The primary-source import applies at exactly this strength. Corollary 1.6
states that for `P,Q` in `L=K[x^{1/l},x^{-1/l},y]` with bracket in
`K^*`, the Newton polygon of `P` has no edge of slope 1. Taking `l=1`,
`K=C`, `x=u`, `y=f` satisfies its hypotheses; the sign change in the
bracket is immaterial. The corollary is in §1, before the paper's later
minimal-pair and standard-pair restrictions. It requires neither
minimality nor standardness. It rules out the edge above and forces `H`
to be a monomial. Degree 18 then makes `H=bT^18`; its factorization gives
`beta4=0` and then `a=0`. No unproved endpoint or full-polygon claim is
used.

The separate weighted-Jacobian coefficient calculation also checks out.
If `z=[f^3]c26` is nonzero, the unique weight-55 Q face is
`z f^55(T+beta4)^26`. Its bracket with the weight-36 P face has nonzero
`T^43` coefficient `-54bz`, contradicting that `J` is constant. Thus
`z=0`. At weight 54, the P and Q face bracket must vanish and gives
`2HK'-3H'K=0`. Since `H,K` are nonzero, this is equivalent in `C(T)`
to `(K^2/H^3)'=0`, hence `K^2=C H^3`. If `a != 0`, the orders at
`T=-beta4` are respectively even and 51, impossible. With `a=0`, the
identity forces `K` to be a scalar multiple of `(T+beta4)^27`, so the
displayed form of `K` forces `d=[f^2]c26=0`. This part uses the explicit
Q-side E1 bound `q1=3`; it is sound but not needed for G3 once
Corollary 1.6 is used.

## Audit card

**FIRST BAD BRIDGE:** none in the frozen repaired proof.

**REPLACEMENT ARGUMENT:** the source's slope-one corollary applies to the
actual polynomial Keller pair in coordinates `(u,f)`. A nonzero root of
`H` when `beta4 != 0` (or the two-term form when `beta4=0,a!=0`) proves
the face is nonmonomial without assuming its constant endpoint occurs.

**CONDITIONAL SUFFIX THAT SURVIVES:** the four coefficient vanishings
hold in the specified chart/cell. They establish G3 for this cell only.

**UNNECESSARY DEPENDENCIES:** the weighted-Jacobian derivation and
`q1=3` are unnecessary for G3, but independently establish the two
Q-coefficient vanishings under the stated stronger chart contract.

**NON-CLAIMS:** no G1' upper-corner transfer, no application of GGHV22
Proposition 4.1 to this pair, no exclusion of the `(72,108)` cell, no
universal row-8c chart admission, and no unrestricted JC2 proof.

**REOPENING CONDITION:** none for the reviewed G3 result. Any D18 cell
exclusion must still independently establish the G1' full upper-corner
bridge identified in the corner-bridge reconciliation.
