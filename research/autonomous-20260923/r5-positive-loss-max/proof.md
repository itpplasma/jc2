# The one-prime singular solid-torus sector has no Keller source

23 September 2026. **AUTHOR-PROOF; independent review required.**
Owner: `r5_singular_positive_loss_max`. Source base:
`602882fdcca26424199ba4f2d0246aef7f6ff7c0`.

The intended reader is the independent reviewer of the actual-source
application. The positive-loss census leaves infinitely many possible
integers because its Stein inequality permits equality. This proof first
reduces those integers, without a search bound, to two cases. One violates
sphere adjunction. The other would give a Stein filling of real projective
three-space with at least two independent second-homology classes.

## 1. Claim, carrier, and precise source sector

Let `F=(P,Q):X=A2_C -> T=A2_C` be a polynomial Keller map. Let `Y` be the
finite normalization of the target in `C(x,y)`, with `pi:Y -> T` and the
marked original open `X subset Y`. Assume the following source sector.

1. The complete nonproper curve `C` is irreducible, with a finite
   birational polynomial normalization of monic coprime degrees
   `2<=r<s`. Its non-special infinity end is the marked `T(r,s)` end
   of the reviewed R5 contract, with its actual common collar. Every
   finite analytic branch and every retained filling stays present.
2. There is exactly one missing prime: `Y\X=M`. Its target residue
   degree is one. The actual normalizer is singular. By the reviewed BGV
   chart, `M` itself is `A1`, there is exactly one singular point, and
   the pair there is `1/g(1,-e)` with boundary the first coordinate axis,
   `g>=2`, `gcd(g,e)=1`, and normal ramification index `e`.
3. The piece `V_0` obtained from the lifted target torus-knot exterior
   by filling all retained ends is a solid torus. Equivalently, its
   pulled-back Seifert fibration has `t<=1` genuine exceptional fibres.
   This is exactly the surviving one-prime R5(ii) cell of w9r1 section 4
   and w9r2 sections 2--4, including every `D>=2` survivor.

**Theorem.** No such actual Keller source exists, with no bound on `e`,
`g`, `(r,s)`, degree, or positive source loss.

The residue-one hypothesis is supplied in this coprime irreducible sector
by the reviewed connector Theorem R. Positive loss is forced by the
reviewed cyclic-chart surplus theorem; its size is unrestricted and is
not used below. This is a complete source subcell, rather than the
realizability claim for an anonymous tuple or local quotient germ.

The new implication is

```text
actual one-prime singular Keller source with V_0 a solid torus
  -> |x| in {1,2}, e=g+|x|                       (all degrees)
  -> impossible actual Stein domain             (two cases below).
```

The first checkpoint is the all-degree reduction in section 4. The
consumer is the one-prime positive-loss R5(ii) leaf. The two-dimensional
input consists of the original source four-ball, oriented torus surgery,
Stein surface adjunction, and the filling classification of `RP3`. The
three-dimensional control in `docs/control-normalization.md` has source
boundary `S5` and supplies none of this four-dimensional construction.

## 2. Exact source boundary data

The following repository inputs are source-pinned in `freeze.json`.
They retain their previously reviewed scope.

- `research/a1-20260923/cyclic-chart-local-surplus/proof.md` and its
  review give the actual quotient and positive-loss entrance. Its ADM
  and singular-chart dependencies identify the same missing prime.
- `research/connector-20260923/y-normalizer-constraints/central_fibre_residue.md`
  and `review-opus/review.md` give residue degree one and trivial action
  of the central target Seifert fibre in the coprime irreducible sector.
- `research/coord-20260922/w8r3-r5-cyclic-quotient-seifert-classification/proof.md`,
  sections 1--3, supplies the quotient solid torus and source trace.
  The local solid-torus calculation is reconstructed below; its source
  collar is the one used by the subsequent scoped reviews.
- `research/coord-20260922/w9r1-r5-hm1-cable-stein-trace/proof.md`,
  sections 2--4, and `review-opus/review.md` give the signed Euler,
  cone-divisibility, and Riemann--Hurwitz calculations.
- `research/coord-20260922/w9r2-r5-hm1-exceptional-fibre-lens/proof.md`,
  sections 1--2, and `review-opus/review.md` give the oriented,
  core-marked congruence. Its finite-window assumption `|x|<=g` is
  **not** imported.

