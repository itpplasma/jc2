# Independent audit of constant marked adjoint spaces

22 September 2026. Fresh independent Astra Low audit using the proof-audit skill.

VERDICT: PASS.

REVIEWED SCOPE: Both equalities W_D=K(W_D intersect V_d) and
M_D=B(W_D intersect V_d) in the literal source C[x,y], for the entire
boundary of a nonsingular polynomial with geometrically integral generic
fibre, and for the complete polynomial-mate pole marking of an actual plane
Keller pair. The stated empty-or-connected boundary-divisor extension also
passes under its explicit fixed-resolution and restriction hypotheses.

FIRST BAD BRIDGE: none.

## Frozen inputs

Base: 6e2009f43879cb7ca42826fbc6b2611b4dae53b5.
Proof SHA-256: 3798114a32682862286ccd86e564819bb96d79f2acab29989ea10b473126121d.
Patch SHA-256: 9966ee6de1bc6b619de26d9a19d14bbf949acf9d3efa02a54189f97e5323b0bb.

I independently recomputed the proof, patch and all nine context hashes in
freeze.json; all match. These are provenance checks, not mathematical tests.
I read the live plan/frontier, candidate, exact directional constant-field
adapter, reviewed finite carrier, fresh two-map pole-boundary review,
previous constancy checkpoint, and dimension-three control. The unchanged
boundary lemma and carrier are reused at their reviewed scopes. No CAS
experiment or formal verification is claimed. The proof file was unchanged.

## Reconstruction of the decisive map

Keep t independent of the rational function u until restriction. Over C(t),
F_t is the graph fibre inside the constant surface Y_C(t). Generic smoothness
in characteristic zero makes this complete fibre smooth. Each horizontal
boundary component has a separable function-field extension of C(u); its
intersection with F_t is reduced. Boundary crossings and vertical components
have closed base values and do not occur on F_t. Geometric integrality
identifies this fibre with the unique smooth completion of the original
localized affine curve. Thus all omitted branches, including nonsplit ones,
are represented by the indicated horizontal boundary intersections.

For connected reduced proper R, H0(O_R)=C, and H1(O_Y)=0 gives
H1(O_Y(-R))=0. Surface duality gives H1(omega_Y(R))=0, with exactly the
positive R twist and cohomological degree one. For empty R the same vanishing
follows directly. After extending constants to C(t), adjunction yields the
surjection from H0(omega_Y(F_t+R)) to H0(omega_F_t(D)). This is an assertion
over the generic field itself, not an inference from a collection of
specializations.

The multiplication direction in (7) is correct. If s is a rational two-form
and div(s)+F_t+R is effective, then

    div((u-t)s)+F_infinity+R = div(s)+F_t+R.

The inverse is division by u-t. Therefore the numerator space is precisely
the constant extension of H0(omega_Y(F_infinity+R)). Cohomology commutes
with this field extension: a finite affine cover of the separated projective
surface has affine intersections, and its Cech complex tensors exactly with
the flat field C(t). This proves both preservation of H1 vanishing and the
H0 identification, without a varying sheaf being confused with a fixed one.

A numerator theta restricts to a regular two-form on all original A2 because
F_infinity and R are boundary-supported. Hence theta=a dx wedge dy for a
polynomial a. The strict original infinity valuation gives
ord(a dx wedge dy)=-deg(a)-3, ord(F_infinity)=d, and coefficient(R)<=1.
Thus a has degree at most d-2. Point blowups do not change this divisorial
valuation. This also handles d=1: the numerator space is zero, and the
surjection forces the logarithmic section space to vanish.

The coefficient map is literal. With z=u-t on the constant surface,
dz=du, and dx wedge dy=dz wedge (-dx/u_y). Therefore the residue of
(a dx wedge dy)/(u-t) is a alpha. The chart dy/u_x agrees in relative
differentials, since du is zero there. Extending this to a C(t)-linear
combination gives exactly sum r_i(u)a_i in the original function field,
with no factor depending on t or boundary coordinates. The surjection
therefore proves W_D=K A_R with A_R contained in V_d. This closes precisely
the moving-horizontal-cancellation gap left by the Low checkpoint.

