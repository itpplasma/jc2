# A source-realized obstruction: retained sheets at every multibranch value

19 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Read against main@18ff90d63d3931336fb23a1eba8b5cb582051fb1, preserving Luna's
119 reconstruction, 120 parameter-component review, and dashboard compression.
This packet continues TR-4/5 with an actual source construction, not another
abstract trace-module condition. No CAS, gate or independent review was run.

## 0. What becomes smaller

Packet 02 forbids mixed trace moments but leaves open how an actual source
forces one. Here that source-realization step is proved for a precise geometric
configuration: a point of the actual finite normalization over a multibranch
nonproper value, with no retained preimage divisor through it. An ideal power
produces a polynomial on the ORIGINAL A2 whose trace has a prohibited residue.

The resulting restriction is uniform in the generic degree and includes
multibranch tangencies, not only nodes. It does not exclude all possible
normalizations: configurations with retained companion divisors survive.
Historical novelty is not claimed; a targeted prior-art audit remains required.

## 1. Exact theorem and original source

Normalize J(P,Q)=1 by target scaling. Let F=(P,Q):X=A2->A2 be a polynomial
Keller map. Put A=C[P,Q], B=C[x,y], K=Frac A, L=Frac B, and let S be the
integral closure of A in L. Then S is finite over A, S is contained in B,
and Zariski's Main Theorem identifies X with an open subset of Y=Spec S.
The induced pi:Y->A2 is finite. It is finite flat: a normal surface is
Cohen-Macaulay and a finite morphism from it to a smooth surface is flat.

Let D=V(d) be the reduced nonfinite-value divisor; if empty, the map is
already finite and the usual terminal consumer applies. Let C_ret be the
reduced union in Y of closures of all irreducible components of

    F^(-1)(D) subset X.

These are the RETAINED prime divisors, not the missing boundary components.
Let Sigma_mb(D) be the set of points where the analytic germ of D has at
least two distinct branches.

**Retained-sheet theorem.**

    pi^(-1)(Sigma_mb(D)) is contained in C_ret.       (1)

The inclusion is set-theoretic and is inside the actual finite normalizer.
It does not say pi^(-1)(p) lies in X: a retained divisor can meet a missing
boundary at a point outside X. Nor does it identify the nonproper set with a
hypothetical graph or arbitrary chosen plane curve.

## 2. Produce an ORIGINAL polynomial from a missing local configuration

Suppose, for contradiction, p in Sigma_mb(D) and q in pi^(-1)(p) does not lie
in C_ret. The fiber is a finite set of closed points q=q_1,q_2,...,q_l.
Since Y is affine, choose h in S such that

    h|_(C_ret)=0,
    h(q)=1,
    h(q_j)=0 for j>1.                                (2)

Here is the algebraic justification. Take the intersection of the radical
ideal of C_ret with the maximal ideals of the other fiber points. Its zero
set does not contain q, so it is not contained in the maximal ideal of q.
Choose an element nonzero at q and scale it. No approximation or assumed
surjectivity of a local-section map is used.

Write the polynomial d(P,Q) as a product of irreducibles in B. Each of its
prime factors defines a retained divisor, so h vanishes along it. Choose an
integer k at least as large as the greatest multiplicity of these factors.
Then, by unique factorization in B,

    b = h^k / d(P,Q) belongs to B.                    (3)

This is a polynomial in the ORIGINAL source coordinates, although h^k/d need
not be regular on Y. All retained primes were included before taking the
power. A local fraction without this global divisibility would not suffice.

The finite flat trace of h^k agrees with the field trace. Put

    a(U,V)=Tr_(L/K)(h^k) in A.

Trace commutes with specialization of a finite locally free algebra. On the
Artinian fiber S/m_p S, multiplication by h^k has eigenvalue 1 on the local
factor at q and 0 on the other factors, by (2). Nilpotent parts have zero
trace. Consequently

    a(p)=length_C (S/m_p S)_q > 0.                    (4)

