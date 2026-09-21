# The two complex six-sheet exceptions: source degree and a literal corridor

21 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Author: Codex Astra, assigned by the coordinator at `29535ff1`, following
the mathematical base `8bc51d49`. No authoritative status is changed.
Unrestricted JC2 remains OPEN.

## Contract and result

Let

    P(s)=s^4-s^6,
    Q_delta(s)=s^9-(3/2)s^7+(3/8)s^5+(19/64+delta)s^3
                  -(3/32+2 delta)s,
    delta_+=-25/1728+sqrt(-2)/54,
    delta_-=-25/1728-sqrt(-2)/54.

Write `C_delta` for the reduced image of this parametrization. The target is
the following conditional exclusion: `C_delta`, for either displayed
parameter, cannot be the COMPLETE reduced nonproper divisor of an actual
polynomial Keller map `F:A2_C -> A2_C` of field degree `mu>1`.

There are two separate conclusions.

1. Exact local source capacity forces

       e=mu-d=2,  Delta_+=Delta_-=1,  mu=5,  d=3.

   This is a degree bound on the ORIGINAL Keller cover. It does not by itself
   exclude its remaining `S5` action or construct its source.
2. An explicit rectangle corridor on the literal interval `0<x<4/27`
   identifies two based meridians belonging to different analytic branches
   at one mixed cusp/smooth point. C/126 forces that common action to be
   identity. Complete irreducibility and connectedness then exclude the
   source. This second proof does not need the degree bound.

The first new adapter in (1) is the ordinary-cusp inequality with full local
missing degree, proved in section 3. The first new adapter in (2) is the
literal corridor and convex endpoint overlap, proved in sections 5--6.
Neither conclusion uses the failed equal-label endpoint isotopy or the
failed marked continuation. In particular no isotopy class is inferred from
a puncture-label subset.

Established inputs: actual finite normalization/open-source interface
C/201--202; branch separation and actual local orbit correspondence C/126;
the original-source Euler identity in C/287 sections 2--4.1 and C/288; the
pointwise smooth-distinguished-branch extension in C/291 and C/299; the
reviewed BP21 missing-degree-one gate. The arithmetic of BP21-03 and
BP21-05 is rederived where used. T123 higher-singularities/01 sections 4--6
and source-forcing/01 are useful notation, not presumed reviewed beyond
their actual reviewed dependencies. No T123 Seifert, cap or filling theorem
is used. In particular residue degrees are not set to one from infinity.

Consumer: the exact complex-exception task in PLAN; its capacity lemma also
consumes BP21-03's open distinguished-branch adapter at full `A2` scope.
Novelty is UNRESOLVED. This is an author proof, not its own review.

## 1. Exact finite geometry

Work first over `K=Q(eta)`, `eta^2=-2`, in the embedding
`eta=i sqrt(2)`. Put `a=sqrt(2/3)` and `c=4/27`.

The displayed `A1_s` map is finite: `s^6-s^4+P=0` is monic. It is
birational. Otherwise its normalization factor has polynomial degree
`k>1` dividing both 6 and 9, hence `k=3`. A quadratic-after-cubic
decomposition of `P` would, at its order-four point `s=0`, have
`g(s)-g(0)=lambda*s^2*(s-r)`, with `lambda*r!=0`. Its other critical
points are `r` and `2r/3`, contradicting the actual pair `+a,-a`.
Thus the displayed affine line is the normalization of `C_delta`.

At our parameter,

    Q(s)=s H(s^2)+(eta/54)s(s^2-2),
    H(w)=w^4-(3/2)w^3+(3/8)w^2+(61/216)w-7/108.

The derivative gcd is `gcd(P',Q')=s^2-2/3`. More explicitly,

    P'=-2s^3(3s^2-2),
    Q'(0)=-7/108-eta/27 != 0,
    P-c=-(3s^2-2)^2(3s^2+1)/27.

