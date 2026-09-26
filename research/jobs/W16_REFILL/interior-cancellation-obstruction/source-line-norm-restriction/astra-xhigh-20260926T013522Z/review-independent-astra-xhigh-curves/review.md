# Independent review of the three frozen curve/pencil candidates

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Requested review configuration:
Astra xhigh; no delegation. This review changes no authoritative mathematical
status. The candidates remain author artifacts until controller integration.

The three frozen texts and aggregate patch match every supplied SHA-256.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
Patch: `82c45c293de6fa16413331b2400706f57ad877a9938219d7f1a6707063641ef9`.
Only frozen copies supplied candidate statements. Consulted premises were read
at that base; all 44 input-hash entries across the three worker manifests match
the base. The patch additions reproduce the frozen texts exactly. Its paths
include `b/home/ert/proj/jc2/`; reproduction at the repository root strips five
components. This is a reproducible uncommitted packet.

The common carrier is the same polynomial Keller pair over C:
`R=C[P,Q] subset A subset S=C[x,y]`, `K=Frac(R)`, `L=Frac(S)`,
`mu=[L:K]`, with A the integral closure of R in L. The supplied source open
`X=Spec(S) subset Y=Spec(A)` and finite map `pi:Y -> Spec(R)` retain the
complete actual missing boundary. Line base change uses `T=C[t]` and the
actual restriction `R -> T`; the pencil norm instead uses `C(c)`. Neither
field is replaced by a Kummer chart field.

## Worker 2 — conductor, split source sheet, and complete residual ledger

**VERDICT: PASS.**
**REVIEWED SCOPE:** Equations (1)–(12), their stated generic-line exclusions,
the two controls, and the conditional injective-line suffix.
**FIRST BAD BRIDGE:** None within this scope.

**EVIDENCE:** A source line is finite over its image: one nonconstant coordinate
makes its parameter integral. It is also finite over the affine normalizer and
is an immersion there, hence is closed. The map to the image normalization is
finite and unramified at finite points. On smooth projective completions, every
point above target infinity must have its preimage at the single source
infinity. Thus there is one such point, with ramification index equal to the
degree. Riemann–Hurwitz gives `-1=d_map*(2g-1)`, hence `d_map=1`, `g=0`.
This establishes birationality without assuming line injectivity. Every finite
image branch is smooth, but different branches can meet.

The primitive syzygy of `(p',q')` gives `(f_U,f_V)|H=c(q',-p')`; transverse
differentiation gives `E(0,t)=kappa*c`. In the completed plane local ring, an
element supported on branch i is divisible by the product of the other branch
equations. Restricting that product gives conductor exponent
`sum_(j!=i) I(f_i,f_j)`, including tangencies and multiple branches. The plane
genus/conductor formula consequently gives `deg c+c_infty=(d-1)(d-2)`.
Here d is the image degree, equal to `max(deg p,deg q)`, and infinity is one
normalization point, not necessarily a smooth point of the plane image.
The source Bezout identity also retains its infinity intersection multiplicity.

The splitting argument uses the actual map, not a chosen sheet in a ledger.
A normal surface is Cohen–Macaulay; finite dominance over the regular target
surface makes A locally free. The base-changed section defined by H is closed
by separatedness and open because the map is etale along that section.
Therefore `A tensor_R T=T x B` integrally, with residual rank `mu-1`.
Avoiding the discriminant makes B generically reduced; T-flatness then makes
B reduced. Its finite normalization includes all residual components.

The trace determinant of A/R has precisely the divisorial discriminant of the
cited premise; the determinant line is trivial over the polynomial target
ring. Thus its equation differs from `delta_pi` only by a constant, and trace
discriminants commute with this base change. The selected T factor contributes
one. At finite z, the order/normalization lattice index gives
`ord_z delta_pi(p,q)=sum_(w|z)(e_w-1)+2*eta_z`.
For residual degree n, component count r, genera g_j and b_infty points,
Riemann–Hurwitz gives finite ramification `n+b_infty+2*sum g_j-2r`.
Both signs and the factor two in (6)–(7) are correct. The image conductor c
and the residual order defect eta are different objects.

