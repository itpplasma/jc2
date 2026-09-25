# Independent Luna Max review: finite-contact complement

25 September 2026. **VERDICT: PASS WITH SCOPE — INDEPENDENT-PASS-WITH-SCOPE.**

Reviewer: `gpt-5.6-luna`, reasoning effort `max`, separate Codex thread `01a0d680-b842-7a32-b2a5-d461398c823f`. The candidate remains the uncommitted, add-only result pinned below.

**REVIEWED SCOPE:** Under the one unchanged hypothetical Keller pair and full finite normalizer, the exact `d=0` source chart and two distinct actual missing primes, the reviewed order-three/full-J data, Chau's same-frame degree pair, and an actual active `Γ₃ ≠ Γ` with finite contact on `Γ`, the local contact adapter and conditional `μ` lower bounds.

**FIRST BAD BRIDGE:** None inside that conditional claim. The first remaining source-level gap is bounding `μ` or the complete actual-prime/contact/norm/infinity/RH data, or excluding the all-at-infinity critical-level profile. The result does not force finite contact.

**EVIDENCE:** For a fixed smooth branch pair `(γ_r,η_j)`, full-J expansion makes `H` a unit and gives `m e_b=3ℓ_b`; restricting the target branch factor to `M_i` gives `Σℓ_b=m`, hence `Σe_b=3`. This applies separately to the two smooth branches at a node. At a cusp, the same coefficient comparison gives `H|_{M_i}=−w²U_i/3`, so `r_b=ord_b(H)≥1` and `m e_b=3ℓ_b+r_b`. Summing gives `Σℓ_b=m`, `m(Σe_b−3)=Σr_b`, and `Σe_b≥4`.

The degree argument fixes one normalization point `η_j` at a time. A single `δ_B` is at least the sum of marked ramification indices at that same fiber; marks at different `η_j` are different fibers and do not permit reuse of `δ_B`. With both distinct `M_i` lifts and a separate active missing prime, this gives `μ≥7` at a smooth point, `μ≥13` at the node, and `μ≥9` at the cusp. All contact-marked primes are retained with `ε_B=1`; the added missing-prime unit is distinct.

Both controls check by exact substitution. In the smooth control, `g(z²,z³−z)=−4z⁴`, with generic recovery `z=Y/(X−1)`, so the finite contact is a smooth tangency of order 4. In the node control, `g(z²−1,z³−z/2)=z²/4`, with generic recovery `z=Y/(X+1/2)`, so the only finite contact is the node and each nodal branch is transverse. The displayed curves are distinct irreducible cubics; each projective closure has the sole smooth infinity point `[0:1:0]`. Bézout gives total intersection 9, leaving infinity multiplicities 5 and 7 respectively. These are target-curve controls, not Keller sources.

The complete ledgers keep the separate `μ=Σ εδ` and signed norm `ord N(xy)=Σδa` sums (the two `M_i` give degree 6 and signed norm `+2`); every other actual prime remains. Equation (10) retains all finite actual-prime and exceptional terms, the projective ledger retains every infinity/boundary/exceptional term, and RH retains marked, other finite, and infinity ramification. No residual term is bounded or dropped.

**REPLACEMENT ARGUMENT:** None required within the stated conditional claim.

**CONDITIONAL SUFFIX THAT SURVIVES:** The branchwise smooth/node and cusp identities and the `7/13/9` lower bounds, with the hypotheses above. If `μ=6` is independently imposed, finite contact is excluded; no unrestricted `d=0` exclusion follows.

**UNNECESSARY DEPENDENCIES:** The complementary no-finite-contact result is needed only to describe that separate case; it is not a premise of the finite-contact calculation.

**NON-CLAIMS:** No Keller source is constructed; the two polynomial curve controls do not realize a source. No unrestricted `d=0`, row-8c, or JC2 conclusion is established.

**REOPENING CONDITION:** Supply an actual-source bound on `μ` or the complete marked/residual/infinity/RH data, or directly exclude the critical-level profile when there is no finite contact.

## Independent Luna Max assessment (verbatim)

**PASS WITH SCOPE.**

Under the stated actual-source hypotheses—one unchanged \(d=0\) Keller pair, distinct \(M_0,M_1\), the smooth charts \(U_i\), degree-one maps \(M_i\to\widetilde\Gamma\), an actual active \(\Gamma_3\ne\Gamma\), and a finite contact \(q\)—the finite-contact adapter is valid. It proves no unrestricted \(d=0\), JC2, or source-existence conclusion.