The only nonimmersive parameters are therefore `+a,-a`. Their images are

    y_+=(c, Y),  y_-=(c,-Y),  Y=sqrt(6)(7-4 eta)/486 != 0.

The complete normalization fibres at these two points are respectively

    y_+:  {a, i/sqrt(3)},
    y_-:  {-a,-i/sqrt(3)}.

The projection multiplicities are 2 on the cusp parameter and 1 on the
smooth parameter in each fibre. These are normalization/projection
multiplicities, unrelated to the field degree `mu`.

At `s=+a`, `P''=-16/3` and

    P'' Q'''-P''' Q''=(-1240+32 eta)/9 != 0.

Thus subtracting the tangent slope leaves orders `(2,3)`: the FULL
analytic germ is the ordinary cusp `A2`. The same holds at `-a` by oddness
of `Q` and evenness of `P`. The smooth branch at `i/sqrt(3)` has
`P'=-2i/sqrt(3) != 0`. Its tangent differs from the cusp tangent since

    P''(a) Q'(i/sqrt(3))-Q''(a) P'(i/sqrt(3))
       =-56/27+17 eta/54 != 0.

Hence each point has exactly two analytic branches, an `A2` cusp and a
smooth transverse branch; their local intersection multiplicity is 2.
There is no replacement by a first Puiseux pair of an unspecified germ.

Here is an exact census of the remaining finite singularities. Set

    U(w)=64w^4-96w^3+24w^2+(488/27+32 eta/27)w
                            -112/27-64 eta/27,
    W(w)=(12807+14400 eta)w^2-(12027+2568 eta)w
                            -(6044+4472 eta).

For the actual divided differences `A=(P(t)-P(s))/(t-s)` and
`B=(Q(t)-Q(s))/(t-s)`,

    Res_t(A,B)
      = -(3s^2-2)^4(3s^2+1)^2 U(s^2)W(s^2)/(2^18*3^12).       (1)

`U,W` are squarefree, have no common root, and do not vanish at
`0,2/3,-1/3`. Their twelve simple parameter roots give six ordinary
nodes: four nodes from `U(s^2)=0`, pairing `s,-s` because `Q(s)=0`,
and two nodes from `W(s^2)=0`. At a simple root of (1), every possible
colliding partner has nonzero `P'`; neither special fibre can occur there.
The local product formula for the resultant then gives exactly one partner
and a simple difference of ordinates. This proves both two-branch coverage
and distinct tangent directions. A third branch, a tangency, or two such
nodes with the same target point would force a multiple root of (1).

This proves the COMPLETE finite branch census: six ordinary nodes and the
two specified cusp/smooth points, with no other finite singularity. In
particular all branches away from `y_+,y_-` are smooth. The image of zero
is the smooth point `(0,0)`, whose normalization fibre is just `{0}`:
`Q(1)=(5-eta)/54` and `Q(-1)=-Q(1)` are nonzero.

For later use there are no collisions over the real interval `0<x<c`.
Every parameter over such an `x` is real or purely imaginary, so `w=s^2`
is real in `(-1/3,1)`, with `w!=2/3`. The imaginary part of `U(w)`
vanishes only at `w=2`, where `U(2)=384`. The real and `eta`
coefficients of `W` have resultant

    Res_w(12807w^2-12027w-6044,14400w^2-2568w-4472)
       =-4482721603026432 != 0.

Thus neither factor has a real root. Formula (1) proves the assertion.

## 2. Actual source ledger and local normalization multiplicities

Assume for contradiction that this irreducible curve is the complete
nonproper divisor of an actual polynomial Keller map with `mu>1`.
C/201--202 supplies its normal finite extension `pi:Y->A2` and unchanged
open source `X=A2`, its connected degree-`mu` complement cover, and the
full source boundary needed by C/126. Let `d` be the actual generic
retained degree and `e=mu-d>0` the total missing SHEET degree.

At a finite value `p` with `b_p` analytic branches and `n_p` actual source
points put

    Delta_p=mu-b_p e-n_p.

