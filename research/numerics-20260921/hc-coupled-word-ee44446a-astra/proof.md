# A coupled cusp word and its missing-prime obstruction

21 September 2026. DISCOVER/FALSIFY; AUTHOR-PROOF, pending fresh Luna Max
reconstruction. Reader: the CC coordinator and the independent mathematical
reviewer. Assignment base: `ee44446a240ee30c72ee5150158241d229c6e6a0`.
Source refresh: `8b4e104bf3ed96a57f30479b6194e21bf9383a4f`; the intervening
change concerns T123 assembly and changes none of the inputs used here.
Only this isolated packet is authored. No authoritative status is changed.

## 1. Result and contract

The frozen two 4-cycles extend to an explicit degree-seven polynomial cover
of the complement of a cusp and a line. The complete complement relation
does not exclude them. An actual cusp-tube path transports all the frozen
first-node sets to the second-node sets. In that tube frame the leak becomes
zero and joint transitivity is lost. In the original pencil frame the
requested missing degree one over the line cannot occur: its pullback is
one irreducible curve of residue degree seven.

This is a coupled hostile control for an unmarked complement-word test,
and an exact obstruction to extending the prescribed marking on this
carrier. It is not a coupled realization of the source ledger. In
particular, it does not show that the fixed passport is impossible on every
nonimmersed target, and it is not a Keller map or a JC2 counterexample.

The fixed data, with permutations acting on the left and products evaluated
rightmost first, are

```text
Omega = {0,1,2,3,4,5,6}; mu=7; r=0; e1=1; e2=5;
a1=a2=identity;
p=b1=(2 3 4 5); q=b2=(0 1 4 6);
E1={0};       E2={1,2,3,4,5};       A1={6};
E1'={2};      E2'={0,1,3,4,6};      A2={5}.
```

These are the first hit in `../hc-cycle-joint/receipt.json`, SHA-256
`8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420`.
Its reviewed finite ledger is `1+5+0=7-1`, and its leak in the displayed
pencil frame is `1-|A1 intersect A2|=1`.

The named consumer is BP23 CC-02/03/12 and the successor to
`N_20260921_HC_UNCOUPLED_AFFINE_INTERSECTION_CONTROL`. The discriminator is
an actual inclusion of a punctured component into its normal tube and then
into the complete complement, together with an actual finite normalization.
No new permutation search, degree increase, free intersection matrix, or
independent rewhiskering is performed.

For orientation, the immersed case was already excluded by the reviewed
RED-overlap-credit Lemma 4: `e2=5` violates `2e2<=mu=7`. That old exclusion
is not a result of this packet. The new control has a singular analytic
branch on the second component, so the immersion hypothesis fails. In a
hypothetical actual source with these degrees, C/287 already excludes any
intrinsic multibranch point on that component. A remaining second component
must therefore have only unibranch finite singularities and at least one
singularity if the quoted affine-line-component exclusion is used.

The control's first component is itself an affine line, so that same quoted
theorem already prevents this complete divisor from being a Keller
nonproper divisor. No previously open Keller stratum is excluded here.
The new datum is the explicit coupled word and its prime-marking test;
the line provides the smallest two-puncture carrier on which to derive it.

## 2. The curve, finite map, and marked infinity

Use target coordinates `(U,W)` and control-normalizer coordinates `(U,V)`.
These do not rename the immutable target's Keller pair `(P,Q)` or its rings.
The surface `N` below is a control normalization, not an asserted Keller
normalization `Y`.

Set

```text
T=A2_(U,W),       N=A2_(U,V),
C1={U=1},        C2={W^2=U^7},       D=C1 union C2,
Q7(U,V)=(-5V^7+21UV^5-35U^2V^3+35U^3V)/16,
pi:N -> T,       pi(U,V)=(U,Q7(U,V)).                       (1)
```

The normalization of `C2` is `t -> (t^2,t^7)`. Its only finite singularity
is the unibranch cusp `(0,0)`, of multiplicity two. The line and cusp meet
at `y_-=(1,-1)` and `y_+=(1,1)`, transversely. There are no further finite
intersections or singularities.

The equation for `V` over `C[U,W]` is monic:

```text
V^7-(21/5)UV^5+7U^2V^3-7U^3V+(16/5)W=0.                   (2)
```

