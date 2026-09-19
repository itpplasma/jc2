# Scheme-level trace obstruction, codifferent, and a valuative test

19 September 2026. **AUTHOR-PROOF, independent review pending.**
This extends packets 02/05 from one residue to finite ideals. It is a proposed
bridge between the trace lane and the finite-normalizer/different lane. All
CAS construction and independent verification belong to Luna. No runs or
historical novelty claims are made.

## 1. A finite ideal of actual source numerators

Use the actual finite normalization A subset S subset B from packet 05,
A=C[U,V], B=C[x,y], with J(P,Q)=1 and reduced nonproper equation d in A.
For every k>=1 define the S-ideal

    J_k = S intersect d^k B
        = {s in S : s/d(P,Q)^k belongs to B}.         (1)

It is finitely generated because S is Noetherian; this does not assume that
B is finite over A. In divisor language J_k is the ideal requiring order at
least k along every retained prime over D, and no imposed order along missing
primes. A retained prime has ramification index one by the Keller hypothesis.
More generally retain the actual pullback multiplicity in (1) when testing a
non-Keller control. The intersection/valuation formulation, not a guessed
set of generators, is the definition to implement.

Let p be a multibranch value, O=C{U-U(p),V-V(p)}, and partition ALL local
branches into two nonempty groups with reduced equations f,g. Thus

    d=u*f*g,  u an analytic unit,  (f,g) m_p-primary.

Extend the finite modules from A to O and put S_O=S tensor_A O.
The trace is the finite-flat algebra trace, agreeing with the field trace.

## 2. The all-k trace-ideal containment

**Theorem.** For every k>=1,

    Tr(J_k) O is contained in (f^k,g^k) O.           (2)

Proof. If s in J_k, b=s/d^k is an actual polynomial on X. For every polynomial
H in A, the form

    H Tr(s) dU wedge dV / d^k

is exact with a single-valued primitive having poles only on D, by packet
05 equation (6) applied to H(P,Q)b. Its residue for the complete intersection
(f^k,g^k) vanishes. Writing d^k=u^k f^k g^k, all polynomial multipliers H
therefore annihilate the residue class of Tr(s)/u^k.

The local algebra O/(f^k,g^k) is finite dimensional, so polynomial jets span
it. Grothendieck local duality makes its residue pairing nondegenerate.
Consequently Tr(s)/u^k lies in (f^k,g^k); multiplication by the unit u^k does
not change that ideal. This proves (2). Extension to S_O uses O-linearity.

At a node f=U,g=V, (2) exactly kills the k-by-k mixed-negative block of the
trace with denominator (UV)^k. At tangency f=V,g=V-U^m, the residue algebra
has length k^2*m. The length follows from intersection multiplicity
I(f^k,g^k)=k^2 I(f,g), not from dropping repeated factors.

This is stronger than merely demanding Tr(s)(p)=0. A high-contact singularity
requires a specific finite jet ideal, with all source products available.

## 3. The codifferent makes it a module-inclusion problem

Define the trace dual (codifferent) inside the generic total quotient algebra:

    S_O^vee={z : Tr(z*S_O) is contained in O}.

It is canonically Hom_O(S_O,O) under the nondegenerate characteristic-zero
trace pairing. Since S_O is finite locally free over O, for every ideal I

    {z : Tr(z*S_O) is contained in I}
       = I*S_O^vee.                                (3)

This follows by choosing an O-basis of S_O and its trace-dual basis; it does
not require the codifferent to be principal as an S_O-module.

Since J_k is an S-ideal, condition (2) applies also to s*s' for every s' in S.
After scalar extension and using (3), it is equivalent to

    J_k*S_O is contained in (f^k,g^k)*S_O^vee.        (4)

This is an explicit finite-module containment at fixed k. It uses the actual
trace pairing and the actual retained-prime ideal. The full scalar trace
image T=Tr(B) has NOT been made into a ring.

A proposed finite-normalizer algebra violating (4) cannot be the normalization
of a polynomial Keller map with the advertised retained/missing divisor data.
Passing (4) leaves that algebra unclassified; no sufficiency is asserted.

## 4. A uniform necessary valuation inequality

Suppose at a smooth point q of Y over p the retained divisor is locally
Cartier with local equation c. Then the divisorial description of (1) gives

    (J_k)_q=(c^k)

