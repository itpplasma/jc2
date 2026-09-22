# Independent Astra audit — 22 September 2026

VERDICT: PASS (INDEPENDENT-PASS-WITH-SCOPE).

REVIEWED SCOPE: Theorems 1 and 2, their Hamiltonian and action identities,
and only the explicitly delimited obstruction conclusions. Review by fresh
agent `audit_transport_controls_low`; no authoritative promotion.

Frozen base: `abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c`.
SHA256 candidate.patch:
`dc3b1ff83cf7e50fa5d5238a1b90600bd46e4eb6d9635fad55e7d31eaa5ede41`.
SHA256 proof.md:
`7814346311cf5d5ade5e8429621a6945a10f0a902b5263c834a52b1beb273feb`.
SHA256 check_exact.py:
`382aaa36866269d63a55acd00699b3bacc343de49800cd88bfc8006ff530558e`.
All supplied hashes were independently verified. The historical source
revision printed in the proof is distinguished from this frozen review base.

FIRST BAD BRIDGE: none.

EVIDENCE: The author's exact checker passes. The independent oracle passes
and directly checks the implicit branch against the transport ODE, rejecting
the opposite velocity; it additionally checks commutation and vanishing
iterates on the plane coordinate generators and a generic nonsymmetric
cotangent variational jet with a wrong-sign control. Arithmetic is over Q;
branch reduction uses 27u²(u−1)+4t³, variable t, with denominators localized
at u(3u−2). No finite experiment supplies a universal inference.

Independent reconstruction: For every frozen tau, the polynomial coordinate
change (x,y)→(x+tau y²,y) conjugates V_tau to (−y²,−a²).
The diagonal c/(1+cs) is a pole orbit, including tau=0. The inverse shears
conjugate target lifts to coordinate translations, so they are commuting
LNDs globally. Their variable-coefficient combination need not be complete.
Actual time-dependent transport is the displayed inverse family: the
additional partial_t a=y² cancels its frozen derivative. Both inverse
compositions and Hamiltonian signs are correct for i_V(dx∧dy)=dK.

For C3 the original polynomial Jacobian is verified and the reordered map
has determinant one and identity linearization. On u∈(2/3,1], the derivative
of u²(u−1) is u(3u−2)>0; the chosen branch exists uniquely and analytically
through t=0 and throughout [0,1). It tends to 2/3, forcing q1→+∞.
The expansion delta²(1+delta)=(4/27)(1−t³) gives precisely
q1∼3/(4 sqrt(1−t)). The finite endpoint preimage does not continue the
escaping branch. Differentiation gives the inverse transport, not forward
map motion.

For the cotangent lift, A=DM_t satisfies along transport A'=−A Dv.
Consequently p'=−Dv^T p preserves A^−T p. Polynomiality follows from
constant determinant. The stated Hamiltonian p^T v has the required sign
for sum dq∧dp. The normalization is indeed the radial normalization of
Psi. At zero covector the Hamiltonian, pulled-back Liouville integrand,
and either usual action integral vanish; escape persists in q. Exact
Liouville preservation gives graph primitive zero globally.

REPLACEMENT ARGUMENT: none required.
CONDITIONAL SUFFIX THAT SURVIVES: global-flow inverse construction.
UNNECESSARY DEPENDENCIES: no normalization theorem, field-degree theorem,
or imported literature is needed beyond the explicit polynomial control.
NON-CLAIMS: no plane time-dependent escape, no JC2 resolution, no universal
plane no-escape producer, no novelty or priority certification.
REOPENING CONDITION: changed decisive formula or enlarged claimed scope.
