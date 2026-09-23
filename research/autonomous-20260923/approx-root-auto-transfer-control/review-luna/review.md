# Independent scoped review

**Status:** INDEPENDENT-PASS-WITH-SCOPE for the displayed algebraic control and the stated no-go to automatic transfer. No inference about unrestricted JC2 is reviewed.

**Frozen inputs:** base checkout `471bded6192a30024ac9cfe607c4f0661b59c6d2`; proof `research/autonomous-20260923/approx-root-auto-transfer-control/proof.md`, SHA-256 `c0ec1dfecf6319ad233180210c81ce60814692531a0b8d3e22a5d385a0e6966f`. The proof file is untracked at review time. I also checked FA/15 §5(2), the C_cop scope in `docs/results-registry.md`, and the approximate-root entries in `docs/route-ledger.md`.

Set `U=u^2+f`, `H=U^2+u`, `P=H^2+U`, `Q=H`. The chain-rule Jacobian calculation gives
`J_(f,u)(U,H)=1`, `J_(U,H)(P,Q)=1`, hence `J_(f,u)(P,Q)=1`. The triangular inverse is `U=P-Q^2`, `u=Q-U^2`, `f=U-u^2`; substitution in both directions verifies a polynomial automorphism and all four inverse identities. The u-degrees are `(2,4,8,4)` for `(U,H,P,Q)`. Thus `H` is the monic quadratic approximate root of `P` in `u`: it has degree four and `P-H^2=U` has degree two. The residual pair has `J_(H,U)=-1` and u-degrees `(4,2)`, with gcd two. The proposed automatic replacement `(H,Q-H)` is `(H,0)` and has zero Jacobian. The lawful target shear `(P-Q^2,Q)=(U,H)` has Jacobian one and degrees `(2,4)`.

This refutes FA/15 §5(2)'s unqualified automatic inference that taking an approximate root and a “residual” automatically supplies a coprime-u-degree Keller pair to which C_cop applies. In this control, the natural approximate-root companion `Q-H` vanishes; the square-error residual `P-H^2` instead gives a Keller pair whose degrees are not coprime. It also shows that the lawful target shear can restore a Keller pair without making its u-degrees coprime. This is an exact tame control, not a noninvertible example.

The control does **not** refute a lemma whose hypotheses include noninvertibility or the exact row-8c markings, nor a specified transformation proving preservation of the Keller determinant and a strict descent in the reduced source degree. It does not refute the full coupled odd-Magnus route. The chart-scoped Theorem T and its composite-degree residual remain open; the control is not in that marked chart. No first bad bridge occurs in the displayed calculations; the scope boundary is the additional hypothesis any stronger transfer must use.