C/126 gives a disjoint local orbit decomposition indexed by normal fibre
points. At each missing point `z` there is exactly one missing analytic
source branch, mapping to one distinguished target branch `beta`. All
other branch-normal subgroups act trivially on this orbit `O_z`. Let

    alpha_z = generic normal ramification index of that missing prime,
    f_z     = local degree of its NORMALIZED curve map over beta,
    r_z     = number of actually retained sheets on beta in O_z,
    a_z     = alpha_z f_z.

The degree identity is exactly

    |O_z|=a_z+r_z,  Delta_p=sum_(missing z over p) r_z.              (2)

For each fixed analytic target branch,

    sum_(z assigned to beta) a_z=e.                                (3)

Indeed for a global missing prime `M_j` of residue degree `f_j`, its
normalized map to `A1_s` is finite, and its fibre over the normalization
point of `beta` has total multiplicity `f_j`. Multiplying by its normal
index `alpha_j` and summing gives (3). Unibranchness from C/126 ensures
that the local branches are indexed as stated. Neither `f_z` nor `f_j`
is erased or presumed one.

To justify the defect sum in (2), the other branch tests retain the whole
orbit, so its contribution to the intersection of retained sets is
exactly `r_z`; an actual source point is an etale singleton contributing
one to both the intersection and `n_p`. This is the elementary counting
step of the reviewed C/287 ledger, reconstructed here at the exact source.

If the distinguished branch is smooth, filling the other branches kills
their meridian normal closures and factors the orbit action through `Z`.
The reviewed C/291/C/299 cyclic-extension lemma identifies the normal
orbit cover with `(u,v)->(u^k,v)`, with its unique prime over that branch
missing. Consequently `r_z=0`, including a missing unramified singleton.
This is a pointwise statement and does not require global immersion.

The reviewed original-source Euler identity is

    e+sum_p Delta_p=mu-1.                                          (4)

Section 1 and the pointwise smooth lemma give `Delta_p=0` away from the
two mixed points. At each mixed point only cusp-owned orbits contribute.
The reviewed complete-irreducible BP21 gate gives `e>=2`.

## 3. Ordinary-cusp capacity with the complete local adapter

The full complement group of an ordinary cusp has the meridional
presentation

    B3=<a,b | aba=bab>.

For clarity, the analytic equation can be taken as `v^2=u^3`. Its
two-strand local projection has braid monodromy the third power of a
positive half twist. Van Kampen gives precisely this presentation with
`a,b` the two positive fibre meridians. Thus it is an ordinary generating
pair of actual meridians, not merely a normal generating pair.

**Lemma.** On a nontrivial transitive orbit of `B3`, if `r` designated
retained sheets are fixed by `a` and `n=a_missing+r` is the orbit size,
then `2r<=a_missing`.

Proof. Put `c=aba^-1=b^-1ab`. The three elements `a,b,c` are conjugate
meridians, and every pair generates the group:
`b=a^-1 c a` and `a=b c b^-1`. A sheet fixed by any two is fixed by the
whole transitive group, impossible on a nontrivial orbit. The three fixed
sets are therefore pairwise disjoint and have the same cardinality `t`.
Since `t>=r`, `3r<=3t<=n=a_missing+r`. QED.

Apply this to a missing orbit assigned to the cusp at `y_+` or `y_-`.
C/126 makes the smooth-branch meridian normal closure act trivially. The
inclusion of the complement of cusp union smooth branch into the cusp
complement is surjective on `pi1`, with kernel that normal closure: perturb
loops and nullhomotopies transversely to the filled branch away from the
centre, then excise the intersection disks. Thus this EXACT orbit action
factors through the full cusp group and remains transitive. A cusp meridian
fixes all `r_z` actual retained sheets. The lemma applies with
`a_missing=alpha_z f_z`, not a normal index alone. If `|O_z|=1`, the
point is missing and `r_z=0`, so the same inequality is valid separately.

Summing over cusp-owned missing orbits and using (3),

    Delta_+ <= e/2,  Delta_- <= e/2.                               (5)

