# Independent Luna review: d=8, G=17 chart survivor

- **Verdict:** `INDEPENDENT-PASS-WITH-SCOPE` for the stated exclusion of the `G=17` branch, conditional on the independently reviewed Theorem T chart implication and its cited source-coordinate degree transfer. The exact conclusion is that a noninvertible pair cannot occupy this branch of that chart. This does not remove `G=16`, prove chart universality, or establish unrestricted JC2.
- **First bad bridge:** none found in the adapter.
- **ABH94 source status:** the exact statement and hypotheses were checked directly against the retained publisher scan. Its proof and antecedent lemmas were not re-audited here.
- **Dependencies:** C_cop's prime-source-degree corollary is `INDEPENDENT-PASS-WITH-SCOPE` in the exact polynomial plane; Theorem T is `INDEPENDENT-PASS-WITH-SCOPE` only in its stated chart and conditional on the reviewed E1 transfer and quoted Heitmann bound. This review does not promote either dependency beyond those scopes.

## Frozen input

- Review base: `471bded6192a30024ac9cfe607c4f0661b59c6d2`.
- Author proof SHA-256: `9b7eea288b2c29131b0e643de6de80ba56c5656869c27f4b94881cb3bbf7c730`.
- Frozen worktree patch SHA-256: `1be175f70075efcd506cf1a8afc48dd0e1b9a500a3d77fa4f5c26bdbfeb0eb32`.
- ABH94 retained primary PDF SHA-256: `b641e2eddc9ab15a416d7654ff44f2e7a265c1891215f8d9ae544540292b6b9d`.
- Theorem T dependency proof SHA-256: `4c860ea1de5d19a4d9f1e8fe14a43714ee6f58559eb6bb6af499abadcfa00365`.
- Theorem T Luna review SHA-256: `8395c4fc961cd7d11062bfbad3c5d9d15427636fd2be0c82587fe1c631793df3`.
- E1 transfer proof SHA-256: `8806409f09fc1a55cd8b477dcce102234d482a373b98f4cecf23050182bd37e6`.
- E1 transfer Luna review SHA-256: `7a56a632c522c754dc943e57daac2677db876091ac9b6f6d24b8f67f55b768a8`.

## Primary-source check

The scan's printed p. 523 says Section 3 works over an algebraically closed characteristic-zero field and studies `f,g in k[x,y]` satisfying the Jacobi condition. Printed p. 524 clarifies that the Jacobi constant is a nonzero element of `k`, and defines degree as the ordinary degree using weights `(1,1)` as a special case of its weighted-degree notation. Printed p. 530 states Theorem 3.6: if the degrees `n,m` satisfy `n ∤ m` and `m ∤ n`, then `gcd(n,m)` cannot be `1`, a prime number, or `4`. These are the exact hypotheses needed here. No minimal-counterexample, monicity, or degree-order condition occurs in the theorem statement. The application uses only its statement, not its proof.

## Reconstructed adapter

The reviewed chart implication gives `deg P=34`, `deg Q~=17s`, where `s` is a positive odd integer. Both are total degrees in the same global source ring `C[f,u]`; the mate reduction `Q~=Q-E(P)` preserves the nonzero constant Jacobian and preserves invertibility under a target shear.

For odd `s>=3`, `34 ∤ 17s` because that would require `2|s`; and `17s ∤ 34` because the quotient would require `s|2`. Further,

`gcd(34,17s)=17 gcd(2,s)=17`.

Thus ABH94 applies to `(P,Q~)` and forbids this prime gcd. The hypotheses and contradiction are exact.

For `s=1`, the divisibility condition fails (`17|34`), so the proof correctly changes route. Let `H` be the nonzero degree-17 homogeneous top form of `Q~`. Since the field is infinite, choose `v` with `H(v) != 0`; complete it to a basis with `w`, and write `(f,u)=wF+vU`. The coefficient of `U^17` in the transformed `Q~` is `H(v)`, and total degree 17 bounds its U-degree above, so `deg_U Q~=17` exactly. The transformed pair `(Q~,-P)` still has nonzero constant Jacobian, since the source linear map has nonzero determinant and target swap/sign changes the Jacobian only by a nonzero scalar. The reviewed prime-source-degree corollary applies to this pair in the same plane `C[F,U]`, with no bound on its mate degree. It yields a polynomial inverse. Inverting the linear source change and the target swap/sign, and then undoing `Q~=Q-E(P)`, gives a polynomial inverse for `(P,Q)`, contrary to the assumed noninvertibility. This deals with the only positive odd value not covered by ABH94.

Therefore the entire positive-odd `s` family in the `G=17` chart branch is excluded. The arithmetic does not extend to even `s` or to `G=16`; the author packet correctly leaves those cases untouched.

## Chart and transfer scope

Theorem T's reviewed result is specifically for a hypothetical noninvertible Keller pair in the exact normalized bb2 original-plane chart `C[f,u]` with E1 pole `p1=2`. It gives the d=8 residual `g=gcd(d,n)=4`, `r=2`, `n=4 mod 8`, `G=gcd(deg P,deg Q~) in {16,17}`, and `deg P in {32,34}`. When `G=17`, Theorem T's same-coordinate similarity identities give `deg P=2G=34` and `deg Q~=sG=17s`, with `s=n/4` positive odd. The adapter uses no coordinate conversion beyond that chart and no claim that every row-8c source admits it.

The separate E1 transfer review establishes `deg S <= 2+4 deg_u S` for the lawful normalized global polynomial source coordinates, conditional on its exact marked chart and bb2 twig. It measures total degree after the same-source polynomial normalization; it does not assert equality with degrees in an earlier frame. Theorem T's proof and review explicitly retain this chart contract. Consequently the present result is a valid chart-scoped consumer and does not inherit a chart-free conclusion.

The three-dimensional normalization control has a three-variable source and does not satisfy either dependency's two-variable `C[f,u]` hypotheses, including the distinguished one-variable polynomial degree and section used by C_cop. No dimension-free inference is used.

No exact computation is needed: the degree arithmetic holds for every positive odd integer `s`, and the degree-17 direction is obtained by the nonvanishing of a homogeneous form over `C`.
