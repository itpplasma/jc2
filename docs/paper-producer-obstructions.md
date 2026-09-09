# Failed producer mechanisms for the paper proof

9 September 2026. Complete author arguments; no independent review or
unrestricted JC2 conclusion is claimed. These results prevent repeating failed steps while the actual inverse producers remain open. They are not
new conditional inverse consumers.

Mathematical input: `d6e9cc01bddc3afba2d7fe79141f37140ecddc82`;
integration base: `5fec3d0a8cb0d5120d96959a093f19c6db8d6892`.
The target remains all four polynomial identities in `docs/target.md`.

## 2. Every constant linear Lagrangian polarization is obstructed

Let `F=(P,Q)` have determinant one and `j_F=4`. Write source coordinates as
the column `z=(x,y)` and independent target coordinates as `w=(r,s)`. Equip
the ambient four-space with

    omega = dx wedge dy - dr wedge ds.

The graph `w=F(z)` is Lagrangian, since its pullback of omega is zero.

A constant linear choice of two base coordinates has the form

    q = A z + B w,                  A,B in M_2(C).

For these to be the base coordinates of linear canonical coordinates, their
Poisson bracket must vanish. Directly taking the bracket in the two separate
coordinate planes gives the necessary identity

    det A = det B.                                      (1)

Translations have no effect on this condition or on any following derivative.

**Proposition.** Under (1), the graph projection

    z |-> q(z)=A z+B F(z)

cannot have nonzero constant Jacobian determinant when `j_F=4`.

**Proof.** For any two-by-two matrix M,

    det(A+B M)
      = det A + det B det M + tr(adj(A) B M).             (2)

This follows by expanding the determinant into its terms using zero, one,
or two entries of `BM`; the one-entry terms are
`tr(adj(A)BM)`. Put `M=JF(z)`, whose determinant is one. If the left side
of (2) is constant, subtract its value at zero. The resulting identity is

    tr(adj(A) B (JF(z)-JF(0)))=0 for every z.

The varying matrices span all of `M_2(C)`. The trace pairing on that space
is nondegenerate, so

    adj(A) B=0.                                        (3)

If A is invertible, (3) gives B=0. Equation (1) then contradicts the
invertibility of A.

If A has rank one, `ker adj(A)=im A` is a one-dimensional space.
Equation (3) says `im B` lies in that same space. Consequently
`im(A+BM)` lies in `im A` for every M, and its determinant is zero.

If A=0, equation (1) gives `det B=0`, so `det(A+BM)=0` again. These cases
exhaust A and contradict a nonzero constant determinant. QED.

**Corollary.** No constant linear canonical coordinate change on the ambient
symplectic four-space turns the whole graph of F into the graph of the
differential of a polynomial in its two base coordinates.

Indeed, in a global polynomial generating-function representation the graph
is parametrized by `q |-> (q,dT(q))` in canonical coordinates. Returning by
the inverse constant coordinate change yields a polynomial inverse to its
projection to q. A polynomial automorphism has nonzero constant Jacobian:
the chain rule makes its determinant a unit of `C[x,y]`. The proposition
forbids that determinant here.

This conclusion is about a global generating-function graph. Local analytic
generating functions, implicit equations, and generating families with extra
variables are not asserted to be impossible. None of those weaker objects
supplies polynomial inversion without a further elimination or descent proof.

It also does not assert that F is noninvertible. Full varying Jacobian span
already occurs for the banked polynomial automorphism in the transfer paper.
The proposition concerns a restrictive representation of its symplectic graph.

## 3. Direct mixed-coordinate calculation exposes the descent requirement

The simplest choice of mixed base coordinates is `(x,Q)`. A polynomial
primitive G in the original source coordinates always exists with

    dG = y dx + P dQ,                                  (4)

because

    d(y dx + P dQ) = -dx wedge dy + dP wedge dQ = 0.

Polynomial exactness here can be proved without any global theorem: integrate
the dx coefficient with respect to x; closedness says that the difference
between its y derivative and the dy coefficient depends only on y, which can
then be integrated and subtracted. Characteristic zero permits these
polynomial integrations.

Suppose `Q_y` is not the zero polynomial and G descends as `G=T(x,Q)` with
polynomial T. Comparing dy coefficients in (4) gives

    T_Q(x,Q) Q_y = P Q_y,

so `T_Q(x,Q)=P`. Comparison of dx coefficients then gives

    T_x(x,Q)=y.