This establishes BP21-03's concrete local adapter in this full `A2` case;
it is stronger than the two-generator index bound. Missing one-cycles are
allowed throughout. No degree cutoff or unspecified Puiseux truncation
appears.

## 4. The exact degree-five residual before corridor exclusion

At the two mixed points `b=2`. Combining (2)--(4) gives

    n_+=1-e+Delta_-,  n_-=1-e+Delta_+.

Nonnegativity implies `Delta_+,Delta_->=e-1`. With (5), `e<=2`.
The reviewed gate `e>=2` therefore forces

    e=2,  Delta_+=Delta_-=1,  mu=5,  d=3,  n_+=n_-=0.              (6)

Each generic meridian has support at most two and is nonidentity: otherwise
normal generation for the complete irreducible divisor would kill the
connected cover action. Hence it is a transposition. Its normal conjugates
are transpositions whose edge graph is connected by transitivity, so the
actual image is `S5`. This proves the concrete `e=2` case of BP21-05; it
classifies the actual image, not the complement group or the source.

The exact generic missing degree two and this transposition force one
global missing prime with normal index 2 and residue degree 1. C/126 gives
its affine normalization `A1`; its normalized map to `A1_s` has degree
one, hence all finite normalization multiplicities are one. At each mixed
point there are one cusp-owned degree-three orbit (`a_z=2,r_z=1`) and one
smooth-owned degree-two orbit (`a_z=2,r_z=0`), with no retained singleton.
At each ordinary node there are two cyclic degree-two missing orbits and
one actual source singleton. These are constraints on the same original
five sheets, with all primes and residue degrees accounted for.

Before section 6 there is NO contradiction: the abstract local actions
`S3` on three sheets and `C2` on the complementary two sheets realize the
mixed-point counts. Equation (6) alone must not be called an exclusion.

## 5. Exact outer separation on a literal interval

For `0<x<c`, the six parameters have the form

    +u,-u,+v,-v,+ib,-ib,  0<u<a<v<1,  b>0.

Put `t=u/v`. Equality of the first coordinates gives, with
`T=1+t^2+t^4`,

    0<t<1,  v^2=(1+t^2)/T,  u=tv,  b=t/sqrt(T),
    x=t^4(1+t^2)^2/T^3.

The derivative of the last expression is
`2t^3(1+t^2)(1-t^2)(2t^2+1)(t^2+2)/T^4>0`, so it parametrizes the
entire interval once. Define the real ordinates

    R_v=Re Q(v)=v H(v^2),
    R_u=Re Q(u)=u H(u^2),
    rho=Re Q(ib)=sqrt(2)b(b^2+2)/54>0.

The following strict inequalities are the actual geometric certificate:

    R_v>|R_u|,  R_v>rho>0.                                   (7)

They concern the literal points, not their abstract labels. The first two
differences have exact factorizations

    (R_v-R_u)/v
      =(1-t)^3(2t^2+t+2)(10t^4-8t^3+27t^2-8t+10)
          /[216(t^2-t+1)^4],

    (R_v+R_u)/v
      =(1+t)^3(2t^2-t+2)(10t^4+8t^3+27t^2+8t+10)
          /[216(t^2+t+1)^4].                              (8)

All factors are positive. For the only quartic with negative coefficients,

    10t^4-8t^3+27t^2-8t+10
      =(t-1)^2(10t^2+12t+10)+31t^2>0.

For the remaining comparison,

    R_v^2-rho^2
      =(1-t^2)^2(t^2+2)^2 J(t^2)/(46656 T^9),              (9)

where the following integer coefficient list is in ascending powers:

    J(z)=[100,968,4005,8897,11770,12798,19527,25815,
          12366,-11470,-17615,-8163,-1232,68].

A short exact positivity certificate on `0<z<1` is

    (1+w)^13 J(w/(1+w))
       =[100,2268,23421,145440,605475,1787778,3873177,
         6294240,7764741,7240590,4935303,2265516,591381,57834],

