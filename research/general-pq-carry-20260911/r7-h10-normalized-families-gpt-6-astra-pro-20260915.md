# R7-5: normalized, correctly labelled H5 families

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, conditional on the
reviewed H5 embedding and H9 conclusions below; terminal H10 OPEN.**
Continuation of worker/r6-h10-two-endpoints-gpt-6-astra-pro-20260915,
parent bd86a129c8ee2a14a8f7854537c7e29f3596bd7e. Only new worker files
are changed. No project status or atlas coverage is promoted.

## Working packet

TERMINAL CLAIM: exclude the exact common-coefficient H5 Keller system on
ALL THREE families n=4m-1, 2n=5m-1, n=3m-1, and then justify any atlas lift.
ESTABLISHED: the three R6 theorems, at the conditional scope of
controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md
(blob 4c9348fc2ccd316dd9b8894b1162309f76dde999, read on main);
H9 sections 8--12, including the three-family Theorem 7, not the failed
H10 checkpoint removing n=3m-1.
FIRST GAP: nonlinear source compatibility, not invertibility of the
linear change of jet coordinates. The review has no gap inside R6's
three H5 theorems; it supplies no exceptional-family exclusion.
FALSIFIER: an omitted family/root/zero stratum, a non-descending germ,
or a polynomial pair satisfying the full system and nonzero source.
FORBIDDEN INFERENCES: finite-degree tests imply all degrees; invertible
jet transfer implies source inconsistency; local source-soluble faces
are global pairs; the H5 embedding holds at every atlas corner.
CHECK: new R7 checks, with direct plane derivatives as a separate oracle.

Inputs: AGENTS.md, packets/preamble.md, docs/target.md, current PLAN and
proof graph; R6 main, -global-source and -first-source-jets notes;
H9 r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md, sections 8--12.
The H5 hypotheses are the review's (H1)--(H3); in particular the all-(m,n)
rescaled support is an input, not an unrestricted coverage theorem.
T9's unbounded certificate exponents and nonrigid local profiles forbid
bounded-certificate or dimension-count shortcuts here. No B16 statement
or mu_3 stratum is specialized by this lane. The controller's exceptional
systems note was absent on the first R7 read; no CAS outcome is assumed.

## 1. The second scale can be normalized without a root choice

**Lemma 1 (AUTHOR PROOF).** In the lambda=1 H5 system put s=m+n.
For any L!=0, replace

    F(x,y) by L^(-6m) F(L^2 x,L^(-1)y),
    G(x,y) by L^(-6n) G(L^2 x,L^(-1)y).                  (1)

This preserves all support, descent and common-face hypotheses and sends

    c -> c/L, H(z) -> L^(-6)H(Lz),
    kappa -> L^(1-6s)kappa.                             (2)

Thus taking L=c identifies the ENTIRE c!=0 sector with the normalized
c=1 system, together with its freely recoverable nonzero scale c.
No fractional power is chosen, and no coefficient-zero stratum is lost.

Proof. With x=u*t^2, y=t^(-1), (1) fixes u and sends t to L*t.
The first face R(u)^h*t^(6h) is unchanged after output normalization.
For K_c(z)=z^6(1-c/z)^6(1-4c/z)^3,
K_c(Lz)=L^6 K_(c/L)(z), proving the complete second-face identity.
The finite chart t=z/delta^3 gives exactly the change of H in (2).
Every row coefficient of t^ell is multiplied by L^(ell-6h), so its
support and divisibility are unchanged. The plane input determinant is
L; including the two output factors proves the source exponent in (2).
All transformations have integer powers and an inverse for L!=0. QED.

For example, a scale beta in either H9 face below becomes beta/L; the
quadratic label b is unchanged. The already normalized nonzero first
root lambda=1 is fixed since (L^2 x)(L^(-1)y)^2=xy^2.

## 2. Correct face labels on all three, disjoint arithmetic families

**Lemma 2 (AUTHOR PROOF, consuming H9 at its reviewed scope).** After
Lemma 1, all possible H are exactly the following NECESSARY alternatives:

    family A: n=4m-1, m>=2,
      H=z(z-beta)^4(z-b*beta), 2b^2-5b+5=0, beta!=0;
    family B: 2n=5m-1, odd m>=3,
      H=z(z-beta)^5, beta!=0;
    family C: n=3m-1, m>=2,
      H=z(z-beta)^5, beta!=0.                             (3)

Both quadratic roots in A remain variables satisfying the equation.
These are not asserted to lift, and no family is declared empty.

Proof. H9's degree-six source equation is 3R'-2(H'/H)R=constant!=0.
Its Corollary 4.1 lists types I--IV, up to the nonzero scale beta.
The same equation occurs for general coprime (m,n) in (R4.6), so the
classification is independent of m,n. H9 sections 11.2--11.3 exclude
multiplicities two and three for every coprime (m,n). Consequently types
III and IV are impossible; the remaining repeated multiplicities are
five in I and four in II. The exit at multiplicity four forces n=4m-1;
at multiplicity five the two surviving exits force 2n=5m-1 or n=3m-1.
The three equations are pairwise disjoint for m>1. Their intersections
would require respectively m=0, m=1/3 or m=1. Integrality in B forces
m odd, and all three displayed pairs are automatically coprime. QED.

The quadratic has no root at 0, 1 or -1; both of its complex roots are
retained. In particular neither a generic-root assumption nor an
unproved deletion of family C has entered (3).

## First gap

Prove source inconsistency for each normalized family (3), uniformly in
m. These lemmas reduce the parameter space; they do not provide a
nonzero source-obstruction determinant. The exact nonlinear system,
its source-sensitive rows and all rank strata remain to be handled.

## Controls

The nonzero scale is inverted only on the inherited c!=0 sector.
All three smallest instances (2,5), (2,7), (3,7) remain. Both b roots in
family A remain. Zero-source compositions are not ruled out by these
lemmas; nonzero kappa is needed for the H9 exclusions consumed in Lemma 2.
Neither the failed two-family checkpoint nor finite T9 computations are
used as a universal proof. No rational Groebner basis was computed.
