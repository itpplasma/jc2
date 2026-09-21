# The coprime (3,5) cusp--A4 stratum has one affine/shear normal form

21 September 2026. Author proof; fresh independent review required.
Consumer: the marked H3 source-Euler exclusion for its explicit member.
This proves a geometric stratum adapter, not that source exclusion.

## Statement

Let an irreducible affine plane curve have a polynomial parametrization
(p(t),q(t)) with deg p=3 and deg q=5. Suppose it has an ordinary cusp A2
and a distinct A4 unibranch singularity, both at finite affine points.
Then an affine change of parameter
and an invertible affine triangular change of target coordinates put it in
the form

    p(t)=t^3/3-t^2/2,
    q_0(t)=t^5-15*t^4/4+10*t^3/3.

Equivalently, a target shear gives Fable's explicit member

    q(t)=q_0(t)-12*p(t)-2.

Thus the whole stated stratum is in the equivalence orbit of that member;
no finite enumeration or universal-space member theorem is needed.

## Birationality and critical parameters

The extension C(t)/C(p,q) has degree dividing both
[C(t):C(p)]=3 and [C(t):C(q)]=5, so has degree one. The parametrization is
birational. It is finite onto its image because t is integral over C[p],
and hence identifies A1 with the affine normalization. Both unibranch
singularities have distinct preimages on this normalization. At either
preimage both p' and q' vanish: an immersed parametrized smooth branch
cannot have an A2 or A4 singularity.

Since p' has degree two, these are its two distinct simple zeros and there
are no others. Send the A2 preimage to 0 and the A4 preimage to 1 by an
affine parameter change. Scaling and translating the first target
coordinate then gives p'=t(t-1) and the displayed p. Because q' vanishes
at both points, there is a quadratic polynomial B with

    q'=p' B,                B(t)=a*t^2+b*t+c, a!=0.

## The A4 condition fixes the quadratic B

Set t=1+h and u=p(t)-p(1)=h^2/2+h^3/3. Write
B(1+h)=B(1)+B'(1)h+a h^2. Integrating q'=p'B gives

    q(1+h)-q(1)-B(1)u
      = B'(1) h^3/3 + (B'(1)+a) h^4/4 + a h^5/5.

If B'(1)!=0, the first transverse term has order three and the germ is
an ordinary cusp A2, not A4: after the unique tangent is removed the
multiplicity-two branch has characteristic exponents (2,3). Thus the
assumed A4 forces B'(1)=0, or b=-2a. Conversely when B'(1)=0, subtracting
a*u^2 from the transverse coordinate leaves

    -2*a*h^5/15 - a*h^6/9,

with nonzero coefficient of h^5. The multiplicity-two branch has first
odd characteristic exponent five, hence is A4. This also checks that
the condition does not inadvertently impose a higher cusp.

It follows that B(t)=a(t^2-2t)+c. Integration now yields

    q(t)=a*(t^5/5-3*t^4/4+2*t^3/3)+c*p(t)+e.

The invertible target transformation

    (u,v) |-> (u, (5/a)*(v-c*u-e))

gives exactly q_0. At t=0, B'(0)=-2a!=0, so the other critical branch
is indeed an ordinary cusp. The transformation has nonzero constant
Jacobian and polynomial inverse.

## Exact source transport and boundary

For a hypothetical Keller map with this curve as its COMPLETE nonproper
divisor, postcomposition with the target transformation preserves generic
degree and the Keller condition and transports the complete nonproper set
exactly. Affine parameter changes only relabel the normalization.

The marked-source proof must still establish its actual local groups,
normalization path, retained tests and Euler contradiction for the explicit
member. This lemma does not establish those interfaces or exclude curves
with additional nonproper components, other degree pairs, or different
intrinsic singularities. In particular it is not a classification of all
rigid or all nonordinary polynomial curves.

Provenance: torsion/37 supplied the explicit member and a computational
rigidity claim. The argument here replaces finite enumeration for this
one stratum by the exact derivative factorization and local expansion.
No claim of historical novelty is made.
