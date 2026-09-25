# Independent integration audit: m=7 marked-incidence cross-ledger

**VERDICT: PASS, WITH SCOPE.** The coefficient-three restriction and the full-normalizer divisor restriction compose as claimed on the frozen actual-source carrier. They give an aggregate upper bound for marked contact and a resulting lower bound for the complete cubic residual. They do not give an upper bound for that residual. This review does not independently audit the separate line trichotomy.

## Freeze verification

- Candidate `result.md` SHA-256: `3c743f12f7145b33ff229a6b33f721b05823be6febebb0d2eed00722414d8a24`, matching `freeze.json`.
- Frozen base commit `99e6908c17286b38e0cc497e09fe5fe709efb00a` exists.
- Every listed worktree input and frozen output hash matches. The reconstructed sorted-output patch digest is `825a5f06b68105f8212c4b53b95092f099b16b1ef955a056041a0db0799dea2a`, matching the freeze.
- The two authority hashes, read at the frozen base commit, also match.

## Integrated argument

Fix the stated actual Keller source, full finite normalizer, actual missing primes $B\to\Gamma_3$, and actual marked primes $M_i\to G_i=V(g_i)$. Keep the target curve distinct from both $G_i$. On a common smooth resolution all divisors below are complete total transforms; this is needed both for nonnegativity and for the equalities.

### 1. Local coefficient restriction

At a finite point (b\in\widetilde B) above \(\xi\in\widetilde\Gamma_3\), the restriction of (g_i\circ\pi\) to the normalized branch of (B) has order (s_bm_i(\xi)), where (s_b) is the curve-map ramification index and (m_i(\xi)=\operatorname{ord}_\xi(g_i\circ\nu_3)). The marked component has coefficient three because \(\operatorname{ord}_{M_i}(g_i\circ\pi)=3\). Its contribution is (3\iota_{iB,b}). Every other component of the total divisor contributes its coefficient times its local intersection order; these are exactly the retained-prime, other-missing-prime, and resolution-exceptional terms collected in \(\tau_{iB,b}\). They are effective and nonnegative. Thus

\[
s_bm_i(\xi)=3\iota_{iB,b}+\tau_{iB,b},\qquad \tau_{iB,b}\ge0.
\]

This accounts for every term in the restricted divisor, including branches at conductor or bad points when computed on the common resolution. For $s_b=1$, nonnegativity gives $0\le\iota_{iB,b}\le\lfloor m_i(\xi)/3\rfloor$. In particular, a simple or double zero has zero marked contact. This is a coefficient restriction; it does not assign the zero to another particular component.

### 2. Restricting the complete target divisor

Let (H_\Gamma=0) define \(\Gamma_3\). Its full pullback on a common smooth resolution is

\[
\operatorname{div}(H_\Gamma\circ\pi\circ r)
=\sum_{Z\mid\Gamma_3}\rho_Z\widehat Z+\sum_Ec_EE,
\]

with every retained and missing prime (Z), and every resolution exceptional (E), included. Restricting to \(\widehat M_i\), the normalization of (M_i), gives

\[
d_i=\sum_{Z\mid\Gamma_3}\rho_Z I_{iZ}+\sum_Ec_E(E\cdot\widehat M_i).
\]

Here the target restriction (H_\Gamma|_{G_i}\) has affine zero-divisor degree (d_i=\deg(g_i\circ\nu_3)). Pullback along (M_i\to G_i) multiplies this by its function-field degree (f(M_i/G_i)). The actual carrier has (f(M_i/G_i)=1), so the right side is (d_i). Normalization branches give the same intersection length at singular target points. No component is restricted separately on a singular (Y); the identity is on a resolution. All terms are nonnegative. Keeping only the missing-prime terms yields

\[
\sum_{B\ \mathrm{missing},\ B\to\Gamma_3}\rho_BI_{iB}\le d_i.
\]