Differentiate the last identity with respect to y:

    T_xQ(x,Q) Q_y=1.                                   (5)

Both factors are polynomials, so `Q_y` must be a nonzero constant. Conversely,
if `Q_y=a` is a nonzero constant, then `Q=a y+b(x)` and the substitution
`y=(Q-b(x))/a` makes every polynomial G descend to `C[x,Q]`.

Thus, whenever this projection is generically nonsingular, polynomial descent
of the universally available primitive is equivalent to the elementary
condition `Q=a y+b(x)`. It is not a consequence of exactness. If `Q_y=0`,
the mixed projection is singular and cannot be a generating-function chart;
the cancellation of `Q_y` used above is deliberately not applied.

The proposition in Section 2 simultaneously treats every constant canonical
polarization, including ones mixing both source coordinates with both target
coordinates. It does not require guessing which mixed coordinate to try.


## 1. An actual global affine surface with the positive canonical boundary

Fix any integer d>=2. On W=P1_t times P1_y, let S_d be the graph of the
morphism t -> t^d and let Ebar be the fiber t=infinity. Put

    X_d = W minus S_d,
    E = Ebar minus S_d,
    U = X_d minus E.

These are explicit algebraic varieties, not prescribed intersection data.
The graph is a smooth section of the first projection. Its divisor has
bidegree (d,1). The Segre-Veronese embedding associated with O(d,1) realizes
it as a hyperplane section. Consequently X_d is closed in the affine
complement of that hyperplane and is affine. It is smooth because W is.

For finite t, set

    z = 1/(y-t^d).

The value z=0 denotes y=infinity. The inverse is the everywhere defined
projective-coordinate formula y=[z : t^d*z+1], where the entries are the
homogeneous denominator and numerator. Thus

    U = Spec C[t,z] = A2,
    E = A1_y.

In particular this control has an actual original A2 open, unlike the local
quotient covers that fail that premise. It does not carry a claimed finite
Keller morphism to the target A2.

There is a second polynomial chart over finite s=1/t. Write

    xi = 1/(1/y-s^d).

At s=0 this is the coordinate y on E. On the overlap,

    z = -s^(2d)*xi-s^d.                                  (A1)

Both base charts therefore give affine planes; the displayed transition
constructs their actual gluing. The projection X_d -> P1 is an affine-line
bundle, and E is one of its fibers.

The full boundary of the ORIGINAL U inside W is Ebar union S_d. The section
and fiber meet transversely once. In that order, its intersection matrix is

    M = [[0,1],[1,2d]],       det M=-1.                   (A2)

This is already an SNC rational tree. No exceptional component or unresolved
tangency is hidden in (A2). The original-plane unimodular lattice condition
therefore holds on an actual smooth completion.

## 2. The canonical form is effective and globally exact

The original volume form on U is omega=dt wedge dz. Differentiating (A1)
gives, throughout the second chart,

    omega = s^(2d-2) ds wedge dxi.                       (A3)

Hence on the affine surface

    div_(X_d)(omega) = (2d-2) E.                         (A4)

On the complete W, the pole along the graph has order two, so the complete
divisor is

    div_W(omega) = (2d-2) Ebar - 2 S_d.                  (A5)

The canonical coefficient vector kappa=(2d-2,-2) satisfies exactly

    M*kappa = (-2,-2d-2),

the two adjunction rows -2-B_i^2. Thus the positive affine canonical
coefficient coexists with the whole canonical lattice equation.

Even global algebraic exactness does not exclude this example. The primitive
alpha=-z dt, initially defined on U, becomes

    alpha = -s^(2d-2)*xi ds - s^(d-2) ds.                (A6)

Both terms are regular on the infinity chart for EVERY d>=2. Therefore
alpha is a global regular one-form on X_d and

    d alpha = omega.                                    (A7)

The frequently available exactness of dP wedge dQ is consequently insufficient
as an extra condition on the canonical form. The calculation is sensitive to
the exponent: for d=1 the second term in (A6) is -ds/s, so this particular
extension fails. The positive-canonical range d>=2 avoids that pole.

Also z is a global regular function on X_d and ord_E(z)=d, directly from
(A1). It remains one of the polynomial coordinates of the actual open U.
Thus a source coordinate regular on the global surface, a vertical missing
divisor for that coordinate, positive canonical boundary, and exactness of
the canonical form all coexist. The finite target map below also makes z
integral over a polynomial target ring.