for every k. One must check this actual retained-divisor identification;
replacing c by a missing divisor or by the entire preimage of D changes it.
After analytic base change at p and localization at q the same ideal is
principal. Denote the resulting analytic local ring by T. In what follows
f(P,Q),g(P,Q) are germs in T, not presumed rational functions in C(x,y).

Choose a fixed nonzero a in T clearing denominators of the finite trace-dual
module at q, so a*S^vee is contained in T there. From (4):

    a*c^k belongs to (f(P,Q)^k, g(P,Q)^k) T          (5)

for every k. For any discrete divisorial valuation v of the meromorphic
function field of this analytic source germ, centered at its closed point,
(5) implies

    v(a)+k*v(c) >= k*min(v(f(P,Q)),v(g(P,Q))).

Letting k increase gives the uniform necessary condition

    v(c) >= min(v(f(P,Q)),v(g(P,Q))).                 (6)

If the branch factors are represented in an algebraic local model and that
adapter is certified, one may instead use the corresponding algebraic
function-field valuations. Analytic branch factors must not silently be
regarded as elements of the original rational function field.

No asymptotic genericity is used; a is fixed before k changes. If the right
side exceeds v(c) by a positive integer Delta, the explicit finite test

    k > v(a)/Delta

must already violate (5). Thus a discovered valuation deficit has a finite
certificate and a terminal consumer for that candidate geometry.

Condition (6) is closely related to the valuative criterion for integral
closure of the ideal (f(P,Q),g(P,Q)); that interpretation is optional. The
inequality itself is derived above and does not require importing a hidden
integral-closure classification. To replace infinitely many valuations by
Rees valuations, Luna must provide the exact local ideal and a certified
blow-up or integral-closure computation in the appropriate analytic/algebraic
category. That is a computation on supplied geometry, not a theorem of
source-uniform violation.

At q outside the retained divisor, c is a unit and both f(P,Q),g(P,Q) vanish.
A centered divisorial valuation violates (6), recovering packet 05's
set-theoretic retained-sheet conclusion. The CRT/residue proof in packet 05
remains a simpler independent derivation of that special case.

## 5. Why the old compatible controls still survive

For the separate cyclic node factor

    U=s^e, V=t,

the retained divisor is t=0, so c=t. The inequality
v(t)>=min(e*v(s),v(t)) is automatic. The codifferent is generated by
1/(e*s^(e-1)), and c^k belongs to (s^(ek),t^k)*S^vee, as required.
The second cyclic factor is symmetric. Thus the R25 product construction
continues to pass; no old local-flatness contradiction has been asserted.

For a local cover with U=s^e,V=t^f, e,f>1, and both ramified axes missing,
c is a unit. Condition (6) fails at the exceptional valuation of the origin.
Its etale source is a torus open, not A2, so it is a negative control for the
source-exactness hypothesis rather than a counterexample to our theorem.

At a unibranch cusp the initial partition f*g of the nonproper equation is
unavailable. Introducing an arbitrary extra target curve does not repair this:
its preimages are retained and add compulsory vanishing to J_k. Do not use
(2) with a fictitious second branch.

## 6. Refined Luna tasks

TD-1 REVIEW: prove (2) by local duality and all target multipliers, and verify
the finite-flat trace-dual identity (3) independently. Keep the unit u.
TD-2 GEOMETRY: construct the exact ideals J_k=S intersect d^kB from retained
prime data; verify the Cartier/localization and analytic-field adapters before
using (5)--(6).
TD-3 CAS: at supplied k, compute the trace-pairing matrix, its dual module,
and test (4). Export ideal membership in both directions where an equality
is used. A nonzero residue class gives the falsifier; a timeout does not.
TD-4 DISCOVER: find a valuation with the strict deficit in (6) using actual
normalizer/companion functions, not merely a weight-labeled tree. Use the
finite bound for k once such a deficit is proved.
TD-5 COVERAGE: decide whether the actual source classes under investigation
must possess such a deficit. Separate-factor controls show this is not true
for arbitrary local finite normal covers.

These tasks refine the existing TR/RS lane. Do not restart the fixed-source
Smith solver or run increasing generic degree boxes. The outstanding
unrestricted theorem is the source-uniform production of a violated condition,
not the elementary finite trace-dual conversion supplied here.

Classical background: local duality and transformation of Grothendieck
residues, as checked in section 3 of
https://doi.org/10.1016/j.jsc.2016.02.011 . Finite local freeness is justified
by the normal-surface flatness input in packet 05. All displayed applications
require fresh mathematical review, not merely a computation receipt.