The residue-degree factor is essential in the general formula: it is (f(M_i/G_i)d_i), not always (d_i). In the frozen actual source it is one. The upper estimate (d_i\le6n-1) follows from the frozen target degrees \(\deg p=2n,\deg q=3n\): in (g_i(p,q)), the degree-(6n) terms of (q^2) and \(\lambda^2p^3\) cancel by the common leading-coefficient ratio, leaving degree at most (6n-1). Since (g_i\) does not vanish identically on \(\Gamma_3\), this bounds its zero-divisor degree.

The restriction is affine and finite. It does not absorb source or target poles at infinity; the full pole divisors remain separate in any projective comparison.

### 3. Marked aggregate and residual direction

Since each \(\rho_B\ge1\) and each (I_{iB}\) is a nonnegative integer,

\[
\sum_B I_{iB}\le\sum_B\rho_BI_{iB}\le d_i,
\qquad I_{iB}\le\left\lfloor d_i/\rho_B\right\rfloor.
\]

Combining this with the complete per-prime cubic ledger

\[
\delta_Bd_i=3I_{iB}+T_{iB}
\]

gives

\[
T_{iB}\ge d_i\delta_B-3\left\lfloor d_i/\rho_B\right\rfloor,
\qquad
\sum_BT_{iB}\ge d_i\left(\sum_B\delta_B-3\right).
\]

The second inequality follows by summing the ledger and using $\sum_BI_{iB}\le d_i$. If its right side is negative, it is only a vacuous lower bound. These inequalities constrain the residual from below; the marked-contact cap cannot be reversed to give a lower bound on $I_{iB}$, so it supplies no upper bound on $T_{iB}$.

The identity and inequalities are compatible with every sign of (a_B=v_B(xy)). Neither the affine restriction nor this combination drops or reassigns signed terms in the separate Jacobian/CAP ledgers. In the aggregate normalizer identity, retained-prime and \((\rho_B-1)\delta_B\) terms remain explicit; they cannot be silently folded into (T_{iB}). Infinity, conductor, and resolution-exceptional contributions likewise remain in their stated ledgers.

## Line-trichotomy boundary

The packet's separate assertion at a line point—(\min(\operatorname{ord}_b h_0,\operatorname{ord}_b h_1)=1) for the stated unramified point with (P_B=x_*\) and (R(Q_B)=0)—is not independently established by this cross-ledger audit. Conditional on the previously reviewed scheme identity, it gives the stated consequence: for an output with order one, the local coefficient-three equality forces \(\iota_{iB,b}=0\) and \(\tau_{iB,b}=1\); the divisor restriction then places the unit target intersection in another prime or an exceptional/retained term. The present argument does not reprove the scheme identity, the full two-output trichotomy (including double-root cases), or any same-point branch-label correspondence with the completed fibre.

## Proof-audit record

**REVIEWED SCOPE:** Integration of the local coefficient restriction, the complete affine restriction to (M_i), the marked aggregate bound, and its combination with the per-prime cubic ledger, under the frozen actual m=7 carrier and cited reviewed premises.

**FIRST BAD BRIDGE:** None in this integration. The inference stops at a lower bound for $T_{iB}$; no upper bound is claimed.

**EVIDENCE:** Complete effective total transforms on a common smooth resolution; \(e(M_i/G_i)=3\), \(f(M_i/G_i)=1\); degree-one pullback of the affine target intersection; \(\rho_B\ge1\); and the exact ledger \(\delta_Bd_i=3I_{iB}+T_{iB}\).

**REPLACEMENT ARGUMENT:** Not needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** The source-valid marked restriction, its (d_i\le6n-1) specialization, and the displayed residual lower bounds survive at the stated affine finite scope.

**UNNECESSARY DEPENDENCIES:** The signed CAP inequality and Wronskian formula are not needed to prove this cross-ledger restriction. They remain separate complete-source identities and are not modified here.

**NON-CLAIMS:** No upper bound on $T_{iB}$, no evaluated incidence table, no independent line-trichotomy proof, no projective infinity bound, and no m=7 parent or unrestricted JC2 closure.

**REOPENING CONDITION:** An upper bound on (T_{iB}) needs additional same-source information, such as a lower bound on marked allocation or a complete componentwise census of all non-(M_i) divisor terms, with signed, exceptional, conductor, and infinity contributions retained.
