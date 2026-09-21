# Ordinary coprime polynomial curves: repaired complete-divisor exclusion

21 September 2026. Scratch repaired composition; directional member adapter
remains conditional pending its separate fresh review. This is not an
unrestricted JC2 theorem.

## Theorem and exact scope

Let `p,q in C[t]` have coprime degrees `2 <= r < s`. Let `D` be the
reduced affine image of `t |-> (p(t),q(t))`, and assume that every finite
singularity of `D` is an ordinary node or an ordinary cusp. Then `D` cannot
be the complete nonproper set of a polynomial Keller map of generic degree
greater than one.

The claim allows arbitrary coefficients and every compatible number `c` of
ordinary cusps. It excludes non-coprime degrees, nonordinary or coincidence
strata, reducible nonproper sets, and a component merely contained in a
larger reducible set. Coordinate degree is not the Keller covering degree.

## Frozen repaired inputs

- This composition's predecessor:
  `/tmp/codex-ordinary-coprime-exclusion.md`, SHA-256
  `92ca782aacea384cd9a52356e7d56033f367d8880f18f68718991cfd7370a801`.
- Exact universal input:
  `/tmp/codex-universal-affine-cusp-groups.md`, SHA-256
  `766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9`.
- Conditional directional input:
  `/tmp/codex-directional-member-repair.md`, SHA-256
  `e527f1a0f382c4b8e76c952c7e7becc57140945930964a18e95e582b34b23f1c`.
- Research freeze for the imported graph-dual and literature records:
  `62b4856d72efc1c272d82b0ad31f078727e33656`.

The clean universal packet, not the old
`/tmp/luna-review-universal-cusp-groups.md` path, is the universal premise.
It defines the same affine incidence space used below and makes no false
member-wise surjectivity claim.

## 1. Normalize the actual curve into the exact cusp cell

Because `C[t]` is integral over `C[p]`, the parametrization is finite onto
its image. The normalization field degree `[C(t):C(p,q)]` divides both `r`
and `s`, hence equals one. Thus the parametrization is the normalization,
not a multiple parametrization.

At an ordinary cusp the derivative vector has one common simple zero; an
ordinary node has two immersed branches and contributes no common derivative
zero. If there are `c` cusps, then

    w = gcd(p',q') is squarefree of degree c,
    p' = w*a, q' = w*b, gcd(a,b)=1.

Independent nonzero target scalings make the leading coefficients of `a,b`
equal to `r,s`. This preserves the complement and Keller status. After
zero-constant integration, the actual curve is a member of the exact affine
coefficient cell `Z(w,a,b)`, rather than merely a point in a sampled
closure.

## 2. Universal affine-incidence group

For `w,a,b` in the clean packet, with `w` monic of degree `c`, `a` of
degree `r-1-c` and leading coefficient `r`, and `b` of degree `s-1-c` and
leading coefficient `s`, let `p_0',q_0'=w*a,w*b` and choose zero-constant
primitives. The exact universal space is

    Y^(r,s,c) = { (z,u,v) : Res_x(p_0(x)-u,q_0(x)-v) != 0 }.

The clean corrected fibre lemma uses only a parameter subspace containing a
whole fibre over a point off the reduced bifurcation support. Its explicit
affine-line witness has `r` lines in general position, so Hattori gives an
abelian quotient; irreducibility of the resultant support gives `H_1=Z`.
Therefore

    pi_1(Y^(r,s,c)) = Z

unless `s=r+1` and `c=r-1`. This is a universal-space theorem. No old
member-wise Lemma S is used, and no assertion about every fixed `b`-slice is
drawn from it.

## 3. Conditional actual-member identification

For a target direction `(alpha,beta)` with `alpha != 0`, put
`lambda=beta/alpha`, `u=alpha*l`, and `t=v-lambda*u`. The resultant becomes,
up to a nonzero scalar,

    F(z,t,l) = Res_x(q_0(x)-lambda*p_0(x)-t,
                     p_0(x)-alpha*l),

which is monic of degree `s` in `l`. Since `s>r`, the shear
`q_0 |-> q_0-lambda*p_0` preserves the fixed leading coefficient of `b`;
this is exactly the same `Y^(r,s,c)` in affine target coordinates.

The reduced discriminant in `l` has no whole `t`-line. Birationality leaves
only finitely many self-intersection values, and the nonconstant degree-`s`
projection `q_0-lambda*p_0` has finitely many critical values. The affine
quotient base is simply connected and monicity prevents puncture escape.

