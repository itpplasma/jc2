# Produce the marked corner at coprime infinity from the actual source

21 September 2026. Independent T123 AUTHOR-PROOF, pending fresh source review.
This supplies packet 04's corner premise for one precise geometric class,
not for every special/nonprimitive infinity link. It uses the actual source,
not a reverse reconstruction from numerical data.

## 1. Exact scope and conclusion

Suppose F=(P,Q):A2->A2 is an actual hypothetical Keller map with chi(A2)=1.
Assume its COMPLETE nonproper divisor D is irreducible and has primitive
polynomial normalization (P_D(t),Q_D(t)) with

    2<=p=deg P_D<q=deg Q_D, gcd(p,q)=1.

There is no assumption on its finite singularity types or number. In a
relatively minimal plane-source resolution as in packet 02, let M be any
finite missing prime, and let e be its normal ramification index.

Then the source-end and retained-deck interfaces specified below give:

1. The normalized map M->D has degree one.
2. At M's unique infinity intersection there are compatible analytic
   source coordinates (u,w), with M={w=0}, infinity={u=0}, for which

       Q=u^-q,
       P=u^-p [A_0(u)+u^k w^e], A_0(0)!=0.              (1)

3. A genuinely marked regular fibre of the actual whole torus-knot
   exterior is the loop consisting of one negative u-turn at constant
   eta=P*u^p-A_0(u). Its lifted word is h=(k/e)h_0-d;
   e divides k. The integer k is positive in this minimal-source model.

Consequently the actual cap slope satisfies packet 04's canonical identity

    e*a=alpha*(p+q)-1, lambda=a*h_0-alpha*h, a>0.         (2)

If the lifted whole exterior already has two exceptional fibres, T3
forces a=1 for every missing cap, hence

    e=alpha*(p+q)-1,
    the finite tail has zero or one component.           (3)

These are necessary source constraints, not a contradiction in all cases.
The new part relative to packet 04 is a source construction of (1) and
its fibre marking within the displayed coprime class.

## 2. Actual target torus coordinates, without a guessed longitude

Near infinity of the normalization choose the analytic parameter
u=Q_D(t)^(-1/q), with a fixed branch making u a local coordinate. Its
existence follows from the nonzero leading coefficient of Q_D; its inverse
is convergent near infinity. Then

    Q_D=u^-q, P_D=u^-p A_0(u), A_0(0)!=0.

For small nonzero u and small eta define the target tube

    Psi(u,eta)=(u^-p[A_0(u)+eta],u^-q).                 (4)

It is injective on a sufficiently thin annular tube. Indeed equality of
Q gives u_2=zeta*u_1 with zeta^q=1. For zeta!=1 the two possible leading
P-values differ by A_0(0)(1-zeta^-p), which is nonzero because p,q are
coprime. Let delta be the minimum of their absolute values. Shrink the
u-radius until |A_0(u)-A_0(0)|<delta/8 and take |eta|<delta/8.
The two error terms cannot cancel a leading difference of size delta.
Equality is then impossible. For zeta=1, P identifies eta. The complex
Jacobian of (4) is nonzero off u=0.

The following choice of large sphere makes the marking literal, rather
than applying an untracked radial projection to (4). In the target use a
positive degree-two homogeneous function, smooth outside the origin,
which equals |Q|^2 in a cone around [0:1:0] and equals |P|^2+|Q|^2
outside a slightly larger cone. Modify it inside a compact ball if a
globally smooth proper exhaustion is wanted; the large levels are unchanged.
For example, on Q!=0 use

    r(P,Q)=|Q|^2+chi(|P/Q|^2)|P|^2,

where chi=0 near zero and chi=1 away from zero; extend by the latter
expression where Q=0 away from the origin. The homogeneous model has
smooth star-shaped S3 levels, since its radial derivative is 2r>0.
The compact modification preserves all sufficiently large such levels. For sufficiently
small |u|=epsilon, all of (4)'s chosen tube lies in the chi=0 region
because p<q. Thus it is literally a solid-torus neighborhood on the
level r=epsilon^(-2q).

This is an actual large source-end cross-section choice. The usual
Euclidean cross-section and this one are isotopic through large levels
transverse to D: on its normalization the leading term |u|^(-2q) makes
the radial derivative nonzero uniformly for the interpolating exhaustions.
The flow can be made tangent to D and extended to its neighborhood, as in
the reviewed radial-end argument C/74--83. No change of the missing
attachment is made; the collar and its boundary markings are transported.

Replace A_0(u) continuously by its constant term. The same finite root-
separation bound keeps the tubes (4) embedded throughout. Their compact
smooth isotopy in the fixed star-shaped S3 extends to an ambient isotopy:
extend the velocity field from the tube to a collar, multiply by a cutoff,
and integrate on the compact sphere. At the constant endpoint the knot is
the (p,q) torus knot. The standard weighted circle action

    (P,Q) -> (exp(i*p*theta)P,exp(i*q*theta)Q)

preserves the chosen homogeneous level and is, in (4), precisely
u->exp(-i*theta)u with eta constant. Transport its Seifert fibration back
by the tube isotopy. This proves that the indicated loop is a regular
fibre of the ACTUAL whole exterior and travels once longitudinally along
D's normalization end. Its orientation and section are now specified.

## 3. T2 forces trivial fibre monodromy and residue degree one

