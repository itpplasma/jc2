# Luna review: simultaneous translated nodal cubics

20 September 2026. Independent proof audit; no author or coordinator review
was used as evidence. This is a scoped geometric control, not a JC2 result.

## Frozen candidate and dependencies

- Frozen repository HEAD: `504d7b62317be711abeae183b6e799fb9113b371`.
- Candidate SHA256:
  `f22ccd8fb1c27d2abb53cbdf2b156ba191b80e90bec0fd9c6fcd7f79485a1674`.
- Checker SHA256:
  `37ce1275e0f4361e7ddaad21956754ccc61730332a56b75e29ec414ccc5d1ba0`.
- The candidate declares source pin `a0d1429d37be06d1a2841bc8a28efc0485c280ab`.
  The cited C/01 and C/02 blobs are unchanged at that pin
  (`a18fd24f7bfe1950a7374910139fad9dbb0db0e1` and
  `3951f9710ac7b9a141a3d07287ae52cad6126936`).
- Current C/01, C/02 and C/08 SHA256 values are respectively
  `382e2294276a3ab379f5776add5e53cc661748fec23088932416be872c825430`,
  `4d4511fb8cedf0a48c313c137e3a45f2f7e4f0fc5687a131de8d72daba52e93d`, and
  `28db56c6d80bddff32025e8dd964554acf2502980aaff88ccbc2b153284698c4`.
  The Nori registry entry is the same reviewed premise; no unreviewed
  downstream claim is imported.

## Verdict

VERDICT: PASS

REVIEWED SCOPE: For finite pairwise distinct constants `a_i` satisfying
`27(a_i-a_j)^2 != 16`, the family

    C_a : (v-a)^2-u^2(u+1)=0

has only one ordinary self-node per component, all affine component crossings
are isolated transverse pair nodes with no affine triple points, and the
common six-center infinity resolution produces a reduced nodal divisor whose
boundary intersections are smooth and transverse. Each component has
self-intersection `3`, while its Nori self-node count is `1`; hence the
componentwise strict inequality is `3>2`. Nori Proposition 3.27 therefore
gives an abelian complete affine complement for every finite component count
in this family.

The conclusion is conditional only on the displayed family and exclusions.
It is not an assertion that a Keller nonproper divisor has this form or is
complete.

## Evidence and reconstruction

1. The parametrization

       (u,v)=(t^2-1,t^3-t+a)

   recovers `t=(v-a)/u` away from `u=0`, so the image is irreducible and
   birational. Its projective cubic is

       H_a=W(V-aW)^2-U^2(U+W),

   with the sole point over infinity `[0:1:0]`. The finite singular equations
   force `v=a` and `u=0`; the quadratic tangent cone there is
   `(v-a)^2-u^2`, so this is one ordinary self-node. The projective branch is
   smooth at infinity because in `V=1`, `x=U/V`, `z=W/V`,

       F_a=z(1-az)^2-x^2(x+z)

   has `partial F_a/partial z(0,0)=1`.

2. For `d=b-a`, subtracting two equations gives

       h_a-h_b=d(2v-a-b),

   and the affine intersections reduce to

       G_d(u)=u^3+u^2-d^2/4.

   Its discriminant is

       -d^2(27d^2-16)/16.

   Under `d != 0` and `27d^2 != 16`, the roots are distinct and avoid `0`
   and `-2/3`. The tangent determinant is `2d*u*(3u+2)`, hence every one of
   the three pair crossings is transverse. A triple affine point would imply
   both `2v=a+b` and `2v=a+c`, forcing `b=c`. Thus the affine singularities
   are exactly one self-node per component and three pair nodes per pair.