Consequently (1) is finite free of rank seven. Equivalently, for fixed
generic `U` its second coordinate is a degree-seven polynomial in `V`.
The domain is normal and has the resulting degree-seven function field,
so it is the integral normalization for this field extension.

Direct calculation gives

```text
det(d pi)=dQ7/dV=(35/16)(U-V^2)^3,
Q7(V^2,V)=V^7.                                             (3)
```

Thus the entire finite branch locus is `C2`. Over either smooth branch
point of a vertical fibre there is one ramification point of index four
and three simple points. Over `U=1` the exact factorizations are

```text
16(Q7(1,V)+1)=-(V+1)^4(5V^3-20V^2+29V-16),
16(Q7(1,V)-1)=-(V-1)^4(5V^3+20V^2+29V+16).                 (4)
```

Both residual cubics have discriminant `-980` and do not vanish at the
corresponding ramification point.

Infinity is not filled or discarded. On each vertical fibre `U=u!=0`,
the map `P1_V -> P1_W` has a single point above `W=infinity`, of index
seven. If `x,y` are the two positive finite meridians chosen below, the
based infinity word on that fibre is

```text
d_infinity=(xy)^(-1).                                     (5)
```

Its action is a 7-cycle, not the identity. In the ordinary projective
target, both components meet `[0:1:0]`: the cusp parametrization has pole
orders `(2,7)` in `(U,W)`, while the line has orders `(0,1)`. The projective
cusp has equation `W^2 Z^5=U^7`; restricting to the projective line
`U=Z` gives intersection multiplicity five at that infinity point, in
addition to the two affine intersections. This shared point and the word
(5) are part of the control. No SNC boundary, Keller volume decoration, or
source-sphere filling is inferred from them.

## 3. One complete based complement presentation

Let `V_D=T\D`. Project to `U`. Over

```text
B=C\{0,1}
```

the fibre is `C_W\{+U^(7/2),-U^(7/2)}`. Fix `U_*=2` and basepoint
`b=(2,100)`. Take a base disk containing `0,1,2` in `|U|<3`; its punctured
part carries all base generators. The constant section `W=100` avoids
both moving points on this disk, since `|U|^(7/2)<100` there.

Choose an ordered geometric meridian basis `x,y` in the fibre, about the
negative and positive punctures, with stems based at `W=100`. Choose the
standard positive half-twist convention

```text
beta(x)=xyx^(-1),       beta(y)=x,       c=xy,
beta(c)=c.                                                (6)
```

Let `alpha` be a positive base meridian of `U=0`, with its stem passing
above the excluded value `1`, lifted by the same constant section. Let
`a` be the analogous meridian of `U=1`. The moving unordered pair has
braid `beta^7` along `alpha`: its difference turns through seven half
turns. It has trivial braid along `a`. A bundle presentation before
restoring the fibre `U=0` is therefore

```text
<x,y,alpha,a |
 alpha^(-1)x alpha=beta^7(x),
 alpha^(-1)y alpha=beta^7(y),
 [a,x]=[a,y]=1>.                                          (7)
```

Restoring `U=0` in the complement kills `alpha`. Its lifted loop contracts
over the disk using `W=100`; the remaining relations are exactly the
van Kampen monodromy relations. The vertical fibre `U=1` remains deleted,
so `a` remains. Since `beta^(2k)` is conjugation by `c^k`,

```text
beta^7(y)=c^3 x c^(-3).
```

The `y` relation, together with preservation of `c`, implies the `x`
relation. We obtain the complete affine presentation

```text
pi1(V_D,b)=<x,y,a | (xy)^3 x=y(xy)^3, [a,x]=[a,y]=1>.       (8)
```

In particular the relation is the seven-letter equality
`xyxyxyx=yxyxyxy`. The bundle has no other finite exceptional base value,
and polynomial monicity prevents finite-base escape. This is an affine
presentation: no relation `xy=1` is added at infinity.

