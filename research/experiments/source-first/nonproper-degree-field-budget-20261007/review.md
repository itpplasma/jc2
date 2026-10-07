# Independent reconstruction of the nonproper degree budget

VERDICT: PASS

REVIEWED SCOPE: For the stated literal plane Keller source with mu>1, the
complete normalization norm budget, generic source-line injectivity, positive
target-infinity excess, Chau's parameter-degree quantization with its covering
degree retained, low-degree nonproper-component exclusion, and the resulting
bound `mu<=d-1-r*tau*ceil(3/tau)`. All primes in the stated divisorial
accounting and e=1 are included. No sibling geometric formula, pending
target-coordinate-minimum, or JC2 conclusion is accepted or assumed.

FIRST BAD BRIDGE: none in the frozen claimed scope.

## Frozen inputs and evidence

Read base: `0da238d97c98ecc2e3e5763202e9ee30556367f6`, verified to exist.
Reviewed `result.md` SHA-256:
`b3fb57166ef81649184ce26310bb0890cd9cfd0eaf2468cb0ee5021eef5786d9`.
Before reconstruction the file matched `freeze.json`; the prescribed
`git diff --no-index --binary /dev/null PATH` reproduced patch SHA-256
`26f497f4a467b8418ad0efc4207997e989566d423164dc6c66dd99f79ec57f1a`.
This is an immutable uncommitted candidate with an exact digest, rather than
an assumed unreproducible worktree state.

I read the candidate and its source/computation conventions, then reconstructed
the geometry and field-degree arguments. The local primary PDF
`literature/chau-2004.pdf` matches frozen SHA-256
`68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`.
I read Theorem 1 across printed pages 203–204 and its surrounding normalization
discussion, including the start of page 205. Theorem 1 assumes the full constant
nonzero Jacobian and total degrees equal to y-degrees with constant nonzero
leading y-coefficients. It gives polynomial parameters with the two positive
degrees in the reduced source-degree ratio. It does not state that these
parameters are birational. The printed Corollary 1 coefficient formula is
not used here.

After reconstruction I replayed `check.py`; its 37 exact checks pass and
agree with `checks.json`. The checker SHA-256 is
`2467833b8e8be29ac7120436782c87f9632e9b4a99bc8df2b661912c64569c83`.
I separately checked generic norm/image degrees on two-shear automorphisms.
These computations are behavioral controls, not universal proofs.

## 1. Full carrier and the generic-line norm

The nonzero Jacobian makes P,Q algebraically independent and the source map
etale and quasi-finite. The normal finite Zariski-main carrier with its source
open is the full integral closure A of R in L. Normalize the fixed target P2
in L; finiteness of normalization over this excellent surface gives the finite
normal projective Ybar, whose affine target chart is Y=Spec(A). No source
compactification has replaced this target normalization.

If X=Y, F is finite etale. A connected finite etale cover of complex A2 is
trivial because its analytic space is simply connected, contradicting mu>1.
If Y minus X were only codimension two, normal extension of regular functions
would give `Gamma(Y,O)=Gamma(X,O)`, hence A=S; the affine open immersion
would then be an isomorphism. Thus a missing divisor exists.

For a missing divisor E, if both x and y were in its DVR, then
`A subset S subset O_(Y,E)` would extend the generic inverse inclusion to
the source plane. Its center would map back to E under the open immersion,
contradicting the missing marking. Therefore M_E>0. Finite images of missing
divisors are target curves. More generally the complete nonproper locus is
the image of Y minus X: outside that closed finite image a compact target
neighborhood has a compact inverse image in X; at a missing point, density
of X gives approaching source points whose inverse images cannot form a
compact subset of X. Consequently every nonproper curve component has a
missing height-one prime over its generic point. Isolated missing points,
whether present or absent, do not enter the principal-divisor calculation.

There are finitely many affine missing divisors and finitely many W over the
fixed target infinity divisor. A generic constant linear source frame preserves
ordinary degrees and the maximum pole at each prime, and makes both coordinate
leading coefficients nonzero whenever that is needed. At W at least one
coordinate is polar, since both target coordinates are polar and are polynomial
in x,y. A generic affine linear h has valuation -M_E at every missing E and
-m_W at every W. Leading cancellation imposes only proper exceptional choices
of constant coefficients, so all these requirements can be met together.

Let C be the distinct-pair collision incidence `F(z)=F(w), z!=w`. Projection
to z is quasi-finite, hence every component has dimension at most two.
Sending a pair to its unique affine joining line is an algebraic map to the
two-dimensional line space. A dominating component has zero-dimensional generic
fibers; a nondominating component is avoided by a generic line. There are
finitely many components, and a zero-dimensional finite-type fiber has finitely
many points. Thus a generic line has only finitely many distinct collision
pairs. A map of that line having generic degree greater than one would yield
a one-dimensional distinct-pair incidence on the line, contradicting this.
Therefore F restricted to the generic line is generically injective.

