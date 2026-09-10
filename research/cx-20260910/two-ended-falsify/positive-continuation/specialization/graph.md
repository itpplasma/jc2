# Exact Magnus scaling: the degree survives, but an endpoint acquires components

AUTHOR DERIVATION and exact replay, independent review pending. This executes
route A2's proposed control experiment and records a related A3 accounting
check. It neither proves nor refutes JC2 or the admissible specialization
criterion. No historical novelty is claimed.

## 1. Complete quartic tail family, with every permitted parameter retained

Take beta=2, n=4, m=6 and

    A=t^4+a t^2+b t+c,
    S=A^(3/2)+nu2 A+lambda A^(1/2)+nu6+mu A^(-1/2).

The two parameters nu2,nu6 are arbitrary and tail-inert; they may also be
scaled with their respective weights. The other two are retained below.
For nonzero scalar s the full equations solve exactly as

    s=-b^3/16,
    C=(16/3)mu-(8/9)lambda^2,
    a=C/b^2,
    c=C^2/(4b^4)-2lambda/3.                               (1)

Indeed T1=0 forces a^2-4c=8lambda/3, since T3=s!=0 forces b!=0.
Then T2=0 gives a=C/b^2, and T3=-b^3/16. No nonzero-s branch was removed
by division. Each fixed-parameter component has coefficient field C(b)
over C(s), of degree three. The known nonzero-constant control is
lambda0=0, mu0=-3/8, hence C0=-2.

Scale the constants by their actual weights:

    lambda=tau^4 lambda0,    mu=tau^8 mu0,
    C=tau^8 C0,             C0!=0.

Here b and therefore the scalar s are held as coordinates; scaling b as
well would move the scalar base and would be a different experiment.

## 2. Flat affine graph and its full special fiber

The closure of the selected coefficient graphs over tau is

    a b^2=C0 tau^8,
    c=a^2/4-(2/3)lambda0 tau^4.                            (2)

Its coordinate ring is a domain and is torsion-free, hence flat, over
C[tau]. At tau=0 its first equation is a b^2=0. The special fiber has:

* the homogeneous component a=0, with c=0 and free b;
* the composition component b=0, with c=a^2/4 and free a, of multiplicity
  two in this affine graph fiber.

The latter has A=(t^2+a/2)^2 and s=0. Thus flatness of this exact graph
does not mean that a selected open coefficient curve stays an unchanged
open coefficient curve at its missing endpoint.

Its normalization is especially explicit. Adjoin d=tau^4/b. Then

    b d=tau^4,       a=C0 d^2,
    c=C0^2 d^4/4-(2/3)lambda0 tau^4.                       (3)

The element d is integral and belongs to the original fraction field.
The ring C[b,d,tau]/(bd-tau^4) is normal: it is the invariant ring of
C[u,v] under (u,v)->(zeta u,zeta^-1 v), zeta^4=1, with
b=u^4,d=v^4,tau=uv. Its generators and relation follow directly from
invariant monomials, and invariants of this normal domain are normal.
Therefore (3) is the full normalization, not an auxiliary plane substitute.

At tau=0 it has two reduced components. The d=0 component maps isomorphically
to the homogeneous b-line. The b=0 component maps to the composition a-line
by a=C0 d^2, of residue-field degree TWO. Normalization has converted the
affine multiplicity two into this degree; it must not be dropped.

## 3. Smooth resolution and both compactified ends

An explicit smooth toric resolution of bd=tau^4 has four affine charts
(u_i,v_i), i=0,1,2,3, with

    b=u_i^(i+1) v_i^i,
    d=u_i^(3-i) v_i^(4-i),
    tau=u_i v_i.

Adjacent charts glue by u_(i+1)=1/v_i and v_(i+1)=u_i v_i^2 on the
indicated nonzero-coordinate overlap. These are the regular charts of
the subdivision resolving this toric surface. The special divisor is a
reduced chain: the two strict transforms and THREE exceptional P1s.
All five have ord(tau)=1. Indexed by k=ord(b)=0,1,2,3,4, their orders are

| k | ord(b) | ord(d) | ord(s) | image of the component |
|---|---:|---:|---:|---|
| 0 | 0 | 4 | 0 | homogeneous coefficient component |
| 1 | 1 | 3 | 3 | coefficient origin |
| 2 | 2 | 2 | 6 | coefficient origin |
| 3 | 3 | 1 | 9 | coefficient origin |
| 4 | 4 | 0 | 12 | composition component, residue degree two |