For the standard presentation convention and monomial braid calculation,
the primary source checked is D. C. Cohen and A. I. Suciu, *The braid
monodromy of plane algebraic curves and hyperplane arrangements*,
arXiv `alg-geom/9608001v1`, §§4.1 and 4.4, Example 4.5, PDF pp. 9–11:
<https://arxiv.org/pdf/alg-geom/9608001>. Those sections give the bundle
presentation, the Artin action, and the braid of `z^p-x^q`. The vertical
component in (7) is kept explicitly; only the generator for the restored
fibre is killed. This paragraph records a checked background convention,
not a new literature-registry entry or a novelty claim.

## 4. Actual monodromy and one simultaneous relabeling

Restrict (1) to the inverse image of `V_D`. This is an actual connected
degree-seven étale cover. Its meridian `a` acts trivially because the
finite map extends unramified across a generic point of `C1`.

The monodromies of `x,y` each have type `(4,1,1,1)` by (3)–(4). They
generate a transitive action: the inverse image of a fixed generic
vertical punctured line is a complex line with finitely many points
removed, hence is connected. Their two moved supports have size four,
their union is all seven letters, and their intersection is one letter.

This determines the ordered pair up to one simultaneous relabeling. Let
`s` be their common moved sheet. Label `s` by `4`, and label successive
positive `x`-iterates of `s` by `5,2,3`; label successive positive
`y`-iterates by `6,0,1`. The cycles are then exactly

```text
rho(x)=p=(2 3 4 5),       rho(y)=q=(0 1 4 6),       rho(a)=1. (9)
```

No separate conjugation of the two generators is made. Transport the
fibre and its two stems from `U=2` along the positive real interval to
`U=1+epsilon`, with `epsilon>0` small. The two meridians then lie in the
two node balls and give the frozen pairs `(a1,b1)=(1,p)` and
`(a2,b2)=(1,q)` in this one frame. The line meridian is `a` at both nodes,
as is also visible from its centrality in (8).

The finite images of complete words are

```text
c=pq=(0 1 5 2 3 4 6),
c^3=(0 2 6 5 4 1 3),
c^3 p c^(-3)=q,
c^3 p=q c^3=(0 2)(1 3)(5 6),
[p,q]=(4 5 6).                                            (10)
```

Thus (8) holds and (5) acts as `c^(-1)`. A node commutator or the entire
cusp relator cannot reject this pair: it is the monodromy of (1).

## 5. The cusp-tube path and all endpoint labels

The conjugating word in (10) can be derived from an actual path of the
cusp branch, rather than inferred from abstract conjugacy. Retain the
fixed fibre stems `eta_x,eta_y`. The standard half-twist isotopy giving
(6) can be chosen with path-groupoid action

```text
beta(eta_x)=x eta_y,             beta(eta_y)=eta_x.          (11)
```

The normal endpoints are framed by this isotopy. Induction using (6)
gives

```text
beta^(2k)(eta_y)=c^k y^(-k) eta_y,
beta^(2k+1)(eta_y)=c^k x^(-k) eta_x.                        (12)
```

Track the positive cusp puncture along the actual base loop `alpha`.
It ends at the negative puncture. A sufficiently small common normal
offset of this track lies in the normal tube of
`C2\{(0,0),y_-,y_+}`. The trace of `eta_y` supplies the comparison of
its endpoint stems. By (12), after filling `alpha` as above its based
word is

```text
g=c^3 x^(-3).                                             (13)
```

The square swept by the stem gives this based comparison (or its inverse
if the track orientation is reversed). In the convention of (8) it says
`y=g x g^(-1)`. Append three positive normal-fibre turns at the negative
endpoint to get the equally explicit tube comparison

```text
h=g x^3=c^3.                                              (14)
```

The track giving `g` is oriented from the positive node to the negative
node. The word `h` in (14) is the reverse negative-to-positive frame
comparison: it conjugates the negative local group to the positive one.
Thus (15) transports the first-node sets to the primed sets. If the path is
used in the positive-to-negative direction, use `h^(-1)` and reverse every
set equation. These turns are part of this one path, not separate
conjugations of the local groups. Either (13) or (14) has the same action on
each of the three first-node sets because `x` preserves `E2` and fixes `E1`
and `A1` pointwise. The based path can be restricted at both ends to the
node collars by the common real-interval transport used in §4.

In the frozen numerical labels, (14) gives the exact equations

```text
rho(h) E1=E1',       rho(h) E2=E2',       rho(h) A1=A2.      (15)
```