3. The unique infinity branch has the exact initial expansion

       f_a(x)=x^3+x^5+2a x^6+x^7+O(x^8),

   so `f_a-f_b=2(a-b)x^6+O(x^7)`. The six displayed blowups are correctly
   represented by

       z1=f/x,
       z2=z1/x,
       y2=z2-x,
       y3=y2/x,
       y4=y3/x,
       y5=(y4-x)/x,
       y6=y5/x=2a+x+O(x^2).

   Every component is smooth and multiplicity one at all six common centers.
   At the sixth center its strict branch meets the new exceptional at
   `y6=2a`, transversely; these points are pairwise distinct exactly when the
   `a_i` are distinct. Older boundary components meet the new exceptional at
   the other chart point, so the final branch-boundary intersections are
   smooth and transverse. For two components the fifth blowup already makes
   their crossing an ordinary pair node but leaves it on the boundary; the
   sixth blowup removes that boundary/node coincidence. For three or more
   components the sixth blowup also removes the ordinary multiple point.
   For one component the first three blowups suffice, while the uniform six
   are legitimate extra boundary refinements.

4. The six centers lie over `L_infinity`. With `E` the reduced total transform
   of that line, the blowup is an isomorphism over the affine plane, so

       X\E = P2\L_infinity = A2,
       X\(D union E) = A2\(union_i C_{a_i}).

   Each component starts with square `9` and loses one at each of the six
   smooth multiplicity-one centers, giving `C_i^2=3`. Nori's `r(C_i)` is the
   number of singular points of the irreducible curve `C_i` itself: it is
   `1`, not `1+3(k-1)`. A transverse crossing with a different component is
   smooth on `C_i`; it is a node of the union but not a self-node of `C_i`.
   Thus `C_i^2>2r(C_i)` for every component. Since `A2` is simply connected,
   the Nori kernel is the whole complement group and is abelian.

## Imported Nori scope check

The primary Nori scan, Proposition 3.27 (printed p. 331), states that for
curves `D,E` on a smooth projective surface meeting transversally, with `D`
nodal and `C^2>2r(C)` for every irreducible component `C` of `D`, the kernel

    pi_1(X\(D union E)) -> pi_1(X\E)

is abelian (and has finite-index centralizer). The proof uses the normalization
of each irreducible component and its self-node count. The candidate meets
these hypotheses after the sixth blowup: `X` is a blowup of `P2`, `E` is the
reduced total-transform boundary, `D` is nodal, and every `D`/`E` intersection
is at a smooth point and transverse. The C/01 convention and the primary
definition agree: incident transverse pair nodes are not singular points of
the individual component. No stronger theorem about non-nodal divisors or
partial boundaries is imported.

## Independent controls

The supplied checker was run with:

    python3 research/frontier-global-20260920/C/check_translated_nodal_controls.py

It returned PASS with SymPy 1.14.0. Independently, an inline exact SymPy
check (not the supplied script) verified the pair resultant and discriminant,
the two linear difference equations used in the no-triple argument, the
order-six branch difference, and all six transformed branch expressions;
it returned:

    independent PASS: pair discriminant/tangency, branch contact order six, six transforms

These computations are behavioral controls only; they do not prove Nori or
the universal Keller application.

FIRST BAD BRIDGE: none in the reviewed generic-family theorem.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: The abelian-complement conclusion can feed
the separately reviewed Keller monodromy consumer only after an application
proves that this union is the complete reduced nonproper divisor and supplies
the required retained-sheet hypotheses.

UNNECESSARY DEPENDENCIES: No cover enumeration, monodromy calculation,
determinant test, or finite sample of constants is needed for the generic
family theorem. The checker is not a proof of the imported Nori proposition.

NON-CLAIMS: No exclusion of tangent pairs, coincident components, nonreduced
divisors, other infinity jets, arbitrary multi-component nonproper sets, or
all polynomial Keller maps. No JC2 conclusion.

REOPENING CONDITION: Reopen if the family is enlarged beyond the displayed
translations, if a forbidden pair difference is admitted, if an affine
non-nodal/triple singularity is introduced, if the final boundary is not the
full reduced total transform, or if the downstream Keller application treats
this control as a completeness theorem.

Output: `research/frontier-global-20260920/C/12-luna-review-translated-nodal.md`.
