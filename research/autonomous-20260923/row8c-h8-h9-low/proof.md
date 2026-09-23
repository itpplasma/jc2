# Row 8c at h_N=8 and 9: incompatible monomial support

Status: AUTHOR-PROOF, awaiting fresh independent review. Reader: the coordinator and an independent mathematical reviewer. This packet excludes exactly h_N=8 and h_N=9 at the reviewed NQ/TD contract. Combined with reviewed K7 and TD's h_N>=7, it raises that contract's residual floor to h_N>=10 after review. Arbitrary row-8c production of this contract remains open.

## Exact implication and carrier

Let P,Q belong to the original source C[f,u], with J(P,Q) a nonzero constant, in the (N) leaf (o,k,c)=(3,7,4) covered by reviewed NQ and TD. The marked twig and plane-coordinate hypotheses are precisely those of K7 and its scoped Opus review. In particular v_N and v_E3 are monomial valuations on this original polynomial ring, with weights (4,-19) and (1,-5). We assume no identity v_E2=-deg_u, no universal production of the chart, and no ordinary-degree bound.

Write p_D=-v_D(P), q_D=-v_D(Q). The reviewed twig identities and TD proportionality give nonnegative integers m1,m2,m3 such that

    h_N=3+7m1+4m2+m3,
    p3=2+4m1+2m2, q3=3+6m1+3m2,
    p_N=2h_N, q_N=3h_N.

NQ(Q1) says P(0,u),Q(0,u) are not both constant. These are the only prior conclusions needed. The consumer is the remaining (b1) proportional NQ/TD branch. The information beyond dependent Morrow controls is Q1 plus the two actual monomial valuations.

## Proof

For h=8 or 9, the equation 7m1+4m2+m3=h-3 forces m1=0 and m2 in {0,1}. If m2=0, then (p3,q3)=(2,3). Every nonconstant restriction to f=0 contains a monomial u^d with d>=1 and E3 pole 5d>=5. Since E3 is monomial, neither restriction can be nonconstant. This contradicts Q1.

Thus m=(0,1,h-7), and (p3,q3)=(4,6). A nonzero monomial f^i u^j in the N-initial form of P must satisfy

    4i-19j=-2h, i>=0, j>=0, i-5j>=-4.

Subtracting four times the last expression from the first gives j<=16-2h. At h=9 this requires j<=-2 and is impossible. At h=8 it requires j=0; the weight equation then requires i=-4 and is impossible. Since P has a finite nonempty initial support, this is a contradiction in both cases. QED.

Equivalently, all weight -16 monomials are f^(15+19k)u^(4+4k), k>=0, whose E3 values are -5-k. All weight -18 monomials are f^(5+19k)u^(2+4k), k>=0, also with E3 values -5-k. This explicit description independently exposes the first impossible pole.

## Powers and cancellation

The suggested square/cube argument also works. A homogeneous generator H of weight -8 has monomials f^(17+19k)u^(4+4k); one of weight -9 has monomials f^(12+19k)u^(3+4k), k>=0. Both have E3 values -3-k. The highest-k term of H squared survives with E3 value -6-2k, contradicting p3=4. A proper power cannot escape this conclusion. Nonmonomial generators worsen the pole bound.

The proof above is stronger locally because it needs no square root or Jacobian-centralizer theorem. Monomiality means the valuation of a polynomial is the minimum over its collected nonzero monomials. Distinct monomials of equal weight do not cancel in the graded polynomial ring; terms at higher N weight cannot remove a monomial in the N-initial support. There is therefore no hidden cancellation assumption, no primitivity hypothesis, and no bound on either output's degree.

## Dependencies and controls

The exact source dependencies are bb3-r8c-keller-leading-forms/proof.md, Theorem NQ(i)-(iii) and Q1, with its review-opus/review.md; bl1-r8c-b1-valuative-adjacency/proof.md, TD(iii), with its review-opus/review.md. The adjacent K7 proof and Opus review fix the same contract and supply the existing h=7 exclusion; they are not needed for the new two-case proof. Their paths and hashes are frozen in freeze.json.

The NQ Opus review reconstructs the needed bb2 structure lemma and explicitly declines the E1/E2 toric rays. This proof respects that scope. TD supplies integer proportional twig zero counts without E2's degree identity. The actual source coordinates and both monomial valuations, rather than an abstract weighted model, are retained throughout.

The dependent Morrow model contracts L0, so fails Q1. The graded C times C* control allows negative u exponents and lacks the NQ twig; our nonnegative exponent argument does not apply. The three-dimensional control in docs/control-normalization.md has neither the surface twig intersection equations nor this pair of plane monomial valuations. Nothing here implies its invertibility. Relaxing the E3 budget from four to five admits f^15u^4 and f^5u^2 at N poles sixteen and eighteen respectively; this shows precisely where the support contradiction stops. These are support controls, not Keller realizations.

## Exact check

check.py uses exact integers and rational Laurent-arc evaluations. It enumerates every nonnegative twig triple at h=8,9 from the finite equation, reconstructs poles by the intersection recurrence, and uses the proved bound j<=4p3-p_N to make its support search exhaustive. Its separate behavioral path substitutes actual polynomials into N and E3 Laurent arcs and checks h=7 support, both nearest forbidden monomials, nonmonomial forms, and the mutated E3 budget. This corroborates the proof; it is not a second independent mathematical review. check.json records the successful execution.

No authoritative repository state was edited. No universal exclusion beyond these two values, geometric contract producer, or JC2 solution is claimed.