For an ordinary member, set
`delta=(r-1)(s-1)/2`. A generic `lambda` avoids singular-point pairs,
tangent/singular coincidences, bitangents, and repeated tangencies. The
reduced event values are distinct and number

    (delta-c) ordinary nodes + c cusps + (s-1-c) smooth tangencies.

The coprime infinity branch is fixed, and `alpha != 0` makes the projection
direction distinct from the point at infinity, so no event escapes there.
The directional line lemma then puts the member coefficient point outside
its explicit leading-coefficient/discriminant bad locus and gives

    pi_1(A^2 minus D) ~= pi_1(Y^(r,s,c)).

This paragraph is a named conditional import from the directional repair;
it is not promoted by this v2 composition until that repair is separately
reviewed.

## 4. All non-graph cells and the Keller consumer

If `(s,c) != (r+1,r-1)`, Sections 2--3 give
`pi_1(A^2 minus D)=Z`, conditional only on the directional adapter. If `D`
were the complete nonproper set of a Keller map, the reviewed
abelian-complement theorem applies to the actual complete divisor: transfer
and retained local meridians make every target meridian have a fixed sheet;
an abelian transitive monodromy image then kills every meridian, forcing
generic degree one. Hence no generic-degree-`>1` Keller source has such a
complete nonproper divisor.

## 5. Graph-dual cell: exact affine transport

Suppose `s=r+1` and `c=r-1`. Then `a` is constant and `b` is linear, so

    q'=(lambda*t+nu)*p',       lambda != 0.

Choose `f` with `f'=-p`. Integration gives

    q=(lambda*t+nu)*p + lambda*f + C.

The invertible affine target change

    U=u,
    V=-(v-nu*u-C)/lambda

sends the parametrization to

    (U,V)=(-f'(t), t*f'(t)-f(t)).

Its determinant is `-1/lambda`; it preserves Keller status, generic degree,
completeness of the nonproper set, and the complement up to affine
isomorphism. Here `deg(f)=r+1`, and `f''=-p'` has `r-1` simple zeros. The
ordinary finite profile therefore gives the squarefree all-ordinary
graph-dual scope of C/84--85 for `r>=3`.

For `r>=3`, those reviewed C/84--85 inputs exclude this graph-dual family
under the retained-normal-generation condition supplied by an actual Keller
complete-cover source.

## 6. The `r=2` graph-dual exception

When `r=2`, `f` is cubic. The transformed graph dual has one ordinary cusp
and is the standard cuspidal cubic; its normalization map is bijective and
the curve is homeomorphic to `C`.

Use the precise frozen literature input `AUDIT-CHAU99-VIT-T11` (Chau,
*A remark on Vitushkin's covering*, 1999, Theorem 1.1): for a polynomial
Keller map, if a complete nonproper curve `Gamma` is homeomorphic to `C`,
then the restriction over `A^2 minus Gamma` is an unbranched covering and
the map is bijective. Applying it to this complete cuspidal cubic excludes
generic degree greater than one. This is the exact `r=2` argument; it does
not rely on C/84--85 (whose scope starts at `r>=3`) or on the author-level
finite/index B3 computations.

## 7. Repaired conclusion and boundary

After the directional repair receives its separate verdict, the composition
proves the ordinary coprime sector: all non-graph ordinary members have
cyclic complement and are excluded by the abelian-complement consumer; graph
duals are excluded by C/84--85 for `r>=3` and by Chau 1999 for `r=2`.

No claim is made for nonordinary/coincidence strata, non-coprime or
non-birational data, reducible sets, directional bad loci, arbitrary fixed
`b`-slices, or unrestricted JC2.

## Scoped verification of the repairs

1. The clean universal packet hash is
   `766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9`;
   its Hattori PDF record is SHA-256
   `0cb677461d1963644615d2848eb43890303339b3a665a57b437ed3c6fce3a570`.
2. The affine substitution `(u,v)=(alpha*l,t+lambda*alpha*l)` and
   `s>r` verify that the directional resultant is the same universal `Y`.
3. The graph-dual transport has determinant `-1/lambda != 0`, and the
   `r=2` transformed curve is homeomorphic to `C`; the exact Chau registry
   is `AUDIT-CHAU99-VIT-T11` in the frozen literature manifest.
4. C/84--85 hashes at the research freeze are respectively
   `ccc81e2945c81aebe672346620dc44f3450597adda799b0e0d0cca8efad68bc3` and
   `7a9aff45e6b0fc2d0e24319c3459c985ab8f5d225bc8e10d17001bc20f4061be`.

The only remaining named dependency is the fresh verdict on
`/tmp/codex-directional-member-repair.md`; no source or repository files are
modified by this scratch composition.
