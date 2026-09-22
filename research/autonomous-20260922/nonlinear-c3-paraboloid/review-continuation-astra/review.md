VERDICT: PASS

REVIEWED SCOPE: Every dominant complex algebraic morphism A²→S or A²→T is impossible for the exact displayed paraboloid pullback and normalized cover. This extends the unchanged cover review, whose smoothness, irreducibility, finite étale degree-two cover, and boundary scope are reused.

FIRST BAD BRIDGE: none.

Frozen base: abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c.
Combined addition patch SHA-256: 975409a8460aabdb07ec28ad53ac263e9c6e347158e65e53e76bfffae7b29153.
Proof SHA-256: 17471399cacdb79e7c2d570b9f330cb7a0184c8795117f6b7fc63a85322c602b.
Author checker SHA-256: e4b2dd841a460926bf16612729b809519eecd47b6a0847d9be4cd2f6da953384.
Unchanged cover SHA-256: 74394cd94a73e75aadb4fb6bf1d73d72fd4a83f763e3d8d03cce3e7471a2c15b.
All supplied hashes match; the patch additions were compared byte-for-byte with the two candidate files.

EVIDENCE: Write F=c−b². Independently computing ambient differential determinants gives det(d a,d b,d F)=−2 and, using q²=K and k²=6,

det(2q d v+k d K,d b,d F)=−2k x²K(v+kq).

Since 2q dU=2q dv+k dK, division in the function field gives ∂aU=(k/2)x²qU. With x=r² and b=rq, this is the claimed logarithmic identity. All division occurs in the function field; its right side is a global regular form. Smooth irreducibility and the nowhere-zero da∧db therefore extend it across every divisor, not merely the listed boundary components. The coefficient is nonzero since r is nonzero in the function field. The norm UV=4−3b³ ensures U≠0. Thus U,b are algebraically independent.

A dominant plane morphism induces a function-field inclusion, preserving that independence. The rational pullback of the logarithmic form agrees with the pullback of its regular extension. On A² this yields J(P,Q)=PQR with nonzero polynomial R, contradicting total degree. Characteristic zero is essential to the independence/Jacobian implication. Ramification of the morphism creates no exception.

For a dominant map to S, K0+X(3Y+XZ)=2 makes X,K0 coprime. The identity XK0=B² then makes both factors squares up to nonzero complex constants; constants have square roots. The sign can be chosen to give RQ=B. Units are permitted and zero factors are excluded by dominance. The resulting lift is dominant since the cover is finite and irreducible of dimension two.

The independent SymPy oracle uses exact rational polynomial arithmetic and ambient wedge determinants. It checks the norm, both boundary types, dependent and independent plane controls, failure of coefficient k=2, and failure of lifting without coprimality. Command exited zero:

`/Users/ert/proj/proof-dependencies/audit-venv/bin/python research/autonomous-20260922/nonlinear-c3-paraboloid/review-continuation-astra/independent_oracle.py`

Oracle SHA-256: 22b5f0338f3d9494f26373926b20d17c959e8cd330707fbcdc5b6357a9be93ee.

REPLACEMENT ARGUMENT: none required.
CONDITIONAL SUFFIX THAT SURVIVES: the entire claimed exclusion.
UNNECESSARY DEPENDENCIES: collision points, generic degree three, finite normalization of the ambient C3 map, and affine-slice exclusion.
NON-CLAIMS: other nonlinear slices, arbitrary Danielewski bracket pairs, novelty, or unrestricted JC2. The degree obstruction itself has higher-dimensional analogues; applicability here depends on the exact slice-specific regular form and cover lift.
REOPENING CONDITION: changed surface, cover, logarithmic identity, or actual-source application requires review.