again ascending powers. Every coefficient is positive and
`w=z/(1-z)>0`. Thus `J(z)>0`. Equations (8)--(9), including the sign
`R_v>0`, prove (7) for the whole interval. This is an exact polynomial
certificate, not sampled numerics or an unverified sign of a square root.

## 6. Literal central rectangles force an impossible branch identification

Let `L(x)=max(|R_u|,rho)` and choose the actual rectangle

    D_x={z in C: |Re z|<=m(x), |Im z|<=h(x)},
    m(x)=L(x)+(t/2)(R_v-L(x)),
    h(x)=max_(s in {u,-u,ib,-ib}) |Im Q(s)|+t.             (10)

By (7), its interior contains exactly the four central punctures
`Q(u),Q(-u),Q(ib),Q(-ib)` and its boundary misses the curve. The two
outer punctures `Q(v),Q(-v)` lie strictly beyond its right and left edges.
Section 1 proves that all six punctures remain distinct. The rectangles
shrink to zero as `x` decreases to zero.

Fix sufficiently small `x0>0` and `x1<c` sufficiently close to `c`.
At `x0`, the whole rectangle lies in a local ball at `(0,0)` in which the
curve is a single smooth branch. Every positive small meridian around its
four fibre punctures consequently has the SAME image `g` in the actual
cover action; the local ball complement group is infinite cyclic.

Over the compact real interval `[x0,x1]`, (10) is a concrete family of
disks containing four distinct moving points away from its boundary.
First rescale the rectangles to a fixed square, then use small disjoint
moving disks about the four points and a vector field extended away from
them to trivialize this punctured-disk family. Compactness gives a uniform
positive clearance; piecewise smooth boundaries or corners can be rounded
inside the available margin. This elementary configuration isotopy is used
only for the already specified rectangles. It does NOT prescribe a final
isotopy class from the labels, and does not deform the curve parameter.

Transport a boundary basepoint and the four free meridians along this
family. Their images in the global action stay `g` after the same basepoint
transport. Therefore the WHOLE fibre subgroup
`pi1(D_x1 minus its four punctures)` has cyclic image generated by `g`.
Every positive puncture meridian with stem in this disk has image `g`,
because it is a conjugate of one free meridian and that image is cyclic.
This statement includes the actual paths; it is not equality of unbased
meridian conjugacy classes.

Now take an actual sufficiently small local ball `B_+` at `y_+=(c,Y)`.
For `x1` close to `c`, its vertical slice `E_+` is a Euclidean disk around
`Y` containing exactly

    Q(u), Q(v), Q(ib).

The first two punctures belong to the cusp branch and the third to its
smooth transverse branch. The other mixed point is outside the ball.
The height in (10) eventually exceeds the height of this small slice, and
the left edge of `D_x1` is far to its left. Thus `D_x1 intersect E_+` is
a convex disk cut out by the right vertical edge of `D_x1`. By its literal
strict inequalities it contains `Q(u),Q(ib)` and excludes `Q(v)`.

Choose a common basepoint and two small positive meridians, with their
stems entirely in this convex overlap, around `Q(u)` and `Q(ib)`.
They belong to the SAME based local group of `B_+` and to the SAME
central disk subgroup. Hence both have actual permutation image `g`.
But they belong to the normal meridian subgroups of two DISTINCT analytic
branches at `y_+`. C/126 says that those subgroups have disjoint moved
supports on the actual source sheets. A permutation lying in both images
therefore has empty support:

    g=1.                                                       (11)

This conclusion also follows orbit by orbit: on each actual local orbit
at least one of the two branch-normal subgroups is pointwise trivial, so
the common permutation is identity there. Missing unramified cycles cause
no exception.