For each smooth branch \(\gamma_r\) (including either branch at a node), the reduced local \(\eta_j\)-factor restricts to \(M_i\) with order \(m_{rj}\). Every resulting prime \(B\) is retained: \(B\cap U_i\neq\varnothing\), while \(U_i\setminus X=M_i\), so \(B\neq M_i\) implies its generic point lies in \(X\). Hence \(\epsilon_B=1\), and
\[
\sum_b\ell_b=m.
\]

At a smooth branch, \(\operatorname{ord}_{M_i}(g\circ\pi)=3\) gives
\[
v\circ\pi=t^3H.
\]
Using \(\pi^*(dX\wedge dY)=U_i t^2dt\wedge dw\) and \(u_w\neq0\), the \(t^2\)-coefficient forces \(H\) to be a unit at the lift. Therefore
\[
m e_b=3\ell_b,\qquad \sum_b e_b=3.
\]
This applies separately to both node branches. The node lifts are distinct because normalization separates the two branches, and the \(M_0,M_1\) lifts are distinct by the stated source-chart separation.

At the cusp, with \(u=s\), \(v=V/\lambda\), and \(u=w^2,v=w^3\) on \(M_i\),
\[
v^2-u^3=t^3H.
\]
From
\[
du\wedge d(v^2-u^3)=2v\,du\wedge dv
\]
and the same pullback form,
\[
H(0,w)=-\tfrac13 w^2\times(\text{unit}),
\]
so \(H\) vanishes to exactly order two along \(M_i\). For every branch \(b\),
\[
m e_b=3\ell_b+r_b,\qquad r_b=\operatorname{ord}_bH\ge1,
\qquad \sum_b\ell_b=m.
\]
Thus, with \(E=\sum e_b\), \(R=\sum r_b\),
\[
m(E-3)=R,\qquad E\ge4.
\]

The degree counts are correctly fiberwise. For one fixed normalization point \(\eta_j\), marked points on a common \(\widetilde B\) are distinct, so \(\delta_B\) is at least the sum of their ramification indices. One must not reuse the same \(\delta_B\) for another \(\eta_j\). Hence:

- smooth point: \(2\cdot3\) marked units, plus one separate active missing-prime unit, so \(\mu\ge7\);
- node: \(2\cdot2\cdot3\) marked units, plus one, so \(\mu\ge13\);
- cusp: \(2\cdot4\) marked units, plus one, so \(\mu\ge9\).

The marked primes are retained and have \(\epsilon_B=1\); the additional active missing prime is a distinct actual prime.

The target controls check exactly:

- \(\nu_3(z)=(z^2,z^3-z)\) gives \(g\circ\nu_3=-4z^4\): one smooth tangency of order \(4\), hence infinity contact \(9-4=5\).
- \(\nu_3(z)=(z^2-1,z^3-z/2)\) gives \(g\circ\nu_3=z^2/4\): contact only at the node, with each nodal branch transverse, hence infinity contact \(9-2=7\).

These are curve-level controls only, not Keller sources.

The ledgers retain all required terms:
\[
\mu=\sum_{C\mid\Gamma}\epsilon_C\delta_C,\qquad
\operatorname{ord}_\Gamma N(xy)=\sum_{C\mid\Gamma}\delta_Ca_C,
\]
with \(M_0,M_1\) contributing \(6\) to the degree sum and \(+2\) to the signed norm sum. Over \(\Gamma_3\),
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B,\qquad
\operatorname{ord}_{\Gamma_3}N(xy)=\sum_{B\mid\Gamma_3}\delta_Ba_B.
\]
No \(\epsilon\)-factor belongs in the norm identities, and all remaining \(a\)-terms remain signed.

The finite divisor identity retains both \(3I_{M_iB}\) terms, every other actual prime over \(\Gamma\), and every finite exceptional term. The projective identity retains every infinity/boundary/exceptional contribution, and RH retains marked, other finite, and infinity ramification. No term is silently discarded.

There is no bad bridge within this conditional theorem. The first remaining same-source gap is global: nothing here forces a finite contact, caps \(\mu\), bounds the residual actual-prime/contact/norm data, or excludes the all-at-infinity critical-level profile. Thus the result remains strictly source-conditional and does not imply unrestricted JC2.