Norms commute with the integral splitting and have valuation weights equal
to residue degrees, here one. They have no lattice-index correction. This
proves (5), (10)–(12), including the minus sign on residual infinity orders.
The numerator matrix in (8) has determinant `-kappa`, so (9) holds at every
finite point, with infinite order allowed for zero functions. The candidate
correctly does not extend this minimum-order assertion to infinity. Empty
residual sums and determinant one handle `mu=1`.

**REPLACEMENT ARGUMENT:** None required.
**CONDITIONAL SUFFIX THAT SURVIVES:** A unit image conductor on one actual line
gives an injective restriction; the frozen reviewed Gwozdziewicz consumer then
applies to the unchanged polynomial Keller pair.
**UNNECESSARY DEPENDENCIES:** No Kummer chart, common pole coordinate, or
boundary-generator primitivity is needed for the curve splitting/conductor
lemmas. The fixed-generator premise is needed for the stated D and numerators.
**NON-CLAIMS:** The nodal formal exact-J control has no polynomial transverse
termination and constructs no actual finite normalizer. The identities give
no new bound on residual poles, genera, or infinity defects.
**REOPENING CONDITION:** An actual-source proof of empty residual contact on
one line, or a new restriction on the complete residual infinity data.

## Worker 3 — generic denominator zeros avoid the image conductor

**VERDICT: PASS.**
**REVIEWED SCOPE:** The single Zariski-open generic-line assertion (1), conductor
and length formulas (2)–(5), and the precisely limited no-go.
**FIRST BAD BRIDGE:** None within this scope.

**EVIDENCE:** Fix the source divisor before choosing the line. Its reduced
support C has dimension at most one. The off-diagonal incidence
`E_C={(a,b):a in C, F(a)=F(b), a!=b}` is quasi-finite over C because the same
Keller map is quasi-finite. Its dimension is at most one. The joining-line
map is regular on distinct pairs, so its image closure cannot fill the
two-dimensional variety of affine source lines. Outside that closure, no point
of `ell intersect C` collides with any other point of ell.

The finite birational normalization argument above ensures that a point with
one preimage has just one image branch; immersion makes that branch smooth.
There are no omitted finite normalization points. Intersecting this open set
with the open set of full-degree restrictions of D_b gives one nonempty open
set of lines, not a separate genericity choice for each zero. Repeated factors
of D_b affect zero-scheme length but do not affect the support-avoidance
argument. Thus `gcd(D_b|ell,c_ell)=1` with every multiplicity retained.

Directly, `Omega_(C[t]/C[p,q])=C[t]dt/(p',q')dt=0`. Restricting the actual
normalizer's different to the source line also gives the unit ideal. These
two assertions do not discard other normalizer sheets over its image.
The completed branch-product proof gives exactly `H|ell=kappa_ell*c`,
`deg c=2*delta_aff`; genus zero and the one infinity point give (5).
No smooth-infinity hypothesis or identification of conductor with
ramification is present. The cited nonempty-boundary ramification premise
makes the fixed D_b nonconstant, so the generic zero length is `deg D_b>0`.

**REPLACEMENT ARGUMENT:** None required.
**CONDITIONAL SUFFIX THAT SURVIVES:** A constant nonzero residual restriction
H on one actual source line supplies the injective-line input.
**UNNECESSARY DEPENDENCIES:** The generic separation proof needs quasi-finiteness
and immersed source-line restrictions, not norm/discriminant estimates or
individual chart indices. Its divisor may be any fixed proper source divisor.
**NON-CLAIMS:** This proves no positive conductor or ramification charge at
denominator zeros. It does not force the entire conductor to vanish or rule
out every possible global relation between the lengths. The displayed line
controls have nonconstant full Jacobian and arbitrary test divisors.
**REOPENING CONDITION:** Control the unrestricted two-dimensional collision
incidence using the same full polynomial source. The fixed-divisor slice
already gives only the proved avoidance theorem.

## Worker 6 — collision pencil and the separation-norm criterion

**VERDICT: PASS.**
**REVIEWED SCOPE:** Assertions 1–4, all degree-zero/degree-drop endpoints,
scheme multiplicities, nonreduced generic algebras, and the positive-rank caveat.
**FIRST BAD BRIDGE:** None within this scope.