In particular a is an analytic unit at p. Equations (3)--(4) give

    Tr(b)=a/d, with a(p) nonzero.                     (5)

The use of characteristic zero in this nonvanishing must not be dropped.

## 3. Why every traced source two-form is exact

For every c in B, the polynomial two-form c dx wedge dy has a polynomial
primitive alpha. Since dP,dQ are a B-basis of polynomial one-forms, write
alpha=s dP+t dQ with s,t in B. The inverse-Jacobian coefficients are
polynomials. The lifted target derivations preserve B and commute with the
field trace, so

    Tr(c) dU wedge dV
      = d(Tr(s) dU+Tr(t) dV).                        (6)

All trace coefficients are regular off D, because there F is finite etale.
Thus the primitive on the right is a single-valued meromorphic one-form
whose poles are supported on D. Formula (6) applies to every polynomial
target multiple c=H(P,Q)b, not merely to c=b.

This argument is independent of the native-pencil cutoff, the full trace
D-module theorem, and the irreducible-fiber normalization.

## 4. A multibranch local residue gives the contradiction

Use analytic target coordinates U,V centered at p. Partition the distinct
branches of the reduced germ D into two nonempty groups. Their reduced
analytic equations f,g have no common component, and

    d=u*f*g

for an analytic unit u. The ideal (f,g) has finite colength in
O=C{U,V}; the local map (f,g) is finite at p. Define its Jacobian

    J_fg=f_U g_V-f_V g_U.

The classical Grothendieck residue identities are

    Res_(f,g)(J_fg dU wedge dV/(fg))
       = dim_C O/(f,g) > 0,                          (7)

and the residue depends only on the numerator modulo (f,g). One way to see
(7) is to perturb the target to a small regular value: there are exactly the
local mapping degree many simple inverse points, each contributing one.
The integral defining the residue is over the closed local cycle
|f|=epsilon_1, |g|=epsilon_2. An exact meromorphic two-form with poles only
on fg=0 integrates to zero on this cycle, by Stokes.

Since a and u are units, choose a polynomial H(U,V) whose germ satisfies

    H*(a/u) = J_fg modulo (f,g).                     (8)

This is a finite-jet operation: choose K with m_p^K contained in (f,g),
and truncate the analytic series (u/a) J_fg modulo m_p^K. No algebraic or
global factorization of the two branch groups is required.

The actual polynomial c=H(P,Q)b from (3) then satisfies, by (5),

    Tr(c) dU wedge dV = H*(a/u) dU wedge dV/(fg).

Its residue is strictly positive by (7)--(8), whereas (6) makes it zero.
This contradiction proves (1). The tangency/intersection multiplicity is
retained in (7), not replaced by the number of branches.

For an ordinary node one can take f=U,g=V and H to have a suitable constant
term. Then the contradiction is the nonzero U^-1 V^-1 coefficient from packet
02. For tangency f=V,g=V-U^m, the quotient has length m and the Jacobian is,
up to orientation, m U^(m-1); finite higher jets, rather than just the constant
coefficient, detect the obstruction.

## 5. Local monodromy consequence and a stronger node rule

Take a sufficiently small analytic neighborhood of p and remove D. Local
orbits of the finite-cover monodromy correspond to points of the normal
finite extension over p. A retained divisor through a given point q has
ramification index one, since its generic point lies in X and F is etale.
Hence its local inertia fixes a sheet in the orbit belonging to q.

Thus at EVERY multibranch value, each such local orbit contains a sheet fixed
by an inertia meridian of at least one local branch. This is a necessary
condition; a fixed sheet alone does not certify that its divisor is retained.

At an ordinary node the local group is Z^2. Let sigma,tau be the two commuting
local meridian permutations. On each orbit their generated abelian group is
transitive. If sigma fixes one sheet in that orbit, commutativity implies it
fixes every sheet in the orbit; the same holds for tau. The previous paragraph
therefore proves

    supp(sigma) intersect supp(tau) = empty.         (9)