For a compactification retaining both parameter ends, close bd=tau^4
in P1_b x P1_d x A1_tau. The equation is
B1 D1=tau^4 B0 D0. The charts at b=infinity and d=infinity are smooth;
only the displayed finite node needs the three exceptional curves.
The resolved compact special fiber therefore has five rational components.

For tau!=0 the compact coefficient curve has scalar map s=-b^3/16 of
degree three. At tau=0 the strict homogeneous component still has degree
three over P1_s. The other four components are contracted to s=0. The
generic b=infinity end remains at infinity on the homogeneous component;
the generic b=0,d=infinity end instead lies at infinity on the composition
component. The homogeneous main component alone has lost the original
coefficient pole at its b=0 point.

Thus this control does NOT exhibit a drop in scalar covering degree.
Over s!=0 the entire family is actually finite etale of constant rank
three: its ring is C[tau,b,b^-1] over s=-b^3/16. What changes is the
endpoint geometry, even after a flat graph closure and normalization.

## 4. Original polynomial descent does not rescue this inadmissible control

For lambda0=0,mu0=-3/8, let x=b^2 and t=b y+tau^4/b. With

    H=x y^2+2tau^4 y,
    P=H^2+xy+tau^4,
    Q=H^3+(3/2)(xy+tau^4)H+(3/8)x,

both original components are polynomials for every tau, including zero.
Their exact Jacobian is -3x/8, not a nonzero constant. The marking is
k=tau^4/b=d and participates in the normalization above.

The scalar exponent is L=3, whereas beta=2. Thus the control violates
the admissible 0<L<beta condition, and the original-plane constant
Jacobian requirement. It also lacks the required proper-power infinity
end. It must not be promoted to a residual branch or a JC2 counterexample.
The calculation shows precisely which weaker conditions it does retain:
full fixed-constant tails at each tau, degree-three coefficient cover,
and a polynomial descent chart throughout the deformation.

## 5. The selected order and presentation contact also change

Use the finite-order rescaling sigma=b^3, x=b^2, X=x^3. Its coefficients are

    U2=C0 tau^8 x^2,
    U3=x^5,
    U4=C0^2 tau^16 x^4/4-(2/3)lambda0 tau^4 x^6.

For tau!=0 the selected image order is C[x^2,x^3], with normalization
defect one. At tau=0 the selected reduced image order is C[x^3,x^5], with
defect four. Direct differentiation of the scaled full tail equations
gives Delta=27x^25/1024 throughout, including tau=0.

The trace Gram determinants over C[X] have orders four and ten, respectively,
using bases (1,x^2,x^4) and (1,x^5,x^10). Therefore the audited accounting
identity N=(L-1)+2d+e gives

    generic: 25=2+2+21,
    special: 25=2+8+15.

The degree and the true displayed determinant stay fixed, while intrinsic
order defect and presentation-contact length redistribute. This is an
actual full-tail example of redistribution; it does not identify contact
with an unrelated module's annihilator.

The reduced image at tau=0 is not automatically the abstract fiber of
the total image order. For example tau^8 x^2 is not divisible by tau
inside that order, although its evaluation at tau=0 vanishes. Its cube
is divisible by tau there. Thus extra nilpotent fiber data is precisely
what a naive generator-specialization argument would miss.

## 6. First failed bridge and retained conditional route

The false shortcut tested here is: a flat closure of the coefficient
graphs preserves their missing endpoints and selected integral orders.
Equations (2)-(3), the residue degree two, and the five-component resolved
fiber explicitly refute it. Degree preservation itself happens to hold
in this control and must not be reported as refuted.

The positive conditional suffix survives: a finite, degree-preserving
specialization of an admissible selected component, with enough marked
descent and endpoint information retained, could still transfer the
homogeneous covering-degree obstruction. Generic tail finiteness or
flatness of an affine graph alone supplies none of the missing endpoint
identifications. The next theorem must control those components and
their residue degrees, rather than assume their disappearance harmless.

check.py independently expands the tails, differentiates both tail
Jacobians and the original polynomial pair, verifies the resolution
chart equations, and computes both trace Gram determinants. All exact
checks passed; evidence.json records the results. These are self-checks,
not independent review of the general geometric argument.