Here is the explicit construction and its numerical interface. Choose
the source core `W_X=B4` supplied by the reviewed compactification
comparison for the original `A2`. Its orientation is the complex
orientation. Choose the compatible normalizer core `W_Y`, whose outer
boundary is the lifted large target sphere. All singular points are
inside this core and its boundary is smooth.

At the unique singular point, split the quotient link by the invariant
coordinate tori. The axis corresponding to `M` is the core of one
quotient solid torus. The other quotient solid torus is the missing
boundary piece `P_M`. Consequently

```text
S3 = partial W_X = V_0 union_T P_M,
partial W_Y = V_0(m_M),
Delta(beta,m_M)=g.
```

Here `beta` is the meridian of `P_M`, and `m_M` is the positive normal
meridian of `M`. In the source `S3`, write `K'=core(P_M)`. Since `V_0`
is a solid torus, `K'` is the unknot. Let `lambda` be its Seifert
longitude and orient the basis so `beta.lambda=1`. Orient `K'` so

```text
m_M = x beta + g lambda,
h   = c beta + d lambda,
|xd-gc|=1,               rs*x=mu*c.                 (2.1)
```

The first relation uses fibre degree one. The second is the transfer of
`[h_target]=rs[m_target]`, after all retained meridians die in `V_0`.
They are equations on the same marked source torus. In particular
`x,c,d` are nonzero, and `gcd(g,x)=1`.

For clarity, the signed refinement used below follows from the reviewed
Euler calculation, rather than a choice of sign after solving (2.1).
In the common orientation the extended fibration on the source sphere
has Euler number `-1/(cd)`, whereas the fibration on `partial W_Y` has
Euler number `-mu/(rs)=-x/c`. Their filling slopes have distances
`|beta.h|=|d|`, `|m_M.h|=1`, and `Delta(beta,m_M)=g`. The absolute Euler
change formula gives

```text
|1-xd| = g|c| = |xd-delta|,  delta=xd-gc in {1,-1}.
```

Since `xd!=0`, this forces `delta=1`. The branched covering rule here is
the reviewed extension across regular Seifert fibres, with transverse
local map `(theta,z)->(theta,z^e)` and fibre degree one. The ordinary
Euler pullback rule was quote-checked in w10r1 against Jankins--Neumann,
Theorem 3.3, printed page 23.

Put `A=|c|`; it is the cone order of `V_0`, with `A=1` if `t=0`.
The cover has fibre degree one, so a lifted cone order divides `r` or
`s`. In particular

```text
A divides r or s,        r+s-A >= 2.                (2.2)
```

Riemann--Hurwitz on the base sphere gives, uniformly with `A=1`,

```text
mu*(1/r+1/s) = e+1/A.                              (2.3)
```

The local quotient also fixes the core-marked lens-space parameter.
The quotient torus lattice is generated by `(1/g,-e/g)` and `(0,1)`;
the two meridians are `(1,0)` and `(0,1)`. The complex boundary
orientation, reversed on the shared piece inside `partial W_X`, gives
the reviewed congruence

```text
x == -e mod g.                                     (2.4)
```

Finally choose a smooth point of `M` near the outer collar. Its normal
disk is a smooth two-handle core, attached to the original `B4`. The
attaching knot and product framing are

```text
K_cap=T(g,x),             n=g*x,
Sigma^2=n,               <c1,Sigma>=-(e-1).        (2.5)
```

The capped Seifert surface `Sigma` lies entirely in `Y_reg` and meets
`M` once. On this regular locus the actual form `dP wedge dQ` has
divisor `(e-1)M`; this proves the Chern pairing. The quotient singularity
is disjoint from this trace. In particular, resolving it preserves
both (2.5) and the actual smooth trace embedding.

## 3. A Stein domain with the same outer boundary

The filling classification later in the proof concerns the whole outer
boundary of `W_Y`. An arbitrary Stein neighborhood containing the trace
would not suffice for that step.

