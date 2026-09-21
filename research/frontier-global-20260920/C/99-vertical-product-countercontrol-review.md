# Luna proof audit: vertical-product countercontrol

VERDICT: PASS

REVIEWED SCOPE: the fixed literal example in
`/tmp/astra-vertical-product-countercontrol.md`, SHA256
`227bfe15fbcc650da1ea170b1db5086f036b0edb76f14d0eeb353d7b95ddbf9c`, and
the exact algebra/matrix checker
`/tmp/astra-vertical-product-control.sage`, SHA256
`13d16a7b1b6c3c0e0bed9838c224d5e588c3a16e609d309d18743447b13a2675`.
The verdict is for the claimed countercontrol of the *literal marked*
vertical product at `epsilon=1/100`; it is not a claim about a Keller source.

FIRST BAD BRIDGE: none in the fixed-epsilon argument.  The sentence that
the construction works for every `0<epsilon<1/100` is not needed for the
counterexample; it is also supported by the independent discriminant check
below.

## Evidence

1. The discriminant geometry is correct.  For
`f=z^4-2z^2`, the tangent residual is
`q=z^2+2tz+3t^2-2`, and
`f'' disc(q)=(-96)(t-1)(t+1)(t^2-1/3)`.  Thus the component has only
the two simple cusps `t=+-1/sqrt(3)` and the ordinary node `t=+-1`.
At a node the only other parameter over the same abscissa has vertical
difference `1`; at a cusp the remaining parameter `-2t` has difference
`3`.  Hence the translate separation `2epsilon=1/50` cannot put an
intrinsic singularity of one component on the other.  At a mutual point
the tangent vectors are scalar multiples of `(-1,t)` and `(-1,u)`, so
`t!=u` gives transversality.

   The supplied checker independently obtains the primitive mutual
   polynomial
   `67500t^8-135000t^6+90450t^4-25300t^2+2401`, of degree eight with
   gcd with its derivative equal to one.  This gives eight distinct
   smooth mutual nodes once the preceding singular-point exclusion is
   used.  For the optional all-small-epsilon sentence, writing
   `d=2epsilon`, independent elimination gives (up to a nonzero scalar)
   `d^2+9dt^4-6dt^2-2d+27t^8-54t^6+36t^4-10t^2+1`, whose `t`
   discriminant is a nonzero constant times
   `d^4(d-1)^2(d-3)^2(d+3)^6`; hence `0<d<1/50` is also squarefree.

2. The whole-domain total-root map is valid.  With
`p_+=f+az+b-epsilon` and `p_-=f+az+b+epsilon`, being outside
`D_+ union D_-` is exactly squarefreeness of both factors.  Moreover
`p_--p_+=2epsilon`, so the factors have no common root anywhere on the
complement.  Therefore their product is squarefree and
`F_tot:X -> UConf_8(C)` is defined on all of `X`, inducing a genuine
homomorphism to `B_8`.  The two component root maps are the projections
to the two colored four-root configurations; they forget mixed-color
crossing data rather than proving that such data is absent.

3. The based meridians are actual common-basepoint meridians.  On `a=0`
the relevant punctures are `b=epsilon,-epsilon,1+epsilon,1-epsilon`.
The paths from `b=0` to `epsilon-eta` and to `-epsilon+eta`, with
`eta=epsilon/4`, and the counterclockwise radius-`eta` lassos avoid all
other punctures and are normal positive meridians at the `t=0` smooth
points.  In the fixed Morse coordinate
`z=psi(w)=iw/sqrt(1+sqrt(1+w^2))`, one has `f(psi(w))=w^2`, and the four
inner roots are exactly
`w=+-sqrt(epsilon-b), +-sqrt(-epsilon-b)`.
At `b=0` the four points `+-sqrt(epsilon), +-i sqrt(epsilon)` are in the
`w`-coordinate (not literally in the original `z`-coordinate); the
holomorphic coordinate change preserves the braid conclusion.

   Along the positive real approach to `+epsilon`, the first pair shrinks