Choose its direction also avoiding the highest homogeneous zero sets of P,Q.
The maximum parameter degree is then d. Homogenizing `[P(t):Q(t):1]` to
degree d has no base point: at finite t its final coordinate is nonzero, and
at infinity at least one top coefficient is nonzero. Its image projective
curve therefore has degree d, because its generic covering degree is one.
A generic line's image can avoid coincidence with any missing target component:
otherwise the line is a component of the corresponding fixed source inverse
image curve, which has only finitely many line components.

On Y the rational function h has just the source-line divisor as a zero,
with multiplicity one, and order -M_E at every missing divisor. At every
other affine retained prime it has order zero. The residue degree on the
line-image divisor is one by the injectivity just proved. The norm's finite
divisor is therefore that image curve once, minus the missing target curves
with coefficients `sum_(E over Gamma) M_E f_E`. Normalization does not omit
retained primes over those curves; their generic h-orders are zero.

The target affine plane is factorial with only constant units. Thus the norm
is, up to a nonzero constant, the image-curve equation divided by the indicated
missing-curve equations. Its target-infinity order is
`-d+sum_E M_E f_E deg Gamma(E)`. Computing the same norm order by pushing
upstairs valuations gives `-sum_W m_W F_W`. This proves (1), and the ordinary
finite DVR degree formula gives `mu=sum_W e_W F_W`, proving (2). No affine
missing ramification factor belongs in the norm coefficient: it is residue
degree times the normalized upstairs valuation.

## 2. Strict excess at target infinity

After swapping outputs so deg P=d, `u=1/P`, `z=Q/P` are coordinates at the
generic target infinity divisor. The target form is
`-u^-3 du wedge dz`. At any W, u has order e and its leading normal
derivative has order e-1, with nonzero coefficient in characteristic zero.
The residue of z is separating in the finite residue extension; the competing
term has higher order. Hence the pulled-back target volume has order
`(e-1)-3e=-2e-1`. The SAME constant nonzero polynomial source Jacobian
identifies this with `v_W(dx wedge dy)`.

In the generic linear source frame, `x=a t^-m+...`, `y=b t^-m+...`.
The wedge has order at least -2m-1. This proves m>=e, without assuming either
index is ramified. If equality holds, its leading coefficient must be nonzero,
so the residue b/a has nonzero derivative and is nonconstant. The valuation is
then centered at the generic source line at infinity: `1/x` has positive
order and `y/x` has transcendental residue. This source line DVR has fraction
field L and is dominated by the same normalized valuation. Every field element
is a power of its uniformizer times a unit; its units remain valuation units.
Normalization of the value group forces that uniformizer's value to be one.
Thus m=1 and the valuation is the source line valuation itself.

At that valuation `-v(P)=deg P=d`, while being over target infinity gives
`-v(P)=e`. Equality m=e would force d=1. A degree-one constant-Jacobian map is
an affine automorphism, incompatible with mu>1. Therefore each W satisfies
`m>=e+1`, including e=1. Summing gives

    d=mu+eta+S,  eta=sum_W F_W(m_W-e_W)>=sum_W F_W>=1.

The affine missing indices play no role in this infinity inequality. Source
and target infinities were compared only within this equality-case argument;
no unrelated compactification data were combined.

## 3. Chau parameter field degrees and component degrees

An additional generic linear source adaptation can satisfy Chau's total/y-degree
and constant-leading-coefficient hypotheses for both outputs; the ordinary
degrees, tau and norm budget are unchanged. Let their reduced degree ratio be
(a,b), coprime, with max(a,b)=tau. For any nonproper component, Theorem 1
supplies a polynomial parameter `(p(t),q(t))` of degrees na,nb, n>=1.
Let `h=[C(t):C(p(t),q(t))]`, its actual generic field degree. Since
`[C(t):C(p(t))]=na`, the field tower shows h divides na. The same argument
with q shows h divides nb, hence h divides n by coprimality of a,b.

Homogenization of this parameter is a base-point-free P1 map of degree n*tau.
Its generic degree onto its projective image is h. Pulling back a generic
hyperplane gives `n*tau=h deg Gamma`; hence

    deg Gamma=(n/h)*tau in tau*Z_(>0).

Singular images and a multiple parameter are both allowed. For example the
cusp parameter `(t^4,t^6)` has h=2 and curve degree 3, rather than degree 6.
No coefficient formula from Chau's Corollary 1 is required for this deduction.