For completeness, the divisor class group is freely generated by E. Every
class restricts trivially to U because C[t,z] is factorial. A relation mE
would be the divisor of a rational function whose restriction is an
invertible regular function on U; it must be a nonzero constant, forcing m=0.
Since X_d is smooth, this is also its Picard group. The canonical class in
(A4) is therefore nonzero for d>=2 despite the exactness in (A7).

### A finite free map on the same surface

For every d>=2, define the global function

    w=t^(2d)z+t^d.

On the second chart (A1), w=-xi. Thus phi_d=(z,w) is defined on the
entire X_d. This same surface is the hypersurface

    z T^(2d)+T^d S^d-w S^(2d)=0

in P1_[T:S] times A2_(z,w). On S!=0 the equation solves for w and gives
the original chart C[t,z]; on T!=0 it solves for z and gives C[s,w],
with exactly transition (A1). The middle coefficient is 1, so every fiber
is a nonzero binary form of degree 2d. Projection is proper with finite
fibers, hence finite by [Stacks 02LS](https://stacks.math.columbia.edu/tag/02LS).

Set R_d=C[z,w]. The hypersurface sequence on P1 over R_d is

    0 -> O(-2d) -> O -> O_(X_d) -> 0.

Projective-line cohomology gives H^0(O)=R_d, H^1(O)=0,
H^0(O(-2d))=0, and H^1(O(-2d))=R_d^(2d-1); see
[Stacks, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS).
Thus 0 -> R_d -> Gamma(X_d,O) -> R_d^(2d-1) -> 0 splits as modules.
The map is finite free of degree 2d. The two smooth charts make X_d
normal, so its ring is the full integral closure of R_d in C(t,z).
Indeed any element of that field integral over R_d is integral over this
normal ring and belongs to it.

The restriction to the original plane has Jacobian

    J_(t,z)(z,w)=-d t^(d-1)(2t^d z+1).

Both t=0 and 2t^d z+1=0 are critical curves in U. In the second chart,
z=s^(2d)w-s^d gives

    dz wedge dw=d s^(d-1)(2s^d w-1) ds wedge dw.

The added boundary has index d and residue degree one over z=0; it does
not carry all the ramification. Consequently full finite freeness,
normality, the original open plane, positive canonical boundary, global
exactness, and one integral source coordinate coexist on this example.
The remaining missing hypothesis is that the particular finite map has
constant nonzero Jacobian on U. This construction does not have it.

These formulas are author derivations, with independent review pending.
The two cited primary Stacks statements and their hypotheses were checked
on 9 September 2026. This strengthens the control without asserting a
Keller counterexample or a classification of finite maps on X_d.


## 4. The exact scalar obstruction to a pure-sheet winding character

Return now to the SAME actual normalization of an original Keller map:
R=C[P,Q], A the normalization in L=C(x,y), X=Spec A, and U=Spec S=A2.
Choose an integral primitive element h in A, with monic minimal polynomial
f(T) in R[T], and set

    B=R[h],        delta_h=f'(h) in A subset S.

Such h exists: first choose a primitive element of the finite separable field
extension and multiply it by a suitable nonzero element of R to make it
integral. Its minimal polynomial is in R[T] because R is integrally closed.
The subalgebra B is finite free of rank mu over R.

Identify trace-duals as fractional modules in L. There is the exact identity

    delta_h * A^vee = (B:A),                            (P1)

where (B:A)={b in B : b*A subset B} is the conductor of this primitive
presentation. Here the conductor concerns B inside A, not the target curve
conductor appearing in CC.

An elementary proof keeps the distinction visible. Lagrange interpolation
for the distinct roots of f over a splitting field shows that
Tr(h^j/f'(h)) is zero for 0<=j<mu-1 and one for j=mu-1. The remaining entries
of the monomial-basis pairing give an antitriangular matrix with unit
antidiagonal. Therefore B^vee=delta_h^(-1)*B. If z belongs to A^vee, then
za belongs to B^vee for every a in A, since aB is contained in A. Hence
(delta_h*z)A is contained in B. Conversely, if bA is contained in B, then
(b/delta_h)A is contained in B^vee and its trace lies in R. This proves (P1).

At a height-one prime of A, let c_h be the conductor exponent of (B:A).
The trace-dual has valuation -(e-1): in characteristic zero the residue
extension is separable, and after an unramified base change the transverse
DVR calculation is t=u^e, whose trace-dual is generated by u^(1-e), up to a
unit. Taking valuations in (P1) gives

    ord_q(delta_h) = (e_q-1)+c_h(q).                    (P2)

Thus, as Weil divisors on the actual X,

    div_X(delta_h) = R_pi + C_h,                        (P3)

where C_h is the effective divisor of the presentation conductor. Every
retained prime in U has e_q=1. Consequently

    div_U(delta_h) = C_h restricted to U.               (P4)

If pi has any ramified boundary prime, delta_h has a positive boundary
valuation and cannot be a nonzero constant. But delta_h belongs to the
polynomial ring S. It must therefore have a nonempty zero divisor in U.
Equation (P4) proves the universal consequence

    EVERY integral primitive presentation has conductor meeting U
    whenever the actual normalization has ramification.             (P5)

This is an exact obstruction to removing artificial sheet collisions by a
choice of integral primitive element. It is not an assertion that A itself
is nonnormal, nor does it introduce a new branch divisor of pi.

## 5. The extra meridians killed at an artificial collision

Over a target neighborhood where pi is unramified and its sheets are
separated, delta_h on one sheet is the product of the differences between
its h-value and those of the other sheets. Distinct sheets can have equal
h-values even though pi is etale there. This explains the conductor zeros
in (P4) as actual collisions in the chosen scalar presentation.

The exact local two-sheet example is

    f(T)=T^2-v^2,
    A_loc = O_base times O_base,
    h=(v,-v),          delta_h=(2v,-2v).

Both normalization sheets map isomorphically to the base. The scalar
presentation identifies them at v=0, and the conductor exponent is one on
each sheet. A meridian around v=0 on either sheet has winding number one
for delta_h. This meridian contracts when that unramified sheet is filled.
The example models an analytic neighborhood of separated sheets; it does
not assert a disconnected global Keller normalization.

Therefore the standard pure-sheet winding construction first lives over the
complement of the discriminant of f, which includes these artificial
collision values. Descending to the complement of the ACTUAL nonproper set,
or filling all retained divisors to recover U, kills meridians on which this
winding can be nonzero. The character need not descend through those
relations. Statement (P5) says that an integral primitive element cannot
remove all of this problem in a hypothetical nontrivial Keller example.

A complete exclusion by a winding invariant would require a construction
that cancels all presentation-conductor contributions while retaining a
nonzero boundary winding and respecting the actual infinity relations. No
such construction follows from (P1). The quotient A^vee is a fractional
module, not a canonical scalar function with that divisor. The class-group
identity [C_h]=-[R_pi] makes that distinction concrete.


## Remaining producer and provenance

For the inverse route, a successful nonlinear transformation must supply its
polynomial inverse and a terminating construction. Constant canonical graph
polarizations are excluded by the proposition above in the full `j_F=4`
sector. Exactness of a primitive alone supplies no polynomial descent.

For the boundary route, the missing premise is the actual finite morphism
`X -> A2` restricting to the original Keller map. The displayed `X_d`
has a finite free plane map, but that map has the displayed critical curves
in U. Original-plane topology, positive canonical boundary, global exactness,
and finiteness alone cannot replace the coupled constant-Jacobian premise.

The matrix identities, two explicit surface charts, canonical calculation,
and primitive are independently derived here; no external proof prose or
implementation is copied. The project source for `j_F=4`, its occurrence for
an actual automorphism, and the H6 transfer limit is
[the exact transfer note](https://github.com/itpplasma/jc2/blob/d6e9cc01bddc3afba2d7fe79141f37140ecddc82/docs/hc4-dc2-frontier-transfer.md),
Sections 2–4. Its hypothesis is the full varying Jacobian coefficient span;
the proposition above uses that literal span through the trace pairing.
The surface argument uses the explicit Segre–Veronese embedding of
`P1 × P1` by `O(d,1)` to establish affineness, then the written charts for
every differential and divisor calculation. No classification theorem or
historical priority claim is needed.

The controller also consulted Dubouloz–Kishimoto,
[*Families of affine ruled surfaces: existence of cylinders*](https://doi.org/10.1017/nmj.2016.22),
§1.1 (publisher text accessed 9 September 2026), for the smooth-affine,
algebraically closed characteristic-zero negative-log-Kodaira/A1-ruled
interface. That theorem is not used in either proof above and is not imported
for a possibly singular normalization. No A1-fibration or canonical-torsion
conclusion is silently assumed.