along the horizontal segment while the second pair stays in separated
vertical neighborhoods; the inverse return transport maps the local
vanishing segment back to the horizontal diameter at the basepoint.
The negative approach gives the vertical diameter.  On each lasso the
nonvanishing inner pair is contained in a disjoint disk and its motion
extends over the lasso disk, so it contributes no hidden mixed braid.
Thus the two total inner braids are positive half twists on crossing
diameters, in one common base frame.

4. Outer-root transport is harmless.  The four remaining roots are in
two disks near `+-sqrt(2)`, with analytic branches
`+-sqrt(1+sqrt(1+xi))`, `xi=+-epsilon-b`.  On a disk containing each
lasso these branches remain distinct, including at the relevant
discriminant value, and the two colors cannot meet because their
polynomials differ by `2epsilon`.  The outer two-point configurations
therefore extend across the lasso disks and are null braids.  The inner
four-point mapping class consequently embeds into `B_8` by adding the
outer strands trivially.  Equivalently, on these explicitly separated
loops one may forget the outer four strands; this restricted operation
is sufficient and is not being asserted as a global uncolored map on
all of `B_8`.

5. The noncommutation certificate has the right logical strength.  In a
standard common frame the diameter half twists are
`A=sigma2 sigma1 sigma2^-1` and
`B=sigma3 sigma2 sigma3^-1`.  The assignment
`sigma1,sigma3 -> U=[[1,1],[0,1]]` and
`sigma2 -> V=[[1,0],[-1,1]]` is a homomorphism because `UVU=VUV` and
the distant-generator relation is automatic.  It sends
`A` to `[[2,1],[-1,0]]`, `B` to `[[0,1],[-1,2]]`, and the chosen
commutator `ABA^-1B^-1` to `[[17,-4],[-4,1]]`, not the identity.
No faithfulness of this representation is required: a homomorphism
that sends a group element to a nonidentity matrix proves that element
was nonidentity.  A simultaneous reversal of the half-twist convention
would only invert/conjugate the displayed words and does not restore
commutation.

6. The marked/unmarked distinction is exact.  The component maps send
`gamma_+` and `gamma_-` to `(A,1)` and `(1,B)`, respectively, so their
commutator is killed in `B_4 x B_4`.  The total map sends them to the two
crossing half twists in the inner `B_4`, whose commutator is nontrivial;
hence the actual complement meridians do not commute.  Any *actual
marked direct-product* assertion placing every `D_+` meridian in one
factor and every `D_-` meridian in the other would force these two
meridians to commute, and is therefore falsified.  This does not refute
an abstract unmarked group isomorphism, nor a product statement about a
quotient/image in which the mixed-braid kernel has already been killed.

## REPLACEMENT ARGUMENT

None needed.  The only useful clarification is to say explicitly that
the four points `+-sqrt(epsilon), +-i sqrt(epsilon)` and the crossing
diameters are in the `w` Morse-coordinate disk; their image under `psi`
is the corresponding crossing-arc picture in the original root plane.

## CONDITIONAL SUFFIX THAT SURVIVES

The countercontrol only invalidates the proposed vertical marked-product
adapter.  It leaves the separately stated conditional C87 product-Euler
theorem logically intact, and it makes no statement about the nonvertical
torsion/15 family, where the two color polynomials can share roots away
from the component discriminants and the same global total-root map need
not exist.

## UNNECESSARY DEPENDENCIES

No Keller-source identification, JC2 conclusion, source-label theorem,
finite-group fingerprint, or faithfulness claim for either the matrix
representation or `F_tot` is used.  The Sage script is an algebraic
replay, not a topology verifier; the based-path and disk-separation
arguments supply the topological bridge independently.

## NON-CLAIMS / REOPENING CONDITION

Do not promote this to a refutation of an abstract product or of the
nonvertical sample.  Reopen only if the proposed product is explicitly
weakened to a quotient/image statement, or if a new argument identifies
the actual mixed-braid kernel with the trivial subgroup; neither is part
of the reviewed claim.
