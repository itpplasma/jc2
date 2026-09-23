# From local cusp signatures to global residue-cover restrictions

23 September 2026. **AUTHOR-PROOF; independent review required.** Uses LC-k
in proof.md, not yet independently reviewed. All conclusions below inherit
its review gate and the explicit actual-source ADM quotient contract.
Research base: 42bdf64d9322c448611fa3f9e0c0bd02578f143f; refreshed through
746515db0ff5198111bbe9cc6ab70abfd4e3f64f before publication. Incoming R5
one-prime composition work is preserved and is not claimed by this packet.

## 1. The unchanged actual carrier and the singular-point extension

Let F:X=A2->T=A2 be a hypothetical noninvertible plane Keller map and
pi:Y->T its FULL finite normalizer. Fix ONE original missing prime M,
normal index e>=2. Use the reviewed ADM/BGV source contract:
M is A1, it meets at most one singular point of Y, distinct missing primes
are disjoint, and its map to the normalization of its image C is a
polynomial psi:A1->A1 of global degree f. At a singular point of Y on M,
the marked uniformizing pair is

    (C2,{u=0}) / mu_g,
    (u,v) -> (zeta*u,zeta^(-e)*v),
    2<=g<=e-1, gcd(g,e)=1.

The cover is unramified away from its origin and at the generic point of
{u=0}; on that line it induces degree g to M. These are the ADM B2-B5
hypotheses, not facts about an arbitrary normal surface. At a smooth
point put g=1. Let k be the LOCAL degree of psi at the selected point.

If its image branch has ONE Puiseux pair (p,q), compose pi with that
local uniformizing cover. This is a finite germ of smooth surfaces. Its
only ramification divisor is (e-1){u=0}: generically the index is e,
the quotient cover has no divisorial ramification, and a holomorphic
Jacobian cannot have a separate isolated zero. Its local residue degree
is g*k and its local degree is g*N, where N is the local degree on Y.
LC-k therefore gives

    g*k in K_e(p,q),
    N = p*q*e*g*k^2 / ((p+q)*g*k-1).                   (Q)

Here K_e(p,q) is the finite necessary set defined in proof.md section 6;
its alpha,beta conditions remain part of (Q). In particular Q is NOT
obtained by replacing a singular link with S3: it is applied upstairs,
and the local degree is then divided by the ACTUAL cover degree g.

Other target branches through the same image point do not invalidate the
application. The chosen local summand has only its one source ramification
curve; its branch locus is the image of that curve alone. Other branches
are unramified in this summand. Normalization points, not possibly
coincident points of the plane image, label the residue fibres.

## 2. Global incompatibility theorem (all normal indices)

Call a normalization value of C a **bad torus-cusp value for e** if its
individual image branch has one Puiseux pair (p,q) and 1 is NOT in
K_e(p,q). At every smooth point of Y over such a value, psi is ramified:
k>=2, since LC-k excludes k=1. A point with k=1 must be the at-most-one
singular point of Y on M.

**Theorem G.** There is at most ONE bad torus-cusp value on C for the
fixed actual missing prime M. More generally, if a source contract permits
s singular points of Y on M, t distinct bad values force

    (t-2)*f + 2 <= s.                                 (G)

Proof. Over bad value v, let a_v be the number of degree-one points of
psi and let n_v be the total number of distinct preimages. Since every
other index is at least two,

    f >= a_v+2*(n_v-a_v),
    ram_v=f-n_v >= (f-a_v)/2.

The fibres over distinct normalization values are disjoint, so sum a_v<=s.
Polynomial Riemann--Hurwitz, sum_x(k_x-1)=f-1, then gives
2(f-1)>=t*f-s, which is (G). For t=2 this requires s>=2, contradicting
s<=1. This also handles f=1. QED.

The exponent condition is especially transparent for multiplicity-two
cusps (2,2s+1): at k=1, LC-k permits exactly indices divisible by s+1.
Indeed alpha divides either 2 or 2s+1 and also divides 2s+2, hence
alpha=1 or 2; its equations imply s+1 divides e. Conversely the arithmetic
allows every such e (choose alpha=2 if e/(s+1) is odd, otherwise alpha=1).
Thus:

    among all (2,2s_i+1) branches of C,
    at most one value has (s_i+1) not dividing e.        (G2)

No restriction on f, the number of other missing primes, reducibility of
the complete nonproper divisor, coprime infinity, or smoothness of Y is
made. Smoothness is needed only where the local theorem is applied; the
one permitted singular point is paid for explicitly in (G).

For ordinary cusps this proves: if e is odd, C has at most one ordinary
cusp normalization value, even with other types of singular branches.
A single ordinary cusp with odd e can be realized at a singular source
point or with k>1; this theorem does not discard those alternatives.

## 3. A whole residue-degree-one sector at index four

Assume every finite INDIVIDUAL branch of C is smooth or an ordinary
(2,3) cusp. Mutual contacts, multiple points, and intersections with other
target components are arbitrary. Suppose M has normal index e=4.

**Corollary F4.** The entire residue polynomial has f=1 and Y is smooth
along all of M.

Proof. At an ordinary cusp, K_4(2,3)={1}, so (Q) forces g*k=1. Thus the
point is smooth on Y and k=1. At any smooth selected branch the actual
finite local cover is cyclic: the complement group is Z, and its connected
finite normal completion is the smooth map (u,v)->(u^e,v). Thus it too has
g=1,k=1. All finite points of M are accounted for. The polynomial psi has
no finite ramification, so f-1=0. QED.

