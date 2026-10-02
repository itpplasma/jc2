# Repeated components versus whole multiple pencil members

2 October 2026. Bounded exact bridge audit for B0_NEW_GLOBAL_INPUT.
Outcome: complete all-positive nonprimitive countercontrol; connected
primitive one-saddle control; exact base-point equality under all-positive
hypotheses. The primitive all-positive whole-member implication is OPEN.

## Freeze and exact quantities

HEAD: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Full tracked `git diff --binary HEAD` SHA-256, including staged changes:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
No shared state or mathematical status was edited.

Write a rational first integral H=F/G with coprime F,G in C[x,y]. Its
base set B={F=G=0} is finite. On U=C2\B it defines a morphism to P1.
For a complete member aF+bG=product C_i^(m_i), the whole-member
multiplicity is gcd_i(m_i), retaining EVERY irreducible component.
A repeated component only says some m_i>1. The saturation divisor is

    d=gcd(G F_y-F G_y, F G_x-G F_x).

Neither d nor an individual m_i determines the whole-member gcd.
Generic connectedness is a separate requirement: replacing H by a
primitive first integral in its Stein factorization changes members and
multiplicities, and must be recorded.

## 1. All field hypotheses do not force whole members for a chosen H

For arbitrary positive coprime 1<r<s, on the complete source C2 take

    E=r x partial_x+s y partial_y,
    tau=y^r/x^s,
    H=phi(tau), phi(T)=T^2(T-1),
    F=y^(2r)(y^r-x^s), G=x^(3s).

This E is polynomial, has constant divergence r+s, is rationally
integrable, and has precisely one zero, nondegenerate of type r,s.
It is complete. No vector-field hypothesis is dropped.

The COMPLETE zero member is

    F=y^(2r)(y^r-x^s).

The cusp factor is irreducible by gcd(r,s)=1. Its multiplicity is 1,
whereas the y component has multiplicity 2r. Thus the whole-member gcd
is 1 despite a repeated component. Another complete member is

    F+(4/27)G=(1/27)(3y^r-2x^s)^2(3y^r+x^s).

Its two irreducible cusp components have multiplicities 2 and 1, again
whole-member gcd 1. The infinity member is G=x^(3s), whole multiplicity
3s. In particular two different partially repeated members must not be
counted as whole multiple orbifold fibers.

Direct differentiation gives the saturation divisor

    d=x^(3s-1)y^(2r-1)(3y^r-2x^s),

up to a nonzero scalar. This explicitly retains the extra repeated cusp
component; it cannot be assigned to a whole member by looking only at d.

The exact dropped hypothesis is generic connectedness of this chosen H.
For generic t, phi(T)=t has three distinct roots alpha_j, and the fiber
splits into the three distinct components

    y^r-alpha_j x^s=0.

The Stein primitive is tau, and H=phi(tau) is its degree-three target
composition. For tau the complete special members are y^r and x^s,
with whole multiplicities r,s. Passing to tau removes the mixed members
just displayed. This is an exact same-source factorization, not a
claim that every abstract first integral can be replaced without changing
the source markings or the target values.

Therefore the implication from all-positive local node data to whole
multiple members is FALSE for an arbitrary selected first integral.
It has not been refuted here after simultaneous primitive replacement.

## 2. Connected primitive pencil with a precise all-node failure

On the complete polynomial source C2 take the SINGLE pair

    F=x^7 y^2, G=(x-1)^3, H=F/G,
    E=2x(x-1)partial_x+(7-4x)y partial_y.

Exact identities are

    div E=5,
    E(F)=6x F, E(G)=6x G,
    E(H)=0,
    d=x^6 y(x-1)^2,
    W=d E,

where W is the same unsaturated pencil field defined above. Thus this
is a genuine whole-plane constant-divergence primitive rational pencil,
not a deleted-source pole example.

For every t!=0 the generic member

    x^7 y^2-t(x-1)^3=0

