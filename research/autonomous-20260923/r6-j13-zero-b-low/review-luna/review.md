# Independent review: special (4,10), I=1, literal j=13 sector

Date: 23 September 2026. Fresh independent audit of the frozen author packet.

## Freeze and scope

The author packet is based on commit
`b454c04101e9c9720838376d6b28ececc89c9d8f`, with candidate patch SHA-256
`f3f149a0bfd82fed40ee2efb912f4aefb4ca53532898ca416c0c9cbc09f156df`.
The frozen SHA-256 values are:

| file | SHA-256 |
|---|---|
| `proof.md` | `7a6c749b1e472e644756ec671a952265eafee01756f88014c395a3fcefa914a9` |
| `check.py` | `76ef79b2fc1d80cd33cf3a479c15b7574d751d32ac76ddf2cf67aba5a4a24b03` |
| `inputs.json` | `e83642b591369747ecac0c0285aaff148509efc59d00e06e32d0c4176bebcf07` |

I independently checked that these digests match `freeze.json`, and that all
15 source files in `inputs.json` match both their recorded SHA-256 values and
their Git blobs at the stated base commit. The candidate patch is unchanged.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** I find no invalid bridge in the
claim that an actual plane Keller map cannot have a complete, nonempty,
irreducible nonproper divisor with birational polynomial normalization of
exact coordinate degrees `(4,10)`, intrinsic finite excess `I=1`, and first
odd literal infinity index `j=13`. This does not close other end levels,
other degree types, `I>=2`, reducible support, or unrestricted JC2.

## Zero-B filling and embedded homology

For `j=13`, the reviewed CAP-SI parameter is `a=20-j=7`. The cable constants
are

    c_inf = 2(2-1)(5-1)+(7-1)=14,   B=2a-c_inf=0.

Bridge B's signed peripheral relation therefore gives `N=1`, `A=0`, and
`h_*=-lambda`. This is the fibre-filling case. The proof treats it by filling
along `lambda` and imposing `h_*=1` in the Seifert presentation; it does not
continue a positive-cone formula to cone order zero.

Before the filling, the distinguished lifted piece has base genus `b`, one
missing boundary, `t` outer boundaries, and `v` order-two cones. The base
product relation eliminates the missing boundary generator after setting
`h_*=1`; the handle generators and the `t` outer boundary generators remain
free, and each cone generator has order two. Thus

    H1(W;Z) = Z^(2b+t) direct-sum (Z/2)^v.

For a connected compact submanifold `W` of `S3` with exactly `t` torus
boundary components, the separating-torus Mayer--Vietoris/Alexander-duality
calculation gives torsion-free `H1(W)` of rank `t`, including when the
complement is disconnected. Comparing with the displayed presentation gives
`b=v=0`; the cable Euler equation then reduces to `k=e-2(t-1)`. This is the
correct use of the embedding in the actual source sphere. In particular,
the argument does not assume a Seifert structure extends across the fibre
filling.

## Actual S3 source star, retained sheets, and slope

The use of the source-star decomposition is within the reviewed Bridge B
scope: it keeps every inverse image of the companion torus and every retained
leaf. After retained fillings, non-distinguished cable lifts are solid-torus
leaves; the incidence graph in the actual `S3` is a tree; each companion
piece has exactly one distinguished edge to the same cable piece. Restoring
its attached leaves produces a one-boundary companion submanifold `Q_i` in
that same `S3`. The sheet equations retain all these leaves:

    D_i=n_i(q_i+r_i),   sum L_i=e+k,   sum D_i=2e.

Here `r_i` is the full retained-leaf count, so no companion sheets disappear
when the ordinary-cover obstruction is applied.

On the target splice torus the stated curves satisfy

    hC=7m0+2ell0,  d=4m0+ell0,  det(d,hC)=1,
    h0=10m0+ell0=13d-6hC.

The determinant and equality are exact. Since `N=1`, `hC` acts trivially on
the distinguished cable orbit, hence on each of its outer orbits. On an
outer orbit of size `L_i`, the complementary generator `d` is one `L_i`-
cycle. The companion fibre is `h0`, so its cycle length is
`n_i=L_i/gcd(L_i,13)` and `q_i=gcd(L_i,13)`. This derives the slope from the
literal splice basis rather than from an assumed companion framing.

For `2<=e<=6`, the cap count gives `L_i<=e+k<=2e<=12`, so `q_i=1`. The
companion Euler equation

    7r_i=3q_i+10-5a2-8a5,  with a2,a5 in {0,1},

has right-hand values `13,8,5,0` at `q_i=1`. Only zero is a nonnegative
multiple of seven, forcing `r_i=0` and `(a2,a5)=(1,1)` for every companion.
Thus `D_i=L_i`. The complete sheet totals imply `k=e`; then the cable Euler
equation gives `t=1`. There is exactly one companion, an ordinary one-boundary
cover of `T(2,5)`'s exterior of degree `2e`, with no retained leaves. Its
fibre is a full even cycle. In the torus-knot relation `x^2=y^5=h0`, `x`
commutes with that cycle and so must be a power of it; the congruence
`2s=1 mod 2e` is impossible. This excludes every `2<=e<=6`.

The auxiliary `j=7` check, where a local companion record survives Euler
accounting, is consistent with this proof's dependence on the actual slope
and the small bound `L_i<=12`. The `L=13` arithmetic control is outside the
claimed index range and is not presented as a source realization.

## Same-source composition and controls

The reviewed `I=1` source entrance applies to the actual complete
irreducible `A1`-normalized Keller divisor with a finite multibranch point:
it gives the same source's smooth finite normalizer, one residue-one missing
component of index `e>=2`, `mu=2e`, and an isolated finite cusp of type
`(2,2e-1)`. The literal `j=13` is in CAP-SI's two-pair scope (`gcd(2,13)=1`)
and in C410's `j>=5` scope. C410 applies to this same birational polynomial
parametrization `(p,q)` of degrees `(4,10)` and bounds the cusp exponent by
11. Hence `2e-1<=11`, so `2<=e<=6`, exactly the range excluded above.

If there is no finite multibranch point, the separately reviewed node-free
exclusion applies to that same complete irreducible actual divisor with
finite normalization `A1`; it does not require the cap argument or a degree
bound. The two branches exhaust the source claim. The infinity semigroup and
delta calculation in the candidate are consistent (`(6,10,23)`, semigroup
`<6,10,43>`, `delta_infinity=29`) but are auxiliary; the sharper index cutoff
comes from C410.

I ran `python3 research/autonomous-20260923/r6-j13-zero-b-low/check.py`; it
passes. Its finite checks corroborate the arithmetic only. The review rests
on the exact Seifert presentation, the reviewed embedded-source topology and
the cited actual-source curve inputs, not on the checker.

**FIRST BAD BRIDGE: none within the frozen claim and its cited reviewed
contracts.**

**NON-CLAIMS:** no conclusion for other `j`, any other degree type, intrinsic
`I>=2`, reducible support, or unrestricted JC2.