The same argument applies to any e for which K_e(2,3) is empty or {1}.
In the empty case C cannot have an ordinary cusp at all; it is immersed
and again f=1. This includes e=5 and 11; the singleton case includes
2,4,10,20. Index two was already reviewed in ADM D1; no new credit is
claimed for it. The index-four conclusion is outside the old exact
index-two/three classification. The generic count is unrestricted.

Scope is essential: an index-four smooth germ over a (2,5) cusp CAN have
k=3. A checkable example is

    P=v^6+u*v,
    Q=v^15+(5/2)*u*v^10+(15/8)*u^2*v^5+(5/16)*u^3,
    Jac(P,Q)=-(15/16)*u^3,     N=18.

Thus this is not a claim that every index-four component has f=1 without
its image-branch hypothesis. This control passes LC-k with p=2,q=5,k=3.

## 4. Uniform prime-index passports over ordinary-cusp images

Keep the individual-branch hypothesis of section 3 and let e be an ODD
PRIME. If C has no cusp, it is immersed: f=1 and Y is smooth along M.
If C has a cusp, Theorem G makes its normalization value unique. There
can be no finite critical value of psi over a smooth selected branch.
All f-1 units of polynomial ramification therefore lie over this one
value. If there are n distinct preimages there, f-n=f-1, so n=1: psi is
an affine-equivalent pure power t->t^f. This is a consequence of the
whole residue polynomial, not a choice of a smaller carrier.

Since e is prime, in the LC-k arithmetic upstairs r|e is 1 or e. The
case r=1 gives alpha*r+1 in {2,3,4}, never a multiple of 5. Therefore
r=e, beta=1, and alpha is the unique member of {1,2,3}, if it exists,
with alpha*e=-1 mod 5. Put

    K=(alpha*e+1)/5.

Equation Q and the one-point residue fibre force

    f divides K,    g=K/f,
    N = 6*K*f/alpha,
    W(M):=e*f+sum_z(N_z-e*k_z) = 6*K*f/alpha.          (P)

All non-cusp points have zero surplus, so the component cost W is exact.
For g>1 the actual quotient constraints remain mandatory. Here the formula
usually already gives g<e and gcd(g,e)=1, but it does NOT prove existence
of every arithmetic passport. The source itself has not been constructed.

If e=5 or e=1 mod 5, no alpha exists, and the cusp case is impossible.
Examples of the remaining NECESSARY possibilities:

    e=3:  K=2, alpha=3, f in {1,2},       W=4f;
    e=7:  K=3, alpha=2, f in {1,3},       W=9f;
    e=13: K=8, alpha=3, f in {1,2,4,8},   W=16f;
    e=17: K=7, alpha=2, f in {1,7},       W=21f;
    e=19: K=4, alpha=1, f in {1,2,4},     W=24f.

For example an actual index-seven missing component with this branch
profile cannot have f=2 or f>=4. If f=3 it is smooth along M and its entire
boundary cost is 27, implying mu>=28. If f=1 over a cusp, the cusp point
has cyclic quotient order three and cost nine. This is a componentwise
restriction in the same original Y; it applies in reducible and special-
infinity sectors where coprime-irreducible Theorem R cannot be imported.

The e=3 line overlaps the previously reviewed cubic theorem, at the
narrower ordinary-cusp branch scope, and is credited as calibration.
The prime-index formula is uniform, not an extrapolation from a finite
list of small primes. It is not a classification of all image branches.

## 5. Controls, actual-source inputs and evidence limits

- Two incompatible values genuinely need two exceptional unramified
  preimages. Chebyshev polynomials realize two critical values with all
  other preimages of local degree two and exactly two degree-one
  preimages in their combined fibres. Thus replacing the actual-source
  bound of ONE singular point by an arbitrary number destroys Theorem G.
  This is a residue-polynomial control, not a Keller realization.
- The explicit smooth index-seven model in proof.md has global residue
  degree three. Its source open outside the ramification line is not A2;
  its component cost is the full degree 27, not mu-1. It is a positive
  local test and a negative control on overclaiming global realizability.
- The e=4,(2,5),k=3 model above prevents forgetting the branch profile in F4.
- A general normal surface singularity is not replaced by the ADM quotient;
  statements using Q or at most one singular point inherit those inputs.
- In dimension three there is no curve-normalization polynomial A1->A1
  with this finite critical-point count or marked S3 torus-knot link.

Inputs read: ADM `research/unblock-round-20260920/torsion/workers-20260921/ADM-singular-residue/02-result.md`
B2-B5, D1-D3 and its cited source-admission contract; the replacement
reviewed-source route described in `docs/audits/cubic-ramification-luna-20260923.md`;
and `w11r3-row8c-cusp-orbit-lemma/review-opus/review.md`. The new local LC-k
argument is the only new topological input and remains AUTHOR-PROOF.
The original-source entire-boundary identity mu-1=sum e_j f_j+sum surplus
is used only for the stated mu lower bound, not to establish LC-k or G.

No authoritative promotion, independent review, or historical-priority
certification is claimed. General R5-R7, general higher-residue R4,
row 8c, and unrestricted JC2 remain OPEN. This supplies finite necessary
local signatures and several actual-source exclusions, not a proof that
every surviving component falls into the branch profiles treated here.
