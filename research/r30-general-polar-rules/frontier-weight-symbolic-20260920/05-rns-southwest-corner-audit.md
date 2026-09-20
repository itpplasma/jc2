# Audit: southwest-corner proof does not exclude RNS

20 September 2026. **NEGATIVE CONTROL / PROPOSED TERMINAL PROOF REJECTED.**
Base inspected: `main@c3b7ffb74f5491c5a6618d31db7417be372f5eed`.

The proposed theorem claiming universal exclusion of the rectangular monomial
residual equation

[
H^{r-1}J(H,rV-eta sH^{s-r}U)+J(U,V)=1,
qquad
H=x^uy^v
	ag{RNS}
]

is not proved by the supplied southwest-corner argument. The same equation is
already the canonical open node `RNS_RECTANGULAR_RESIDUAL` in the repository.

No JC2 conclusion is promoted.

## 1. Valid support/image statement

For
[
H=x^uy^v,qquad u,v>0,
]
[
D_H(x^iy^j)=(uj-vi)x^{i+u-1}y^{j+v-1}.
]

Hence
[
H^{r-1}operatorname{Im}D_H
]
is supported in
[
age ru-1,qquad bge rv-1,
]
and its coefficient on the resonant line
[
u(b+1)=v(a+1)
]
vanishes.

In particular the literal southwest corner
[
(ru-1,rv-1)
]
would have to come from the constant monomial of the Hamiltonian input, and
is therefore absent because
[
D_H(1)=0.
]

Thus every RNS solution satisfies
[
[x^{ru-1}y^{rv-1}](J(U,V)-1)=0.
]

This is necessary but not contradictory.

## 2. Exact falsifier to the claimed corner-forcing step

Take
[
H=xy^2,qquad (u,v)=(1,2),qquad (r,s)=(2,3),
]
and
[
U=x,qquad V=y+x^2y^4.
]

The literal rectangular support conditions hold:
[
operatorname{supp}Usubset[0,2]	imes[0,4]setminus{(2,4)},
]
[
operatorname{supp}Vsubset[0,3]	imes[0,6]setminus{(3,6)}.
]

Directly,
[
J(U,V)=1+4x^2y^3.
]

The southwest corner predicted by the proposed proof is
[
(ru-1,rv-1)=(1,3),
]
but
[
[x^1y^3](J(U,V)-1)=0.
]

The first nonconstant monomial is instead at
[
(2,3).
]

Moreover this is not merely an arbitrary rectangular Jacobian. Since
[
D_H(2x)=-4xy,
]
we have
[
H D_H(2x)=-4x^2y^3,
]
and therefore
[
oxed{
H^{r-1}D_H(2x)+J(U,V)=1.
}
]

So the exact quotient/image condition and all southwest support/resonance
conditions used in the proposed argument can hold while the claimed corner
coefficient is zero.

What fails in this control is the crucial RNS coupling
[
W=rV-eta sH^{s-r}U.
]
For the displayed (U,V), the Hamiltonian input (W=2x) is not of that
coupled form for any scalar (eta).

Therefore a successful RNS proof must use this coupling essentially. Support
of (H^{r-1}operatorname{Im}D_H) alone cannot close the equation.

## 3. Why the 'maximal/minimal exponents force the corner' sentence is false

A Jacobian coefficient at ((A,B)) is a sum over every pair of source
monomials
[
x^iy^jin U,qquad x^ky^ellin V
]
with
[
i+k-1=A,qquad j+ell-1=B,
]
weighted by
[
iell-jk.
]

Rectangular support does not impose an ordering that forces the first
nonconstant coefficient after the constant to lie at one prescribed
southwest corner. Individual pairs may be absent, their determinants may
vanish, and different contributions may cancel.

The displayed control realizes this failure exactly.

The repository's previous CAS/dual-certificate programme reached the same
boundary: fixed support families admit many exclusion certificates, but no
support-independent correction row was extracted.

## 4. The general primitive-to-monomial reduction is also unsupported

The statement

[
	ext{every primitive positive hyperbolic homogeneous }A
	ext{ can be polynomially reduced to }x^uy^v
]

is false in this form.

For the weight
[
w(x)=-1,qquad w(y)=1,
]
consider
[
A=y(1+xy)=y+xy^2.
]

This is homogeneous of positive weight (1), primitive, not a proper power,
and not a coordinate: its zero fibre is reducible.

Its reduced zero set has two disjoint irreducible components
[
{y=0},
qquad
{1+xy=0}.
]

For a monomial (x^uy^v) with (u,v>0), the two reduced components
[
{x=0},qquad{y=0}
]
intersect.

A polynomial automorphism preserves irreducible-component incidence.
Therefore no polynomial source automorphism can send this (A), up to a
nonzero scalar, to (x^uy^v).

So a Newton segment or primitive lattice direction is not a polynomial
monomial normal form. Birational or Laurent monomialization is not a legal
replacement.

## 5. The fixed positive-degree defect is not eliminated

The exceptional degree-nine root (c) in
[
T=mathbf C[a,b,c^2,c^3,ac,bc]
subset
ar T=mathbf C[a,b,c]/(ac^2-b^3-a^4)
]
is not covered by the failed monomial theorem, and no bridge identifies it
with a monomial RNS root.

It remains at its previously recorded scope.

## 6. Existing stronger RNS structure

The repository has already pushed the monomial RNS problem beyond the raw
southwest support test.

At current reviewed/author scopes it has:

1. the exact all-row native generating recurrence;
2. the inhomogeneous endpoint ODE;
3. a common perfect-power first signed face for both components;
4. exclusion of the slope-one sector by the Liouville residue;
5. a source-automorphism invariant residue criterion;
6. original polynomial support wedges in the log chart;
7. exact rational and polynomial-one-component controls showing that corrected
   endpoint poles are not enough;
8. the monogenic conductor polynomial, whose unitness remains open.

The proof graph identifies the current terminal bridge as converting this
native/endpoint information into a violation of the **original polynomial
support constraints of both components simultaneously** (equivalently, an
original affine polar identification or a conductor-unit theorem).

## 7. Exact verdict

The proposed monomial theorem remains OPEN.

The new draft contributes no valid terminal exclusion beyond the already known
support/resonance conditions.

Its key corner-forcing implication is falsified by an explicit polynomial
control satisfying the full quotient/image equation, and its proposed
general monomialization step is false.

**Status:** southwest-corner route closed as insufficient; RNS/native-to-original
support bridge remains the live terminal target.