## Actual marking and literal intersection

The previously reviewed boundary lemma applies unchanged. For each Keller
coordinate the constant-field adapter makes the generic fibre geometrically
integral. Stein factorization consequently has trivial finite curve factor,
so each projective infinity fibre is connected. Both supports contain the
strict original infinity line, and their union R is connected and contained
in the original source boundary. This uses properness only of the resolved
projective morphisms, never of the affine Keller map. On the generic u-fibre,
u's pole divisor vanishes; precisely the horizontal components of v's pole
divisor remain. Their reduced intersections are exactly every pole of v,
and no finite-v puncture is added. No degree-one assertion is imported.

For completeness, the literal saturation has an independent elementary
check. Every nonzero multiple of u-c has degree at least d. Consequently
V_d injects into S/(u-c) for every c, including reducible fibres. In an
expression q(u)h=sum b_i(u)e_i with e_i a C-basis of V_d, reducing at a
root c of q forces all b_i(c)=0. Cancel u-c and repeat, including repeated
roots. All base denominators disappear, proving (K V_d) intersect S=B V_d.
The same reduction establishes independence of that basis over B and K.
Extending a C-basis of U_D=W_D intersect V_d to one of V_d, the equality
W_D=K U_D makes the intersection with B V_d exactly B U_D. No claim about
one selected component of a special fibre replaces this whole-fibre argument.

## Primary imports and limits

I read the displayed statement and proof of
[Stacks Lemma 30.5.2](https://stacks.math.columbia.edu/tag/02KH), including
its separated-scheme Cech argument. Its hypotheses hold for Y over C and
the flat extension C(t); apply it in degrees zero and one. I checked the
surface specialization of [Stacks Section 48.27, Lemma 48.27.1 and
Remark 48.27.6](https://stacks.math.columbia.edu/tag/0FVU) with O_Y(-R).
Cartier adjunction is also reconstructed by the local residue calculation;
its regular-immersion formulation is [Stacks Lemma 48.15.5](https://stacks.math.columbia.edu/tag/0BQZ).
The unchanged connected-boundary review supplies the scoped resolution and
Stein-factorization imports. No new literature novelty claim is made.

Connectedness is substantive: for r disconnected proper reduced components,
the structure-sheaf calculation leaves a C^(r-1) obstruction. A rational
mate may have affine poles, destroying the polynomial-numerator conclusion.
Neither variant is silently covered. The dimension-two step is the H1/H1
surface duality followed by curve residue; the three-dimensional control
has surface fibres and receives no inverse claim from this proof.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: The two descent identities are established
at the stated scope. Any further source-unit or inverse producer is separate.

UNNECESSARY DEPENDENCIES: The finite carrier's geometric containment is now
also supplied directly by the residue numerator argument; only its elementary
literal saturation is needed at the end. Boundary rational components and
SNC are stronger than required for the cohomology vanishing alone. The
polynomial-mate application uses Keller primarily to supply the coordinate
hypotheses; no affine-map properness or invertibility theorem is needed.

NON-CLAIMS: No nonzero constant in U_D, nowhere-vanishing section, inverse
identity, arbitrary-marking theorem, arbitrary rational-mate theorem,
Keller counterexample, or novelty determination. Unit-ideal generation does
not make a finite constant polynomial space contain a unit. Unrestricted
JC2 remains open.

REOPENING CONDITION: A changed coefficient differential, boundary marking,
source surface, degree carrier, or proposed unit/inverse consequence requires
its own review. An unchanged theorem does not need re-review for integration.

Only this review file was written. No authoritative status, index, commit,
or push was changed.
