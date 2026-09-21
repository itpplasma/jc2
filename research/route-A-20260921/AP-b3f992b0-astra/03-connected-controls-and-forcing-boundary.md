# Connected controls and the exact source-forcing boundary

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF / exact controls.
Companion to 01-resonant-trace-packets.md and 02-simple-pole-coordinate-reduction.md.
No polynomial Keller counterexample or unrestricted exclusion is claimed.

## 1. Connected exact-Jacobian control with a retained sheet

For each a>=2 take the rational pair

    P=(x+1)/x^(a+1),
    Q=-y*x^(a+2)/(a*x+a+1).

A direct differentiation gives J(P,Q)=1. The natural source is

    Xo=Spec C[x,y,1/(x*(a*x+a+1))],

NOT the whole affine plane. Put z=1+1/x and s=Q. This identifies Xo
with the complement of z=1 and z=1/(a+1) in Y=A2_(z,s): the inverse is

    x=1/(z-1),
    y=-s*((a+1)*z-1)*(z-1)^(a+1).

The SAME target morphism on Y is

    pi(z,s)=(z*(z-1)^a,s).

It is finite of degree a+1. Since Y is normal and has the same field
C(x,y), it is the full integral normalization of C[P,Q]. Thus this is a
connected-field control, not a disconnected product of unrelated covers.

Above U=0 the missing prime z=1 has normal index a and residue degree one;
z=0 is a retained simple sheet. The derivative

    d/dz [z*(z-1)^a]=(z-1)^(a-1)*((a+1)*z-1)

also explains why the SECOND missing prime z=1/(a+1) must be deleted.
It has normal index two, and its image is

    U=(-1)^a*a^a/(a+1)^(a+1).

This control is not a globally one-missing-prime example. The prescribed
one-prime local computation is at U=0 only, with the other image retained
in the global description.

## 2. Exact total trace

The source coordinate x satisfies the irreducible generic equation

    U*x^(a+1)-x-1=0.

Irreducibility follows equivalently from the degree-a+1 polynomial map in
z; a transcendental target value has a+1 generic inverse points. Newton
identities for T^(a+1)-T/U-1/U give the TOTAL field traces

    Tr(x^n)=0 for 1<=n<a,
    Tr(x^a)=a/U.

The retained factor is included. These identities are also checked by
multiplication matrices in check_ap.py. At the pole, RP has q=a,p=1,d=1.
An exact Jacobian, a connected field, a finite normalization and a retained
sheet therefore do not by themselves force the trace regularity. The lost
hypothesis is polynomiality on the original WHOLE plane.

Polynomial automorphisms of source and target do not fix this defect: if
both transformed components were polynomial, composition with their
polynomial inverses would make both original rational components polynomial.
A noninvertible substitution or deletion of a divisor changes the source
contract and is not such a repair.

## 3. Complementary whole-polynomial control from the concurrent owner

The independent author packet

    research/route-A-20260921/trace-regularity-51b82ecf-astra/proof.md

was read at 66f3d194. Its all-a polynomial pair is

    P=y, Q=x^(a+1)*y+x.

Its normalization is the specified smooth two-chart surface, the unique
missing prime has residue degree one and normal index a, and
Tr(x^a)=-a/U. Its source Jacobian is

    -1-(a+1)*x^a*y,

so its actual interior critical locus is nonempty. That packet computes
its Euler-zero critical curve and the first nonzero target-weighted
primitive residue. AP does not claim authorship or independent review of
that geometry. It is a required external control at its recorded evidence
scope, not a replacement source for the present theorems.

The two controls have complementary roles: this note retains J=1 but not
whole-plane polynomiality; the other retains whole-plane polynomiality and
many finite-normalizer data but not J=constant. Neither meets BOTH actual
Keller premises. Neither refutes the source-forcing theorem still sought.

## 4. What the new proofs do and do not force

RP removes the unique-dominant and residue-one restrictions in the
trace-pole detector. It proves a nonzero leading moment, not that such a
moment must vanish on an actual Keller source.

SP/Z1 use more actual source information: for a supplied simple-pole
polynomial coordinate, a lawful shear makes its companion vanish to order
at least two on M. With M unique, this companion belongs to the finite
normalization, so all of its power traces are regular. GSP restricts the
remaining order to 2<=m<=a under the stated classical cylinder input.
This is stronger than a conditional trace suffix but weaker than the
regularity of the last pole-bearing coordinate.

Attempts to remove the remaining positive powers t^m by a source shear
fail: t^m=x^-m is not polynomial. Attempts to obtain trace regularity by
summing the old finite all-k containments fail by reviewed CA saturation.
The exact-form and scalar-Euler alternatives fail on the separating
controls above when their actual missing hypotheses are omitted.

The surviving research target is therefore not another detector or another
numerical recurrence. It is a whole-plane polynomial Keller identity that
contradicts the surviving pole-bearing coordinate (in SP the one remaining
trace), or another source-global mechanism covering the general missing
valuation configuration. The target-weighted residue mechanism remains
possible, but a universal nonzero moment or a source-derived cutoff has not
been proved here. No unconditional route-A or JC2 closure follows.

## 5. Computation scope

check_ap.py verifies the displayed rational Jacobian, normalization change,
retained and second-missing factors, and full traces for a=2,...,10. The
all-a proofs are the symbolic derivations above, not that finite range.
It separately tests the moment recurrence, true function-field residue
extensions, tied-factor cancellations and the legal shear/coefficient
identities. Its outputs are author regressions, not an independent referee.