There is also a literal prime behind the order-one part of `E2`. The
whole pullback of the cusp is

```text
256(Q7^2-U^7)=-(U-V^2)^4
             (256U^3-201U^2V^2+110UV^4-25V^6).             (16)
```

The cubic `256z^3-201z^2+110z-25` has distinct nonzero roots, none equal
to one; its discriminant is `-245000000`. Hence the reduced pullback has
the ramified parabola `U=V^2` and three distinct unramified parabolas
`U=lambda V^2`. Each maps with residue degree one to `C2`: on such a
parabola the cusp-normalization coordinate `t=W/U^3` is a nonzero scalar
multiple of `V`. The three fixed sheets of `p` therefore distinguish
three actual unramified primes. Choose the one whose sheet is `1` at the
negative node. Together with the ramified parabola it gives the actual
generic missing set `E2`; the reverse frame comparison `h` sends its
singleton to `3`, giving `E2'` at the positive node. The order-one prime
remains counted even though its meridian is fixed.

If the second node is expressed in the cusp-tube frame (14), the same
path must be used for its group and every set. The resulting data are

```text
rho(h)^(-1) q rho(h)=p,
rho(h)^(-1) A2=A1,
rho(h)^(-1) E2'=E2,
rho(h)^(-1) E1'=E1.                                       (17)
```

The two local groups now generate `<p>`, whose orbits have sizes
`4,1,1,1`. The leak is zero. In the original pencil frame they generate
a transitive group and the displayed leak is one. Equations (13)–(17)
give an actual geometric example of the dependence between basing,
generation, and overlap. They do not justify transporting a cost while
keeping a different generating tuple.

## 6. The component-orbit obstruction

The remaining first-component marking does not extend on this cover.
This follows from either the actual curve or its actual tube, with no
Euler or infinity guess.

**Component-orbit lemma.** Let `pi:N->T` be a finite normal cover of a
smooth complex surface. Let `C` be an irreducible target curve, and
delete finitely many points to obtain a smooth `C^o` on which the cover
is unramified. Fix a common normal-tube offset and its paths. Suppose an
open source is obtained by deleting a union of prime divisors from `N`.
The sheets deleted generically over `C` form an invariant subset of the
monodromy of `pi^(-1)(C^o)->C^o`. Its size is a sum of the sizes of whole
orbits. In particular, a deleted degree-one prime requires a fixed sheet,
and a transitive restriction admits only deleted degrees zero and `mu`.

The general orbit-sum statement and its residue-one corollary are recorded
with their exact hypotheses in `component-orbit-criterion.md`; this control
uses that standard lemma separately from any Keller-source claim.

Proof. Every prime over `C` restricts to a connected finite étale curve
over `C^o`, after enlarging the excluded finite set if necessary. Its
sheets are exactly one monodromy orbit. Normal-tube continuation agrees
with continuation in this curve cover because the map is locally an
isomorphism there. Deleting a whole prime deletes the whole orbit, and
the reverse path preserves the distinction. This proves the assertion.
The same invariant-subset necessity, without assuming trivial inertia,
is the reviewed retained-set tube principle C/284–285; on a tube the
orbit size of a prime with normal index `a_Z` and residue degree `f_Z`
is `a_Z f_Z`. Here all normal indices above `C1` are one.

Apply the lemma to `C1^o={U=1, W!=+1,-1}`. Its fundamental group is
generated by its two puncture meridians. A normal offset `U=1+epsilon`,
with the punctures and stems transported by the same small isotopy as
in §4, maps these two generators to `x,y` in (8). The normal-fibre
meridian maps to `a`. This is an explicit based inclusion, not an
identification of isomorphic abstract groups. Its sheet action is the
transitive subgroup `<p,q>`. Therefore no invariant singleton can be
the missing degree `e1=1`.

Algebraically, the full scheme-theoretic pullback is simply

```text
pi^(-1)(C1)={U=1} subset N,
C[U,V]/(U-1)=C[V].                                        (18)
```

It has one prime, normal index one, and residue degree
`[C(V):C(Q7(1,V))]=7`. Deleting primes over `C1` can give only `e1=0`
or `e1=7`. The prescribed `e1=1` cannot be realized by an open source
inside this normalization. Nor can another normalization of the same
connected complement cover change (18), by uniqueness of integral
normalization.