Finally one positive smooth meridian normally generates the complement
group of a complete irreducible affine plane curve. A direct argument
fills any complement loop by a disk in `C^2`, perturbs off the finite
singular locus and transversely to the smooth curve, and excises small
disks at its intersections. The resulting word is a product of conjugates
of smooth meridians. The smooth part of the irreducible curve is connected,
so its positive meridians are conjugate. Equation (11) kills their actual
action. The actual cover is connected, so a trivial transitive action has
one sheet, contrary to `mu>1`.

This excludes the degree-five source residual and, independently, excludes
the exact `delta_+` member in every actual Keller degree. It neither proves
that the curve complement group is trivial nor uses ordinary generation
by arbitrary local subgroups. Killing a normal generator is the only
normal-generation inference used.

## 7. Algebraic conjugation, controls, and review boundary

Complex conjugation sends the literal parametrization at `delta_+` to that
at `delta_-`: `P` has rational coefficients and
`overline(Q_delta+(s))=Q_delta-(overline(s))`. If a holomorphic polynomial
Keller map had complete nonproper divisor `C_delta-`, conjugating all its
coefficients would give a holomorphic polynomial Keller map with complete
nonproper divisor `C_delta+`, nonzero conjugate Jacobian, and the same
field degree. Properness/nonproperness is preserved by the conjugating
homeomorphisms. Section 6 therefore excludes `delta_-` as well. This is an
explicit source transport, not a presumed real-coefficient hypothesis on F.

The following controls distinguish the load-bearing premises.

- Sharp ordinary-cusp source model: `(x,y)->(x,y^3+xy)`. Its unique critical
  prime `x+3y^2=0` is smooth; its discriminant parametrization is
  `(-3t^2,-2t^3)`. Normal index 2, local residue degree 1 and local degree 3
  give `r=1,a=2`, equality in section 3. Deleting the critical prime makes
  the map etale, but the open source is `C* x C`, with Euler characteristic
  zero. It is not an actual plane Keller source.
- The ordinary-cusp qualification is essential. The exact finite map

      (x,y)->(x,y^5+xy^3+(9/20)x^2 y)

  has Jacobian `(10y^2+3x)^2/20`, unique critical prime
  `x=-(10/3)y^2`, and full discriminant parametrization
  `(-(10/3)t^2,(8/3)t^5)`, an `A4` cusp. Its normal index is 3, residue
  degree 1, local degree 5, and retained defect 2. Thus `r<=a/2` FAILS
  for this full higher cusp (`2>3/2`). The same deletion gives an etale
  `C* x C` source, not a Keller counterexample. This is a source-faithful
  finite-normalization/local-retention control, not an arbitrary passport.
- At a mixed point the permutations `(12),(23)` on three sheets and `(45)`
  on two sheets realize the `3+2` local orbit counts in (6). The local
  ledger alone does not rule them out. What fails is their required
  equality across the two distinguished branches from the actual corridor.
- A transposition normally generates `S5` and has fixed sheets. Normal
  generation never substitutes for based local generation in this proof.
- Removing the source branch-separation premise permits the same nontrivial
  transposition for two branch meridians; the literal corridor alone cannot
  exclude an arbitrary labelled cover.

`check_complex_exceptions.py` checks the exact algebra, complete finite
profile discriminants, positivity identities and deliberately false cusp
and degree mutations. Its numerical/permutation checks do not certify
the topology or the actual source interfaces. See README for execution and
the exact frozen inputs.

**First unsupported bridge:** none claimed inside the author proof; fresh
review must reconstruct the full cusp quotient in section 3 and, separately,
the based central-disk transport/convex endpoint overlap in section 6. A
review that accepts (6) but rejects section 6 leaves exactly the degree-five
`S5`, one missing `(normal index,residue degree)=(2,1)` residual described
above. It must not silently promote the exclusion.

**Non-claims:** arbitrary complex parameters, all-but-four or all-but-thirteen
coverage, all special-infinity divisors, reducible complete supports,
universal source realization, and unrestricted JC2 remain outside this
packet. No counterexample, independent PASS, commit, push, Lean proof or
repository-wide gate run is claimed here. Fresh Luna review is requested
at the exact proof/checker digests recorded in README.