First realize `W_Y` as a strictly pseudoconvex compact normal domain,
without changing its marked boundary. Use the finite-map exhaustion
`f_0=|P|^2+|Q|^2`, and perturb it by a sufficiently small multiple of
the squared norm of an affine embedding of `Y`. At a large regular
level this is a collar isotopy, exactly as in the reviewed S1 Lemma 3.1.
That collar is contained in `Y_reg`; the isolated singularity is in the
interior. Thus the smooth-boundary comparison applies there unchanged.

Resolve the unique quotient point minimally and call the resolved core
`W_res`. Every compact analytic curve in a slightly larger resolved
domain is exceptional, since its image is compact in the affine surface
`Y`. Minimal resolution contains no exceptional curve of the first kind.
The larger domain therefore satisfies Bogomolov--de Oliveira
Theorem (2'). It has a small deformation to a Stein surface.

The deformation can be taken differentiably trivial: the primary proof's
Proposition (2), printed pages 6--7, makes this explicit. Transport the
inner compact domain `W_res` and its collar inside that larger family.
Strict pseudoconvexity on a fixed compact collar persists under a small
deformation of the complex structure. The transported domain is a
relatively compact strictly pseudoconvex domain in the deformed Stein
surface, hence itself Stein. Denote it by `W`.

This proves, with the inherited orientations,

```text
W is diffeomorphic to W_res,
partial W is diffeomorphic to partial W_Y,
c1(W) agrees with c1(W_res) under that diffeomorphism.             (3.1)
```

The agreement of Chern classes follows from the homotopy of complex
structures on the transported compact set. The trace, `Sigma`, and all
exceptional spheres persist as smooth submanifolds. This construction
supplies the outer-boundary information not asserted by the older
"a Stein domain containing the trace" formulation of Proposition D.

We also resolve the embedded-trace application of the Floer inequality.
For any smooth trace `X_n(K)` contained in a Stein surface, `n!=0`, with
the restricted complex Spin-c structure, one has

```text
n+|<c1,Sigma>| <= 2 tau(K).                         (3.2)
```

To verify it, choose a point inside the trace's zero-handle. A proper
holomorphic embedding of the ambient Stein surface into affine space
gives the strictly plurisubharmonic exhaustion
`phi=|i(z)-i(p)|^2`. Its sufficiently small sublevel is a standard Stein
ball `B` inside the zero-handle. A sufficiently large regular sublevel
`W_big` contains the entire trace. The canonical Spin-c map of the Stein
cobordism `W_big\int B` is nonzero; the contact-class argument immediately
preceding MPV Theorem 3.1, printed page 15, states this in the required
direction from `S3`.

Cut that cobordism at the actual embedded surgery boundary
`N=S3_n(K)`. Since `n!=0`, `H^1(N;Z)=0`. The Spin-c gluing ambiguity in
the composition law, the image of this group, vanishes. The composition
of the maps for the two restrictions is therefore the map of the given
canonical Spin-c structure, with no other extension terms. Its nonzero
value forces the map of `X_n(K)\int B` to be nonzero. MPV Theorem 3.1
applies directly and gives (3.2). No Stein structure on the literal
trace and no Runge hypothesis on its zero-handle have been assumed.

Apply (3.2) to (2.5). If `x>0`, the torus-knot value
`2 tau(T(g,x))=(g-1)(x-1)` gives `e<=2-g-x`, impossible. Hence write
`x=-k`, `k>0`. The mirror formula gives

```text
e <= g+k.                                           (3.3)
```

These torus-knot and mirror values are the existing quote-checked
OS03-TORUS-TAU-MIRROR input. As `c` has the sign of `x` by (2.1), we
have `c=-A`. The signed determinant then forces `d>0`; put `D=d`.
Equations (2.1)--(2.4) become

```text
kD = gA-1,
k(r+s) = eA+1,
e == k mod g,
e <= g+k.                                           (3.4)
```

## 4. All-degree reduction to two cables

Write `e=k+v*g` with `v` an integer. The last inequality of (3.4)
gives `v<=1`. Substitute the first relation of (3.4) into the second:

```text
k(r+s-A-vD) = v+1.                                  (4.1)
```

If `v<=0`, the left side is at least `2k` by (2.2), whereas the right
side is at most one. Thus `v=1`, and (4.1) gives

```text
e=g+k,             k(r+s-A-D)=2,
k in {1,2}.                                         (4.2)
```

This proof neither assumes `k<=g` nor bounds any variable. It removes
the finite-window proviso in w9r2. Every old oriented survivor lies in
one of these two cases.

## 5. The unknot case

Suppose `k=1`. Then `e=g+1` and `K_cap=T(g,-1)` is the unknot. Capping
its disk in the original four-ball with the actual normal two-handle
gives an embedded sphere in `W`. Its square is `-g`, so its homology
class is nonzero, and (2.5) gives `|<c1,Sigma>|=g`.

The Stein adjunction inequality, including negative-square spheres,
gives

```text
0 = -g+g = Sigma^2+|<c1,Sigma>| <= -2,
```

a contradiction. The sphere is exhibited, and its nonzero square
verifies the essential-class hypothesis. The primary formulation is
Forstneric, Appendix Theorem II, printed pages 91--92; this is also the
repository's existing quote-checked Stein-adjunction input.

## 6. The two-strand case

Suppose `k=2`. Then `e=g+2`; primitivity `gcd(g,k)=1` makes `g` odd,
so `g>=3`. The **whole outer boundary**, not the local quotient link
and not the boundary of the embedded knot trace, is

```text
partial W_Y = V_0(-2 beta+g lambda)
            = S3_{-2/g}(unknot) = RP3.              (6.1)
```

Indeed `V_0` is the unknot exterior and the filling slope has meridional
coefficient `-2`. Its lens-space fundamental group has order two.
Either orientation of this three-manifold is diffeomorphic to the
standard orientation on `L(2,1)`; reflection of `R4` descends through
the antipodal quotient to an orientation-reversing diffeomorphism.

The Stein filling `W` induces a positive tight contact structure in
its boundary orientation. Honda's Theorem 2.1, printed page 312,
gives exactly one tight contact structure on `L(2,1)`, since the
continued fraction of `-2/1` is `[-2]` and the count is `|-2+1|=1`.
Thus the actual boundary contact structure is the standard quotient
contact structure, up to a contactomorphism after an oriented
identification. This supplies the contact hypothesis of Lisca's
Theorem 1.1, rather than inferring it from the lens-space name alone.

Specialize that filling theorem to `(p,q)=(2,1)`. Here
`p/(p-q)=[2]`; the only admissible zero tuple is `(0)`. The corresponding
`W_(2,1)(0)` has one zero-handle, one one-handle, and two two-handles,
and boundary `RP3`. Its Euler characteristic is two. A two-handlebody
has `H^3=0`, so Poincare--Lefschetz duality and the boundary exact
sequence give `H_1(W_(2,1)(0);Q)=0`. Consequently its second Betti
number is one. Lisca says every filling is diffeomorphic to its smooth
blowup. A Stein surface contains no smooth sphere of square `-1`, by
the same adjunction theorem; therefore no blowup occurs. We conclude

```text
b2(W)=1.                                             (6.2)
```

On the other hand let `E_1,...,E_l`, `l>=1`, be the exceptional spheres
of the minimal resolution of the actual quotient point. Their matrix
is negative definite. The embedded capped Seifert surface `Sigma`
avoids them and has square `n=-2g!=0`. The intersection matrix on these
displayed classes is

```text
[-2g] direct-sum Q_exceptional.
```

It is nondegenerate. Pairing a putative rational homology relation with
these classes proves their linear independence in `H_2(W;Q)`. They
survive the differentiably trivial deformation of section 3, so

```text
b2(W) >= 1+l >= 2,                                   (6.3)
```

contradicting (6.2). This excludes the second case and proves the theorem.

## 7. Primary literature and read depth

All sources below were opened at their primary text on 23 September
2026. These are theorem-level imports, not audits of their complete
proofs. The source application is given above.

- Bogomolov--de Oliveira, *Stein small deformations of strictly
  pseudoconvex surfaces*, [author preprint](https://www.math.miami.edu/~bdeolive/amss.pdf):
  Theorem (2'), printed page 2; Definition (1) and Proposition (2),
  printed pages 6--7, including its differentiable-triviality proof.
  Hypotheses: smooth minimal relatively compact strictly pseudoconvex
  surface. The enlarged minimal resolution meets these hypotheses.
- Mark--Piccirillo--Vafaee, *On the Stein framing number of a knot*,
  [arXiv:1710.08346v1](https://arxiv.org/pdf/1710.08346v1):
  section 3, printed page 15, the contact-map paragraph and Theorem 3.1.
  The theorem assumes a nonzero hat-Floer map in the specified Spin-c
  structure on the integer two-handle cobordism; section 3 constructs it.
- Forstneric, *Stein domains in complex surfaces*, J. Geom. Anal. 13
  (2003), 77--94, [primary PDF](https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf):
  Appendix Theorem II, printed pages 91--92, including the argument
  for negative square. Its exception is a homologically trivial sphere.
- Honda, *On the classification of tight contact structures I*,
  Geom. Topol. 4 (2000), 309--368,
  [primary PDF](https://msp.org/gt/2000/4-1/gt-v4-n1-p11-p.pdf):
  Theorem 2.1, printed page 312. The appended
  [erratum](https://arxiv.org/pdf/math/9910127), printed page 1501,
  names Proposition 5.8 and Theorem 2.2(1) as the incorrect statements;
  the lens-space Theorem 2.1 used here is unchanged.
- Lisca, *On symplectic fillings of lens spaces*,
  [arXiv:math/0312354v4](https://arxiv.org/pdf/math/0312354v4):
  definitions and Theorem 1.1, printed pages 2--3. The theorem classifies
  fillings of the standard quotient contact structure up to oriented
  diffeomorphism and smooth blowups. Only its `L(2,1)` specialization is
  used. The one-entry continued fraction leaves a single filling before
  blowups, with the handle count computed above.

No Gordon--Luecke, Hom cabling, or classification of general lens-space
contact structures beyond Honda's one-element count is needed.

## 8. Hostile controls, scope, and remaining work

The closest local positive-loss control is the reviewed invariant germ

```text
P=c^4+uc,
Q=c^6+(3/2)uc^3+(3/8)u^2,
J(P,Q)=-(3/4)u^2,
```

on the quotient by `(u,c)->(-u,-c)`. It has `g=2,e=3` and surplus one.
It is consistent with all local inputs here. It has no marked original
source four-ball plus target `T(r,s)` end satisfying section 2. In
particular it does not supply the sphere with square `-2` and Chern
pairing `-2` used in section 5.

The smooth affine Danielewski control in S1 section 5 has a legitimate
unknot trace with `n=-2k` and Chern magnitude `2k-2`. It satisfies sphere
adjunction with equality `-2`; it never produces the incompatible zero
in section 5. Its target is not `A2`, so the transfer and Euler relations
of section 2 are absent. A general quotient resolution is also a valid
Stein-deformation control: its exceptional chain alone does not provide
the additional disjoint nonzero trace class in section 6.

As numerical calibrations, the old tuples
`(A,g,D,k,r,s,e,mu)=(2,2,3,1,3,4,3,6)` and
`(3,3,4,2,3,5,5,10)` satisfy all equations (3.4), (2.2), and the
half-sheet bound. They are rejected by sections 5 and 6, respectively,
rather than by an additional finite search. No computation is used as
evidence for the universal claim.

The source `C* x C` lacks the original four-ball and the C3 control lacks
the four-dimensional torus-trace and filling problem. Ordinary finite
quotient germs satisfy the local lens congruence but fail the global
source-end entrance. The actual automorphism case has no missing prime.

**Evidence boundary.** The new arithmetic, same-boundary Stein adapter,
embedded-trace Floer application, and two contradictions are author
proofs pending fresh independent review. Existing scoped reviews are
reused; no status is promoted here. The proposed R5 exclusion retains
the marked non-special coprime end contract. Several missing primes,
special infinity, and reducible nonproper curves remain outside its
scope. The previously reviewed `t=2` argument is not replaced or
independently audited by this packet. Unrestricted JC2 remains open.

**First gap in this candidate:** none claimed within its displayed
source sector; independent review must reconstruct especially the
same-boundary Stein deformation, the unique Spin-c extension across the
surgery cut, the oriented lens parameter, and the contact-to-filling
application. If any upstream source-end producer is withheld, sections
3--6 survive as the explicit conditional consumer of (2.1)--(2.5) on
the same actual normalizer.