**EVIDENCE:** If one y-degree is zero, the Jacobian product identity forces
the other y-derivative to be a nonzero constant; the collision scheme is empty.
Otherwise the displayed polynomial E satisfies `delta*E=-kappa` in B.
Thus diagonal saturation is genuinely unnecessary for this exact-J source,
and the two divided differences retain the full off-diagonal scheme.

Every fibre is an immersed polynomial parametrization. The completed-curve
argument above makes it birational to its image, so collisions occur only
over its finite singular set. Fibres are finite, including their scheme
lengths. Two equations in affine three-space have component dimension at
least one; finite fibres force horizontal dimension-one components. Height
two gives a complete intersection, with no embedded associated primes.
Every nonzero polynomial in c avoids those primes, so B is torsion-free and
flat over `C[c]`. This does not assert that it is finite over that ring.

The saturated projective closure has only horizontal curve components and
finitely many infinity points. Properness near c0 is equivalent to absence
of such points over c0; this remains valid for nilpotent structure. At a point
outside Sigma, equality of P values forces both endpoints to have the same
positive pole order r. Their leading ratio satisfies `lambda^m=lambda^n=1`.
The divided-difference leading sum excludes `lambda=1` in characteristic zero,
hence `ord(delta)=-r`. The directions `[1:0:0]` and `[0:1:0]` cannot occur
there; `[1:1:0]` is excluded by that same leading sum. At degree drops all
three directions and all other saturated endpoints must still be retained.

At affine centers delta is a unit. For each generic Artin local factor, a
composition series expresses the determinant as the residue-field norm to
the positive local length. Consequently every infinity contribution on U is
negative, with no positive contribution available to cancel it. This proves
the local pole criterion and the equivalence with N being a unit on U.
These escaping branches also have poles in both target coordinates, so they
are not affine missing-prime points of the finite normalizer.

Absence of infinity points over Sigma, together with this U criterion, is
exactly global properness. Affine properness gives finiteness; flatness over
`C[c]` gives a free module. Delta and its inverse then have inverse polynomial
determinants, forcing constant N. The fixed-point-free interchange of endpoints
pairs local Artin lengths in every fibre, giving even rank. A nonzero finite
flat algebra has a nonempty fibre everywhere: positive rank is not excluded.

**REPLACEMENT ARGUMENT:** None required.
**CONDITIONAL SUFFIX THAT SURVIVES:** An independently established empty fibre
is an injective actual source line. If properness is also known, flatness
forces rank zero and every fibre is empty.
**UNNECESSARY DEPENDENCIES:** The pencil geometry needs all-fibre immersion;
the actual constant Jacobian supplies it and the explicit diagonal inverse.
No finite-normalizer or Kummer-field replacement is used in the pencil norm.
**NON-CLAIMS:** Constant norm alone misses degree-drop escape. Properness alone
does not give an empty fibre. Formal exact-J rank-two controls and polynomial
non-Keller controls have precisely the limitations stated in the candidate.
**REOPENING CONDITION:** Prove the U pole exclusion, exclude every saturated
endpoint over Sigma, and independently force rank zero or an empty fibre.

## Exact verification and authority boundary

All three hash-pinned scripts passed, including their negative/mutated controls.
They verify explicit algebraic examples, not universal source statements.
An additional independent residual-order oracle used
`B=T[z]/(z^2-u^2*(u^5-u+1))`, normalized by `z=u*w`.
It has genus 2, one infinity point, index length 1 at zero, and discriminant
`4*u^2*(u^5-u+1)` of degree 7. On `T x B`, the element `(u^3,z)` has norm
`-u^5*(u^5-u+1)` and discriminant quotient `-u^3/4`.
This checks the genus/index terms, residue-degree weighting and infinity sign;
omitting either the genus or index contribution fails. It is a curve-algebra
control, not a Keller normalizer. The initial oracle's structural expression
comparison was corrected to polynomial equality before it passed.

No candidate, shared script, graph, queue, rule, commit, or remote was changed.
These three scoped PASS verdicts establish neither a Keller-source exclusion
nor W16/JC2. Only the controller can integrate or promote the results.
