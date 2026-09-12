# Exact semigroup obstruction to a degree-only boundary inequality

12 September 2026. DISCOVER boundary lane. This is a scoped obstruction to
the semigroup/conductor/ramification route, not a Keller map and not a
counterexample to JC2. The original unrestricted JC2 target remains OPEN.

## 1. Frozen question

The same-normalization residue identity at an infinity contact is

    k_Z+(D-3)a_Z-b_Z=N_j-2,
    N_j=f_j(c_i-1)+1.

If the lifted boundary vector field were regular at infinity, the existing
lower bound would leave the equality case

    N_j=2,  f_j=1,  c_i=2.                         (SC1)

The question here is whether numerical semigroups, conductor lengths,
ramification indices, and the fixed transition degree can exclude (SC1), or
force a strict inequality for the infinity contact.

## 2. The surviving nodal equality model

Consider the polynomial parametrization

    r=t^2-t,
    s=2t^3-3t^2+t=(2t-1)t(t-1).

Elimination gives the irreducible affine cubic

    s^2-r^2-4r^3=0.                              (SC2)

The two parameters t=0 and t=1 map to (0,0). Their tangent vectors are
(-1,1) and (1,1), so (0,0) is an ordinary node. The normalization ring is

    A=C[r,s]=C[h,th]=C+hC[t],
    h=t(t-1).                                    (SC3)

For the last equality, use t^2=t+h to reduce every polynomial in t to
a(h)t+b(h). The conductor in C[t] is exactly

    conductor(A,C[t])=hC[t].                     (SC4)

Indeed, hC[t] is contained in A and is an ideal of C[t]. Conversely, if
gC[t] is contained in A, then g and tg have equal values at t=0 and t=1;
these two conditions force g(0)=g(1)=0, hence h divides g. Therefore

    delta(C)=dim_C C[t]/A=1,
    c=deg h=2,
    f=1,
    N=f(c-1)+1=2.                                (SC5)

The normalized logarithmic differential and vector field have no infinity
zero or pole in this equality case:

    dt/h = -dz/(1-z),
    h partial_t = -(1-z) partial_z,
    z=t^{-1}.                                    (SC6)

Thus the nodal model realizes exactly the residual N=2 contact budget. It
has one projective place at infinity: the homogenization of (SC2) is

    s^2z-r^2z-4r^3=0,

and its point at infinity is [0:1:0], which is smooth because the z-partial
derivative is nonzero there.

The adjunction/genus calculation is equally sharp. A plane cubic has
arithmetic genus one, while the node contributes delta=1 in the affine
chart. Hence the projective singularity contribution at infinity is zero.
There is no hidden infinity delta available to pay for the equality. The
same calculation applies to the cusp below: its affine delta is also one
and its unique point at infinity is smooth.

## 3. Same numerical data, unibranch cusp

The cusp parametrization

    r=t^2,
    s=t^3

has ring C[t^2,t^3], numerical semigroup

    Gamma=<2,3>={0,2,3,4,...},

with gap set {1}, delta=1, conductor c=2, f=1, and N=2. Its projective
closure is also a cubic with one smooth place at infinity. Hence conductor
degree, affine delta, projective degree, one-place behavior at infinity, and
the equality value N do not distinguish the nodal model from the cusp.

More generally, for coprime integers 2<=a<b, the monomial model

    r=t^a,
    s=t^b

has

    Gamma=<a,b>,
    c=(a-1)(b-1),
    delta=c/2,
    N=c  (for f=1).                            (SC7)

The conductor assertion follows from the elementary Apéry count: the gaps
are the integers omitted below the Frobenius number ab-a-b, and their number
is (a-1)(b-1)/2. The conductor ideal is t^cC[t]. For the consecutive family
b=a+1, the projective closure has one smooth place at infinity and
c=a(a-1), so c=2 is the first member, not an artifact of a low-order
truncation.

For the consecutive higher models b=a+1, the projective degree is b and

    p_a=(b-1)(b-2)/2=a(a-1)/2=delta_aff.

Thus their unique point at infinity is smooth as well. The entire family
shows that the genus formula merely transfers affine conductor length into
the arithmetic genus; it supplies no strict contact inequality.

## 4. Ramification does not repair the numerical separation

For every coprime pair (a,b) and every e>=2, the finite polynomial map

    R=t^a+u^e,
    S=t^b+u^e                              (SC8)

