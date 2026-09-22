# Independent Astra review: Briançon full boundary lattice

VERDICT: PASS

REVIEWED SCOPE: The frozen candidate's generic-source elliptic model, complete three-point geometric boundary, normalized relative source volume, full logarithmic coefficient space and saturated C[u]-lattice, and nonexistence of a rational Hamiltonian slice. The all-fibres smoothness and irreducibility import passes source-statement checking only.

FIRST BAD BRIDGE: none.

## Frozen inputs and method

Base commit `102953b37276795ee956ff39a21d1622d669b6cb`; frozen patch SHA256 `549e66e5fef13d10846dd66161d887c470df35da72a02a9535fd36892bb75d58`; checkpoint SHA256 `ae725f58c7565ae693a9b7ed470f39bab77846f9e166b9525c1020cc5dd713c0`; checker SHA256 `cb42721bb6f8ddd96b4aec55bdedc5cbe7421813a19277d1adc79bd3d36b72a4`. These hashes were verified. Author files were left unchanged. The review read PLAN, the frontier context, the proof-audit skill, mathematical transfer/computation/literature contract, candidate and checker, and the nearby special-fibre module control. No authoritative status is changed here.

EVIDENCE: An independent elimination starts from p=x²y+x+1, substitutes y=(p-x-1)/x² in the original polynomial, and obtains

    3U x² + (8p²−4p−1)x − 3p³(p−1) = 0.

Its root coordinate is w=6Ux+(8p²−4p−1), with exactly the claimed quartic discriminant. This derives the same quadratic function field without using the author's completing-square identity in s. The original-source Jacobian independently gives 3 Jac(u,p)+w=0. The new `oracle.py` runs successfully over exact rational functions; `oracle-results.json` records the output. It also checks the three retained exceptional points directly in u and verifies a nonzero partial derivative at each. A reversed volume sign fails.

## Geometric reconstruction

The quartic is squarefree over C(U), with nonzero leading coefficient, so its smooth completion is a geometrically integral genus-one curve with two geometric points at infinity. The explicit inverse formulas establish equality of function fields. At p=0, the finite solution of F is s=−3U and w=+1. The other branch has s of order −3 and y of order −6, and is omitted. The retained branch must not be interchanged with w=−1. At p=1, the two finite s-values 1 and 0 have derivatives U+1 and −U respectively, yielding exactly the two retained source points. At infinity, s has order 1 and x order −2 at both points; the leading coefficient c cannot vanish over C(U). Away from these fibres, the displayed inverse functions have no poles. Thus the list is exhaustive, not a selected boundary.

One minor chart detail deserves making explicit: at retained p=0 the map from (p,s) to (p,w) is not an invertible ambient coordinate change. Smoothness follows directly from F_s=1 there, together with Jac(p,s)=−1, or from the original-source oracle; it does not require that ambient change to be invertible. This supplies the detail implicit in the candidate's chart discussion and does not change its claim.

The differential −3dp/w is regular and nonvanishing at finite branch points and at both infinity points, as well as elsewhere. Hence it trivializes the canonical bundle. The three omitted points form a degree-three divisor over K (the infinity pair need not split over K). Riemann–Roch over K gives dimension three. The independent pole check gives a simple pole for (w−1)/p only on the omitted p=0 branch, no pole on the retained branch, and at most simple poles at both infinities. Together with 1 and p, quadratic-extension independence proves the FULL space assertion.

## Lattice and slice

The degree argument is uniform in c: every nonzero constant combination of 1,p,h has degree at most eight, whereas every nonzero multiple of u−c has degree at least ten. Thus their classes are independent in every S/(u−c), including singular or reducible fibres. Coefficient reduction and cancellation prove saturation for each linear factor, and factorization over C proves full A-saturation. Clearing denominators then proves M=A⊕Ap⊕Ah, with no finite degree cutoff. Since 1 belongs to M, SM=S.

A rational slice would restrict to a rational function on E with differential equal to the nonzero holomorphic alpha. In characteristic zero a pole of order m gives a derivative pole of order m+1. Hence that function would have no poles, be constant, and have zero differential, a contradiction. This proves the claimed absence of rational and polynomial mates.

## Literature and limits

Read depth: [Dimca–Sticlaru, arXiv:2406.19795v4](https://arxiv.org/html/2406.19795v4), formula (1.5), preceding notation, and Theorem 1.7(1),(2),(5). Their g is exactly the candidate's u, and their auxiliary u is s²+y. The theorem states all-fibre smoothness and irreducibility and generic first Betti number four. These statements are QUOTED-CHECKED; this audit does not reconstruct ACL1994 or prove the special-fibre assertions. None is needed for the generic geometry or saturation proof above.

REPLACEMENT ARGUMENT: none required; the explicit F_s check clarifies the retained p=0 chart.

CONDITIONAL SUFFIX THAT SURVIVES: The proved generic geometry and lattice are independent of the all-fibres literature import.

UNNECESSARY DEPENDENCIES: All-special-fibre smoothness and irreducibility are unnecessary for the saturation and no-slice results. No universal Keller theorem or three-dimensional control is used.

NON-CLAIMS: This is not a joint-hypothesis countercontrol: W contains K and fails base-field avoidance, and there is no rational slice. It is not a Keller component, a new universal exclusion, a novelty certification, or progress closing unrestricted JC2. Fullness improves the earlier selected-module control only within these explicit limitations.

REOPENING CONDITION: A changed decisive formula, boundary marking, coefficient carrier, or downstream use asserting rational slice/base-field avoidance requires fresh review.