In the frozen labels the same failure is visible without enumerating
subgroups:

```text
Fix(p)={0,1,6},       Fix(q)={2,3,5},
Fix(p) intersect Fix(q)=empty.                            (19)
```

For example the literal positive `C1^o` loop around the positive node
has image `q`, and it sends the proposed first missing sheet `0` to `1`.
The local choices `{0}` and `{2}` are valid fixed letters at their
respective nodes. They cannot be the transported fibres of a global
degree-one prime over the line. This is the precise additional datum
that the finite passport lacks.

The cusp marking also does not create an actual source ledger. All four
parabolas in (16) meet at `(U,V)=(0,0)`, the only point above the cusp.
Its Jacobian vanishes. If the index-four parabola and the selected
index-one parabola are deleted, an étale open source has no point above
the cusp. The formal branch count with `e2=5` then gives
`Delta_(0,0)=7-5-0=2`, whereas the frozen `r` is zero. The complement
of those two parabolas has Euler characteristic zero, not one. These
are additional visible failures of the original-plane source contract;
they are not repaired by the valid word relation (8).

## 7. Scope, verification, and review boundary

The new evidence is the explicit finite map (1), complete based
presentation (8), simultaneous labeling (9), cusp-tube comparison
(13)–(15), and the actual prime obstruction (18). It is stronger than
an unattached affine intersection matrix. It still does not realize all
source labels or the original-plane Euler ledger.

The reusable consumer is the component-orbit lemma with a **derived**
map from a punctured component to the complete based action. Computing
an abstractly conjugate subgroup, or freely assigning its marked
subsets, does not provide that input. For a new nonimmersed carrier,
one must derive its actual component restriction and test its orbit
sizes against the actual missing degrees. This packet does not infer
that its line-pencil inclusion holds for arbitrary curves.

`check_candidate.py` is an author exact check over `Q` with SymPy
`1.14.0`, and exact permutations/free words. It checks the polynomial
map, pullback factorization, full relator, explicit transport, fibre
infinity, and orbit obstruction. Positive controls delete all or none
of the degree-seven component; omitting one puncture generator admits
fixed sheets and calibrates the need for the complete component word.
Mutations change the cusp exponent, omit the transport of one object,
set the infinity word to the identity, and alter a polynomial
coefficient. The execution receipt is saved separately. This is author
evidence, not independent review or a proof by finite enumeration.

The mathematical audit requested in `review-task.md` must reconstruct
the **path-groupoid step (11)–(14)** and the resulting prime transport,
as well as the complete presentation and source applicability. Passing
the permutation identities alone is insufficient. No repository gate,
Lean proof, novelty certification, independent review, or universal
cycle exclusion is claimed.

Inputs read at their exact scoped statements: C/287–288 (Euler ledger),
C/291 and its local model as identified by the reviews, C/284–285
(actual tube transport), the cycle-source review at `7de2587c`, the
signed-incidence review at `4502b212`, and RED-overlap-credit's result
and independent review at `d38542b0`. The two numerical packets and
their independent reviews remain unchanged. The ambient source,
no-isolated-omission, and branch-separation hypotheses of those reviews
are not inherited by the non-Keller control (1).

```text
MODE / RESULT: DISCOVER/FALSIFY; coupled group control plus a prime obstruction.
CLAIM AND SCOPE: the fixed action has this actual nonimmersed complement
  realization, but its e1=1 marking has no realization on that normalization.
EVIDENCE: literal pencil and cusp-tube words, finite polynomial normalization,
  exact irreducible pullback, author certificate and mutation controls.
FIRST GAP: for another live nonimmersed carrier, derive its component-tube
  action or another source-conditioned word in the original generating frame.
SURVIVING CONDITIONAL SUFFIX: invariant component orbit sums constrain missing
  degrees; the reviewed overlap consumer still requires the same frame.
NON-CLAIMS: no source-ledger realization, general fixed-passport exclusion,
  universal leak bound, Keller counterexample, or terminal JC2 conclusion.
NEXT DISTINCT ACTION: independent Luna reconstruction of this frozen packet;
  then apply the orbit criterion only to a separately specified actual carrier.
```
