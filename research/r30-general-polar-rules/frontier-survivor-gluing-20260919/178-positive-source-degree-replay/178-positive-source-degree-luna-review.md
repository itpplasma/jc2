# Luna review 178 — positive source-degree exact replay

20 September 2026. **PASS WITH SCOPE.** Independent replay at
`main@5a0a3e58`; no files edited by the reviewer.

The checker output is

```text
PASS_EXACT_POSITIVE_SOURCE_DEGREE_REPLAY_WITH_SCOPE
```

The corrected initial-generator degrees are
\(\{6,8,15,17,18,27\}\). The weighted initials, including
\(P_*^{\rm in}=c^2\) and \(Q_*^{\rm in}=c^3\), pass exactly. The relation
\(ac^2-b^3-a^4=0\) passes, and the hypersurface is a normal domain using
irreducibility, the hypersurface \(S_2\) property, and the isolated singular
locus at the origin.

The global monomial factor split leaves exactly the degree-nine class `c`.
This is a one-dimensional graded-vector-space defect, not a module quotient.
The exact semigroup replay gives gaps
\(\{1,2,3,4,5,7,10,11,13,19\}\) and conductor 20; the finite replay
extends by the period-six semigroup argument. The common-power Jacobian
identities and
\(J(L,U)=K^4(9K+8x^2+8)\) pass. The displayed \(P_*,Q_*\) control has
Jacobian \(-1\) at the origin and is non-Keller.

The first unsupported bridge remains

```text
coprime powers R^r,R^s with r,s>=2 and constant Jacobian
cannot yet be excluded in the fixed survivor algebra
```

No universal JC2 conclusion is claimed. No repair is needed.

Packet digest (sorted per-file SHA256 list):
`4ff7556a7f97d575c7f8c2efd84a08a7626b39cdae799f9c96ee07809b83e6a9`.