This forbids equal nontrivial transposition edges at a node, not just edges
sharing one vertex. It is stronger than the bare local commutativity relation
used in R25 note 18, section 5, where equal edges were still allowed.
It is a SAME-SOURCE restriction, not a property of arbitrary curve complements.

The analytic-orbit/normalization adapter in this section is a separate review
obligation. The algebraic-geometric theorem (1) does not depend on it.

## 6. Controls, surviving configurations, and what is still red

The R25 semilocal model

    C[[u,v]][s]/(s^e-u)  times  C[[u,v]][t]/(t^f-v)

survives. In the first factor the v-preimage is retained; in the second the
u-preimage is retained. The two inertia supports are disjoint. No fiber-length
or separate-factor contradiction is being recycled.

The normal double cover t^2=uv with its ramified axes removed has equal
nontrivial local inertia on both branches and fails (9). It is a legitimate
nearby cover but its open source is NOT the affine plane. Similarly
(s,t)->(s^e,t^f) on (C*)^2, e,f>1, violates the conclusion without the A2
hypothesis. Their nonzero logarithmic two-form periods explain exactly why
(6) cannot be used to exclude them. These controls retain nonempty D rather
than asserting an actual Keller counterexample.

Unibranch singularities, especially cusps, have no partition f*g into two
vanishing coprime branch groups; this proof supplies no such residue there.
Multibranch values WITH a retained divisor through every normalization point
also survive. Infinity is not covered by a theorem stated at finite target
points. No theorem here forces an arbitrary nonproper set to contain a point
violating (1), and no global degree bound follows from (9) alone.

## 7. Exact next Luna obligations (refining TR-4/5/6)

RS-1 REVIEW: verify finite-flat normalization, the ideal separation (2),
source divisibility (3), and Artin-fiber trace (4). This replaces a speculative
reflexive-completion/global-section argument with a finite algebra proof.
RS-2 REVIEW: independently reconstruct (7)--(8), including analytic branch
groups, finite-jet precision and exactness of every target-multiplied trace.
RS-3 REVIEW: prove the local orbit adapter and (9). Preserve the older R25
Artin relations and mark only their equal-edge node possibility as excluded
WHEN the actual source hypotheses are present.
RS-4 CAS: implement ideal-power divisibility and the finite quotient/residue
certificate for SUPPLIED actual normalizer data. At nodes the certificate is
constant-term extraction; at tangencies use O/(f,g) of length m. Keep the
separate-factor control and the non-A2 toric controls. No broad degree search.
RS-5 DISCOVER: apply (1) to the actual candidate boundary diagrams and source
intersection divisors. Try to force one q not in C_ret, or derive a strict
new companion/intersection constraint from the fact that every q is in it.
RS-6 DISCOVER: analyze unibranch cusp points or the target at infinity with
the transformed volume form; do not pretend (7) exists at a unibranch cusp.
RS-7 SYNTHESIS: combine the node disjoint-support rule with the actual
same-map braid-at-infinity presentation, not only abstract generators. A
compatible representation still requires polynomial realization.

Existing Luna B/C/F workers should take these obligations after their current
read/claim check; do not launch duplicates of the completed trace-cutoff or
118 reconstruction tests. New graph entries remain AUTHOR until reviewed.

Primary background checked: Stacks Project, More flatness criteria, Lemma
10.128.1 (tag 00R3), explicitly discusses finite maps from normal surfaces to
smooth surfaces; the hypotheses above meet that criterion.
https://stacks.math.columbia.edu/tag/00R3
The local-residue definition, ideal dependence and transformation formalism
were checked in section 3 of the primary research article 'Computation of
Jeffrey--Kirwan residues using Groebner bases', JSC (2016), DOI below; (7) is
also derived by regular-value multiplicity above rather than inferred from
that article's computational homogeneous special case.
https://doi.org/10.1016/j.jsc.2016.02.011
No independence review or historical novelty certification is implied by these
source checks. Complete unrestricted JC2 and the universal violation of (1)
remain OPEN.