is irreducible. Over C(x) it is y^2=t(x-1)^3/x^7, whose odd valuations
3 at x=1 and -7 at x=0 show it is not a square. The polynomial is
primitive in y, so Gauss's lemma gives irreducibility in C[x,y].
Removing the finite base point preserves irreducibility and connectedness.
Thus H has connected generic fibers; it is primitive for this purpose.

Its complete zero member has multiplicities 7 and 2:

    F=x^7 y^2, gcd(7,2)=1.

Both components are repeated, but this is not a whole multiple member.
Its complete infinity member is G=(x-1)^3, whole multiplicity 3. All
other generic members have multiplicity 1. The repeated components
making up d therefore cannot be converted into extra whole multiple
members merely because the generic pencil is connected.

The complete finite zero set of E is

    (1,0): eigenvalues 2,3,
    (0,0): eigenvalues -2,7.

The EXACT dropped requested hypothesis is that EVERY finite zero has
the same positive type. The base point is (1,0); the extra saddle (0,0)
is a regular-map point of H over 0. The control retains the desired
positive local cusp at its base point, polynomiality on the whole plane,
constant divergence 2+3, rational integrability, connected generic
fibers, and a finite nonempty nondegenerate zero set. It is not an
all-positive falsifier.

Consequently local positive cusp data at selected base points plus
primitive connectedness still do not justify the component-to-whole
transfer. The ALL-node condition is exactly the untested strengthening
that excludes this control.

## 3. All-positive hypotheses identify the complete base set

Under the proposed all-positive whole-plane hypotheses, B=Z(E).

First let E(p)!=0. A local holomorphic flowbox gives coordinates (u,v)
with E=partial_u. Any meromorphic invariant H is then a one-variable
meromorphic germ h(v). It extends holomorphically as a map to P1 at p.
The reduced coprime polynomial presentation F/G cannot have a genuine
base point there: a local extension makes (F,G) locally principal; if
both vanish, its zero set contains a local divisor, contradicting the
zero-dimensional base set of coprime plane polynomials. Hence B lies
inside Z(E).

Conversely at a positive nonresonant node, formal linearization has
positive weights r,s. Every invariant holomorphic germ is constant.
If H extended as a P1-valued map, either H or 1/H (after a constant
target translation when necessary) would be a regular invariant germ.
It would be constant, forcing the original rational function to be
constant. Thus every positive node is a genuine base point: Z(E) lies
inside B. This proves equality, including every finite zero.

This equality explains the exact saddle failure in control 2. It does
not determine the gcd of multiplicities across every complete member.
It supplies no adapter making a local repeated branch into a globally
whole multiple fiber.

## 4. Remaining bridge and actual Keller markings

Primitive connectedness plus EVERY-node-positive might force stronger
whole-member structure, but that implication is OPEN in this packet.
Neither of the two controls refutes that precise conjunction. Orbifold
group constraints may be applied only after the whole members and their
gcd multiplicities are actually identified, and only after the connected
generic-fiber hypothesis has been established on the chosen carrier.

For an actual Keller weighted field, the original first integral
H=Q^r/P^s has one primitive local branch at each retained center-zero
and the local axes are globally aligned with the SAME target values
0 and infinity. Its saturation is P^(s-1)Q^(r-1). A general abstract
first integral can instead have nontrivial local target composition and
different repeated-member values, as control 1 illustrates.

Generic connectedness of the original actual Keller H has not been
assumed or proved. Passing to a Stein primitive requires an explicit
adapter retaining complete members, rational poles, every source base
point, and the correspondence of the original 0/infinity markings.
It cannot inherit the original powers r,s merely from a local cusp.

The surviving producer is a global decomposition theorem combining all
positive base points, the saturation divisor, and whole-member
multiplicities in the same primitive pencil. Until that theorem or its
actual-source adapter is supplied, an orbifold consumer cannot promote
component repetition to the missing source-global result.
