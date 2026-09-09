# Integrality from an invariant inverse derivative

Author derivations, 9 September 2026; independently reviewed by Sol low.
The complete frozen packet has SHA-256
`f8e1d352e8bdefeedb04db0853e91024fc09bded792bb4d156bba2f8a668ecfe`.
Review checked both arguments and the distinction between integrality and
polynomial descent. These are direct algebraic derivations; no external
proof text or code is used. The setup comes from the project S9 screen.

 General setup: P,Q in C[t,z], J=P_t Q_z-P_z Q_t nonzero, a=P_z/J and b=Q_z/J polynomial, and C(t,P,Q)=C(t,z). Neither candidate requires unit coefficient ideal.

## A. Degree in z at most two

The degree-at-most-one case is the known ruled case. For genuinely quadratic degree, gcd(P_z,Q_z)=1 in C(t)[z]: otherwise both derivatives, which have degree at most one, are multiples of one linear polynomial, so P,Q are affine functions over C(t) of the same quadratic W. Then C(t,P,Q) is contained in C(t,W), contradicting primitiveness. Since J divides both derivatives, J belongs to C[t].

Write P=Az^2+Bz+C, Q=Dz^2+Ez+F, with coefficients in C[t]. The z^3 coefficient of J is 2(A'D-AD'), hence A,D are constant-proportional. A constant invertible target-linear change gives A nonzero and D=0; this preserves global polynomiality of inverse derivatives. Necessarily E is nonzero: otherwise J=-(2Az+B)F' is either zero or has positive z-degree. The z^2 and z coefficients yield

 EA'-2AE'=0,
 EB'-BE'-2AF'=0.

Therefore A=cE^2 with c in C*, and (B/E)'=2cF', so B/E=2cF+k with k in C. Consequently

 P=cQ^2+kQ+L(t),  L=C-cF^2-kF in C[t].

Now J=EL', and Q_z/J=1/L' polynomial implies L' in C*. Thus t is polynomial in P,Q. Primitiveness then gives extension degree one and constant leading coefficient of the primitive minimal equation.

For completeness the degree-at-most-one calculation: P=p+uz,Q=q+vz. Since J divides u,v, J has z-degree zero. Thus u'v-uv'=0, so u=Ah,v=Bh for constants A,B not both zero and h polynomial. Set c(t)=Bp-Aq. Then J=h c'; polynomiality of u/J=A/c',v/J=B/c' implies c' nonzero constant. Thus t is affine in BP-AQ.

## B. Invariant inverse derivative

Assume additionally J(b,Q)=0, where J(V,W)=V_t W_z-V_z W_t. Put U=t-bP. Then

 J(U,Q)=Q_z-bJ-PJ(b,Q)=0.

Hence b,Q and U,Q are algebraically dependent (the characteristic-zero two-variable Jacobian criterion). Q is nonconstant because J(P,Q) is nonzero.

Elementary integrality fact: if V,Q in C[t,z] are algebraically dependent and Q nonconstant, then V is integral over C[Q]. Choose an affine source line ell on which Q is nonconstant. Restriction of A=C[V,Q] to C[ell] has prime kernel. A has dimension one, while its image has transcendence degree one because Q|ell is nonconstant; thus the kernel is zero. Writing C[ell]=C[x], the nonconstant polynomial Q|ell makes x integral over C[Q|ell] (divide its defining equation by its nonzero constant leading coefficient). Thus V|ell is integral over C[Q|ell]. Lift that monic equation through the injective restriction to obtain a monic equation for V over C[Q].

Apply this fact to b and U. Both are integral over C[Q], so t=bP+U is integral over C[P,Q]. Symmetrically J(a,P)=0 suffices, using U=t+aQ. This includes constant b or a, and after constant target-linear change any affine-linear dependence among 1,a,b. No claim is made that the general hypotheses force these conditions or that integrality implies polynomial descent.

The cubic control P=t+z^3,Q=z^2 has J=2z,a=3z/2,b=1 and primitive monic equation (r-T)^2-s^3. It passes B and shows why polynomial descent is not the general conclusion.

## Scope

These are sufficient cases only. No general GI proof or counterexample is supplied. No missing normalization valuation has been removed: polynomial descent or integrality directly gives nonnegative t valuation at every prime of the full finite normalization over the target, including every residue degree and ramification index.

## The essential source-coordinate hypothesis

Author derivation, independently reviewed by Sol low at frozen SHA-256
`bfde3aa919ee3321a1b41a5f762e49fa1a85ab0c00b1412523ef053c827afae1`.
This is not a counterexample to GI. Source coordinates are x,z. Set

 r=P=x, s=Q=z+xz^2, y=1+2xz,
 tau=3z+6xz^2+4x^2z^3=(y^3-1)/(2x).

The target map Jacobian is y, a nonzero polynomial that vanishes on y=0. Its function-field degree is two, since y^2=1+4rs and 1+4rs is not a square in C(r,s). The element tau is primitive: y=(2r tau+1)/(1+4rs), and z=(y-1)/(2r).

The primitive irreducible tau equation is

 H(T;r,s)=rT^2+T+[1-(1+4rs)^3]/(4r)
         =rT^2+T-3s-12rs^2-16r^2s^3.

Its discriminant is (1+4rs)^3, so it is irreducible. Its coefficient ideal is the unit ideal, since its linear coefficient is 1. Its leading coefficient r is nonconstant.

Both lifted target derivatives are polynomial on the entire original source plane:

 partial_r tau = z^2(y+2),
 partial_s tau = 3y.