## 4. Coordinate fibers and both quadratic ranks

If a component lies in a polynomial coordinate fiber H=c, choose a genuine
target polynomial automorphism with H as one coordinate. It has constant
nonzero Jacobian. Composition retains the literal polynomial source, the
whole nonzero Jacobian identity, R and its full normalization. Both target
automorphisms are proper homeomorphisms, so the component remains nonproper.
After a fresh generic linear source change Chau applies to this transformed
pair. It requires positive parameter degrees for both coordinates, contradicting
the constant H-coordinate of the component. This is a separate contradiction;
the transformed output degrees or projective boundary are not inserted into
the original norm budget or tau.

Lines are coordinate fibers. For a degree-two irreducible affine curve, the
quadratic homogeneous part has rank one or two over C. In rank one, linear
adaptation gives `u^2+alpha u+beta v+gamma`; irreducibility forces beta!=0,
since otherwise the polynomial factors in C[u]. Completing the square makes
a parabola, and the triangular polynomial coordinate `v-f(u)` rectifies it
to a coordinate fiber. In rank two, linear adaptation gives
`uv+alpha u+beta v+gamma`; translating gives `(u+beta)(v+alpha)=c`.
Irreducibility forces c!=0. A polynomial parameter would give two polynomial
factors with constant nonzero product. Both would be units in C[t], hence
constant, contradicting a nonconstant parameter. These cover all degree-two
irreducible cases; no general curve-rectification result is needed.

Thus every component has degree at least three and, by the already proved
quantization, at least `B_tau=tau ceil(3/tau)`. Every distinct component has
at least one missing prime and each corresponding M,f is a positive integer.
The sum retains all primes even when several have the same target component,
so `S>=r B_tau`. Together with eta>=1 this proves (T), and B_tau>=3 proves
`mu<=d-4`. Also S is a tau-multiple; since d is a tau-multiple,
`mu+eta` is zero modulo tau. This arithmetic is in the original target frame.

## 5. Controls and limitations

The negative host's smooth quadratic algebra
`C[g,y,w]/(w^2+w-gy)` is finite and normal, with fraction field C(s,y),
`w=sy`; it is the full integral closure. Its source complement is exactly
`y=0,w=-1`, while `y=0,w=0` is retained. For the generic source line
`s+C=0`, `C=y^2-ay-b`, the quadratic field norm is
`C^2-C/y-g/y=-R/y`, `R=g+C-yC^2`. R is the degree-five line-image relation;
at y=0 it is g-b, so the denominator does not cancel.

At target infinity `g=1/t,y=z/t`, the discriminant is
`t^-2(t^2+4z)`. The unique generic upstairs prime has e=1 and residue degree
2 because z is not a square in C(z). The old s is regular there, while
`X=s+y^2` has pole two. Thus the norm has pole four, S=1, mu=2 and eta=2,
giving d=5. This host has a nonconstant source Jacobian and a retained
critical curve. It tests the complete norm accounting; it cannot certify the
constant-Jacobian volume step or Chau's conclusion. Its line nonproper image
violates the Chau degree obstruction exactly outside the Keller hypothesis.

For arbitrary two-shear automorphisms the stated inverse compositions are
polynomial identities, mu=1 and the nonproper locus is empty. Their generic
line norm is the line equation evaluated on that inverse; it has degree d=mk.
The target normalization is the identity, so its single infinity prime has
e=F=1, source maximum pole d, and eta=d-1. This verifies that the norm and
infinity statements respect unrestricted-degree genuine automorphisms even
though these maps fall outside the final mu>1,r>=1 hypotheses.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: The entire claimed inequality survives
unconditionally under the stated Keller source hypotheses, with classical
Chau Theorem 1 as the precise external input. It supplies a degree/field-degree
restriction and component budget, not an inverse or a bound on d.

UNNECESSARY DEPENDENCIES: No Euler-characteristic formula, sibling slack,
weighted pole descent, monic-key hypothesis, target-coordinate-minimum,
birational Chau parameter, or Chau Corollary 1 coefficient formula is needed.
The norm budget itself needs quasi-finiteness and the full normalization;
constant Jacobian is consumed by the strict volume comparison and Chau steps.

NON-CLAIMS: Smaller mu and unbounded source degrees remain. No regular boundary
connection, branch interpolation budget, JC2 closure, literature priority,
or promotion of shared state follows. This audit changes only its owned review.

REOPENING CONDITION: A continuation must give a new same-source lower budget,
component restriction, or degree control that excludes profiles still satisfying
(T). Stronger assumptions about parameter injectivity or mixed compactifications
cannot replace such a producer.