has the cusp (t^a,t^b) as the image of u=0. Since S-R=t^b-t^a is monic in
t, t is integral over C[R,S], and then u is integral from u^e=R-t^a; the
map is finite. Its Jacobian is

    e u^(e-1)(b t^(b-1)-a t^(a-1)),

so u=0 has generic divisorial ramification index e. This is an exact finite
map control, deliberately not a Keller map: its Jacobian is not constant.

For a normalization map of degree f, Riemann--Hurwitz gives total
ramification 2f-2 on the completed P1. The finite contribution is f-1 for a
polynomial map A1->A1, leaving f-1 at infinity. Therefore the equality
N=f(c-1)+1=2 forces f=1 and c=2, but Riemann--Hurwitz adds no contradiction
once those values hold.

The nodal parametrization admits the analogous finite controls

    R=h(t)+u^e,
    S=(2t-1)h(t)+u^e.                          (SC9)

Here S-R=2t(t-1)^2 is monic up to a nonzero scalar, so the map is finite,
and its Jacobian has the generic factor e u^(e-1). Thus arbitrary transverse
ramification can coexist with the same nodal conductor/contact data in finite
normal models. The constant-Jacobian hypothesis is not encoded by these
numerical invariants and must enter any genuine fixed-Keller inequality.

The nodal control can be made transverse-primitive, so this conclusion is not
an artifact of an accidental tangency of the chosen (u^e)-direction. Put

    R=h(t)-2u^e,
    S=(2t-1)h(t)+(3-6t)u^e.                   (SC9')

The Bezout identity

    -2((2t-1)h'(t))-(3-6t)h'(t)=1

gives the exact Jacobian

    J=e u^(e-1)(1+12u^e).                       (SC9'')

Also

    2t^3-3t^2+t+(3-6t)R+2S=0,

so t is integral over C[R,S], and u is integral from the first equation;
the map is finite. Along u=0 its image is the same nodal cubic, its generic
ramification index is e, and there is no additional critical divisor through
the boundary. The factor (1+12u^e) is the explicit non-Keller defect.
Consequently even the cleanest local ramification profile does not produce a
Keller-specific inequality.

## 5. Exact two-ended contact family

For arbitrary positive integers r,s put D=r+s and glue

    A_0=C[x,U]/(U(U-x^r)),
    A_inf=C[y,V]/(V(V-y^s)),

on xy=1 by y=x^{-1}, V=y^D U. The equations agree on the overlap because
D-r=s. The normalization is the disjoint union of the two sections U=0 and
U=x^r (equivalently V=0 and V=y^s), each isomorphic to the base P1. The
two sections have local contact rings

    B_k={(a,b) in C[[q]]^2 : a-b in q^k C[[q]]}.       (SC10)

Their normalization conductor is

    q^k C[[q]] direct-sum q^k C[[q]],

and

    delta(B_k)=length(B_k^normal/B_k)=k,
    intersection multiplicity of the two branches=k.     (SC11)

At zero k=r; at infinity k=s. Projection to the base is the identity on
both components, so f=1 and ramification index e=1 throughout. Nevertheless

    contact_at_zero + contact_at_infinity=r+s=D.       (SC12)

All positive splittings of a fixed D occur. The equality survives every
blowup: the new exceptional coefficient is the old contact coefficient, so
the operation merely redistributes the same total. This proves a precise
negative statement: fixed transition degree plus local semigroup/conductor
and ramification data cannot determine, or strictly bound, the two contact
lengths separately.

## 6. Route verdict

The semigroup/conductor/ramification route cannot by itself produce the
missing strict fixed-Keller inequality. The obstruction is exact:

* a nodal cubic and a cuspidal cubic have the same c=2,N=2, projective
  degree and one-place infinity data;
* higher numerical semigroups realize unbounded conductor degrees;
* transverse ramification can be added in finite normal controls; and
* for fixed D, the two-ended contact family realizes every positive split
  r+s=D.

This does not rule out an inequality using the full fixed Keller equations,
the source A2 open, global monodromy, or a protected same-map operation. It
does rule out promoting canonical degree, local semigroup symmetry,
conductor length, ramification index, and blowup bookkeeping into that
inequality without a new fixed-map input. The exact remaining blocker is a
Keller-specific relation coupling the determinant-one equation to the
global normalization and the two contact branches.

All models in this note are controls only; none is asserted to be a plane
Keller map.