Indeed tau_z=3y^2, tau_x=6z^2+8xz^3, while partial_r=partial_x-(z^2/y)partial_z and partial_s=(1/y)partial_z. The displayed cancellations remove the poles along the actual critical divisor y=0.

The excluded GI hypothesis is exactly that tau be an original polynomial source coordinate. It is not: tau=z(3+6xz+4x^2z^2). The quadratic 3+6u+4u^2 has two distinct nonzero complex roots, so tau=0 has three nonempty components: the line z=0 and two hyperbolas xz=c_+,xz=c_-. A polynomial coordinate has irreducible affine-line fibers.

Full normalization bookkeeping over d=r: the two places satisfy e=f=1 and y=+1 or -1. On the retained y=+1 branch, z is finite and tau is finite. On the missing y=-1 branch, z has a simple pole and tau has a simple pole. Therefore v_r(h_2)=1 equals the sum of f*max(-v(tau),0) over both places. At the missing branch partial_r tau=z^2(y+2) has pole order two, whereas partial_s tau=3y is regular. The exact derivative pole formula is satisfied. No branch or residue degree has been removed.

Thus global polynomiality of target derivatives and the unit coefficient ideal DO permit mixed retained/missing behavior for a primitive polynomial function on A^2. The remaining source-coordinate hypothesis is essential to any general GI producer. This is stronger than the earlier localized witness but is not a counterexample to the actual lemma.

The function tau is even a polynomial submersion. Indeed tau_z=3y^2,
so a critical point would have y=0 and xz=-1/2. There
 tau_x=2z^2(3+4xz)=2z^2 is nonzero. Its zero fiber is therefore smooth
but disconnected. This extension was checked separately by the same
independent reviewer. Smoothness of the function does not repair the
missing source-coordinate hypothesis either.

## All-degree exclusion when a target is a source coordinate

The following complete argument passed independent Sol-low review at
SHA-256 `9ed6e279466f2654738aa233b7e98597676aa2c30d3e30ada74162a2f3005d33`.
It uses no external classification theorem. In particular no Jung
decomposition is needed.

**Theorem.** Let S=C[r,z], let Q in S have Q_z nonzero, and let τ be a
polynomial coordinate of S. Suppose the target derivatives of τ for the
generically finite pair (r,Q) are polynomial on S. Then τ is integral
over C[r,Q]. Neither a unit coefficient ideal nor primitiveness is needed.

**Coordinate leading-coefficient fact.** If deg_z τ>0, the leading
z-coefficient of τ belongs to C*. Indeed the closed curve C={τ=0} is
isomorphic to A1. The function r|C is nonconstant: otherwise r−c belongs
to the prime ideal (τ), forcing τ to be a scalar multiple of r−c and
contradicting deg_z τ>0. Write C[C]=C[u]. The nonconstant polynomial
r(u) makes u integral over C[r], so z|C is integral over C[r]. Its monic
minimal polynomial over C(r) belongs to C[r][Z], because C[r] is
integrally closed. The irreducible equation τ(r,Z) is associated to this
monic equation over C[r][Z], by Gauss's lemma. Hence its leading
z-coefficient is a nonzero constant.

**Proof of the theorem.** The lifted target derivatives are

    D_s τ=τ_z/Q_z,
    D_r τ=τ_r−Q_r τ_z/Q_z.

Their polynomiality is equivalent to Q_z dividing τ_z in S. If
deg_z τ>0, the leading z-coefficient of τ_z is a nonzero constant. In
the product τ_z=Q_z·g, the two leading z-coefficients belong to C[r]
and multiply to that constant. Both therefore belong to C*. It follows
that Q has a nonzero constant leading z-coefficient. Dividing the
equation Q(r,Z)−s by that coefficient makes a monic equation for z over
C[r,Q]. Thus S, and in particular τ, is integral over C[r,Q].

If deg_z τ=0, then τ=f(r). Since τ is a coordinate, f has degree one:
for larger degree a generic fiber f(r)=c is a disjoint union of at least
two affine lines. Hence τ=αr+β with α nonzero, and already belongs to
C[r,Q]. This proves the theorem in every case.

The same conclusion holds whenever either target polynomial is an actual
source coordinate: take it as r and choose its polynomial coordinate
companion z. The identity expressing dτ in the span of the two target
differentials is unchanged by this source automorphism.

### The complete exclusion for the displayed control

Take targets r and Q=z+rz². If a coordinate τ has polynomial target
derivatives and τ_z is nonzero, then 1+2rz divides τ_z. This is impossible:
the leading z-coefficient 2r of that divisor would divide the constant
leading z-coefficient of τ_z. Therefore every coordinate τ with polynomial
target derivatives is αr+β.

Such a τ cannot be primitive for C(r,z)/C(r,Q). The extension has degree
two, since z satisfies rZ²+Z−Q and its discriminant 1+4rQ is not a square
in C(r,Q), whereas τ already belongs to C(r,Q). Thus this target pair
admits no coordinate primitive satisfying the derivative hypothesis.
This excludes every coordinate candidate for this pair, not only the
previously tested τ_f family. It does not assert that arbitrary smooth
polynomials satisfying the derivative hypothesis are coordinates.


For general S9, neither target need be a source coordinate. The attempted
argument that a missing t=infinity branch forces an affine zero of the
transverse normal velocity remains unproved. The generic-fiber conductor
calculation specializes the identities already banked in the conductor
notes; it supplies no new pole bound. General S9 and JC2 remain open.