The whole exterior E is Seifert. Its actual inclusion surjects onto
G=pi_1(A2\D), by C/74--83 at the actual-inclusion scope. A regular fibre
h is central in pi_1(E), hence its image is central in G. It lies on the
actual peripheral torus of D, so preserves the actual retained subset R.
Thus rho(h) belongs to the retained-label-preserving deck group.

Here is the required Euler argument, not an assumption that the cover is
Galois. The centralizer of a transitive finite sheet action acts freely
on sheets: fixing one sheet would fix its whole orbit. A deck subgroup
preserving R preserves every transported retained set and every local
fixed-sheet source count. Its order divides each term of the exact
stratified source-Euler formula, hence divides chi(X)=1. It is trivial.
Therefore rho(h)=1. This is the retained-deck theorem from T123/04.

On a connected lifted peripheral torus, let e be the meridian cycle
length and f the number of meridian cycles. The longitudinal action
on their orbit set is a transitive f-cycle. The regular fibre in (4)
has longitudinal winding -1. Since rho(h)=1, f divides 1, so f=1.

In the minimal actual source resolution M is rational and attaches to
the connected infinity subtree at exactly one point (packet 02's
source-boundary premise). Its affine normalization and that of D are
A1. The finite normalized curve map has global degree equal to this
unique end's longitudinal degree, hence is degree one. This does not
assert that an arbitrary branch-cover passport has such a source or
that Chau's m' can be set to one by a residue-degree calculation.

## 4. Construct the source coordinates and normal form

At the crossing of M and its infinity neighbor E_0, start with local
SNC coordinates u_0,w, with E_0={u_0=0}, M={w=0}. The target image is
[0:1:0]. In the projective target the numerator of Q is therefore a unit
at this point, while the pullback of its line at infinity is a power of
u_0 times a unit. Because the normalized map on M has degree one, the
pole order is exactly q. Thus Q=u_0^-q U with U a holomorphic unit.
Replace u_0 by u=u_0 U^(-1/q), taking a local analytic root. This is an
invertible coordinate change preserving both boundary axes and makes
Q=u^-q. Choose its branch to agree on M with Section 2's u-coordinate.
The restriction of P to M is then u^-p A_0(u) with A_0(0)!=0.

The pulled-back form dP wedge dQ equals the nonzero constant Keller
Jacobian times dx wedge dy on the source. On S its divisor is therefore
supported on the source boundary only. In this two-axis chart it has
exactly the form

    u^A w^(e-1) V(u,w) du wedge dw,

with integer A and holomorphic unit V. The w-order e-1 is the generic
normal ramification order along M. After the two boundary powers are
removed, an additional zero of V would give an additional divisor of
the form off the boundary; thus V really is a unit, not only a function
nonzero at generic boundary points.

Since Q=u^-q,

    P_w=(1/q)u^(A+q+1)w^(e-1)V(u,w).

Integrate in w, subtracting P(u,0). The result is

    P-P(u,0)=u^(A+q+1) w^e V_1(u,w),

where V_1 is a holomorphic unit. Absorb its analytic eth root into w.
This gives (1) with the integer k=A+p+q+1. The analytic root changes
preserve the oriented torus lattice: a holomorphic unit on a small
polydisc has a logarithm and introduces no extra winding.

At constant eta, the equation eta=u^k w^e makes one negative u-turn
lift to k/e positive w-turns. The lifted loop stays in the corner by
choosing the target tube thin enough for the fixed large cross-section.
Because rho(h)=1, it closes after that one turn. Hence e|k and
h=(k/e)h_0-d, with the literal basis of packet 04.

## 5. Positivity and the exact source consumer

For completeness k>=0 is not imposed by hand. M is an exceptional curve
on a blowup of P2_source: the strict source line at infinity cannot be
type 3, since a polynomial map sends its generic point to target infinity.
Consequently its self-intersection is -b_0 with b_0>=1. The minimal type-4
tail has b_i>=2, so its continuants satisfy alpha>beta>=0 and
c=b_0 alpha-beta>0. Packet 04's adjunction calculation, which is valid
for any integer k, gives

    alpha*(k-p-q)=c*e-1>=0.

Thus k>=p+q>0. All the marked corner premises used in packet 04 have
now been produced at this coprime actual-source scope. Its primitive
slope, regular-tail restriction and simultaneous Seifert filling test
can be applied with the actual collars, not arbitrary replacement slopes.

This argument does not show that the resulting filling determinant fails,
that the source Euler budget is impossible, or that no degree-mu>1
record survives. These are still necessary conditions for a hypothetical
source. The explicit local consistent corner of packet 04 is retained.

## Review and non-claims

New load-bearing review points are the actual tube/exterior isotopy,
its longitudinal marking, the source-residue-to-pole-order step, the
monomial volume-form divisor, and the relative cap identification from
packet 02. This author derivation is not a fresh review of those packets.
Classical inputs are the standard torus-knot Seifert action, smooth
isotopy extension (with the vector-field construction above), the
retained-deck Euler argument, the actual exterior-surjectivity theorem,
and Borisov's minimal finite-arm statement at packet 02's cited scope.

The coprime condition is essential to the explicit root-separation proof.
For m'>1 or several characteristic pairs, the target may be a multi-piece
exterior, its fibre need not be central globally, and this proof does not
apply without a new adapter. Likewise a component of a reducible divisor
is not the complete D in Section 1. No finite test of (1) substitutes for
those quantifiers. No universal JC2 closure or novelty priority is claimed.
