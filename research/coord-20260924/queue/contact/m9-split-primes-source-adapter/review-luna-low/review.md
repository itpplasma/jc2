# Independent review: m=9 split-prime source adapter

24 September 2026. Fresh proof audit of the frozen source adapter. I did not consult its author or modify authority files.

## Verdict and scope

**PASS WITH SCOPE.** The claimed implication is valid: under the packet's actual-source completion and full-J hypotheses, any actual finite-normalizer prime whose strict transform meets either marked (M_i) has (r_C\ge3), hence generic divisorial index \(\epsilon_B\ge4\). If both reviewed split slots are realized by two distinct actual primes, each with residue degree three and its indicated marked incidence, the generic-DVR degree formula gives \(\mu\ge24\).

This is only a necessary bound on that conditional two-prime profile. There is no \(\mu<24\) bound in the frozen inputs, no actual realization of either slot, and no m=9 or JC2 exclusion.

## Freeze verification

Base commit `8c323cc2c1ef730da32a274d1510796bc0b1d03` exists, and the candidate is absent there as expected for this add-only packet. The candidate SHA-256 and worktree content digest both match `0e3913c543b49c803995f2d6fad7e5aac260b6000fc08d091a514d72d88c4aec`; the candidate patch and worktree patch hashes match `94b6145dc97f02a3ee1cee84b01a3d05573455540a0c0d265a3304dc6bbf507e`. The patch contains one new file and no deletions. All 13 listed dependency files match their frozen SHA-256 values, including the independently reviewed split ledger, paired-incidence source-tree result, source-boundary correspondence, full-J identity, all-root incidence, multichart gluing, and marked-prime divisor-order result.

## Blowup-history reconstruction

The complete source boundary is obtained by point blowups supported on the original line at infinity. In the common chart, \(E=(t=0)\) has \(\operatorname{ord}_E(dx\wedge dy)=1\). Blowing up either specified smooth point of E creates (M_i); the displayed chart gives \(r_{M_i}=2\). These are actual, distinct source primes.

For a boundary blowup at a smooth point of a component C, writing the form as a unit times (u^{r_C}du\wedge dv\) and using \((u,v)=(x,xy)\) gives new exceptional order \(r_C+1\). At a crossing C,D, writing it as a unit times \(u^{r_C}v^{r_D}du\wedge dv\) gives new order \(r_C+r_D+1\). These formulas account for every allowed center after (M_i) is created. A blowup away from (M_i) creates no new neighbor of it. A smooth-point blowup on (M_i) creates a neighbor of order (2+1=3). A blowup at (M_i\cap E) inserts a neighbor of order (2+1+1=4). A blowup at (M_i\cap D), where the induction gives (r_D\ge3), inserts one of order at least (2+3+1=6). Subsequent centers repeat the same alternatives. Thus every later neighbor other than E has form order at least three.

In the final SNC boundary, meeting (M_i) means being its neighbor. The strict transform of an actual prime over affine \(\Gamma_3\) is not (M_i), whose image is \(\Gamma_i\), and cannot be E because the generic target-coordinate orders there are \((-2,-3)\), whereas an affine-target prime has nonnegative orders of P and Q. No older strict transform other than E can become adjacent to (M_i): it was disjoint from the creation center, and point blowups cannot make disjoint strict transforms meet. Therefore any actual \(C_B\) meeting (M_i) is among the later exceptional components covered by the induction, proving \(r_{C_B}\ge3\). This uses the full stated same-source blowup history and includes smooth centers, crossings, and centers away from (M_i).

## Full-J identity and per-prime cost

At the generic point of (C_B), let f be a reduced local equation for smooth generic \(\Gamma_3\), and use the packet's \(\Omega=dx\wedge dy=\bar F^*(dP\wedge dQ)\) convention. The chain rule is
\[
d(f\circ\bar F)\wedge d(g_i\circ\bar F)
=(\{f,g_i\}\circ\bar F)\,\Omega.
\]
The restriction of \(g_i\) to \(\Gamma_3\) is nonconstant in characteristic zero, so its tangent derivative, equivalently the bracket at the generic smooth point, is nonzero. Its order along \(C_B\) is zero. If \(f\circ\bar F=t^aU\) at the generic divisor point, the left side has exact t-order \(a-1\); the right side has order \(r_C\). Hence \(a=r_C+1\). The coefficient a is the order of the reduced generic branch equation in the finite-normalizer DVR, namely \(\epsilon_B\). This checks the convention and gives \(\epsilon_B\ge4\), without conflating it with the residue ramification \(e_b(q_B)\) along the curve normalization.

## Two-slot ledger and degree sum

The frozen equation ledger has \(Z_0\) with one double root and two simple roots, and \(Z_1\) with four simple roots; the sets are disjoint. Each slot is a separate degree-three map, \(z=a+u^3\) or \(z=b+v^3\), and therefore contains the full fibers over both root sets. Recounting gives B0 fiber counts 7 and 12, B1 counts 9 and 10. The complete contact sums in each slot are 12 over each set: the double-root contacts contribute 6 over its three preimages, the marked simple fiber contributes 3, and every other simple preimage contributes its full residual contact 1. No contact is moved across slots.

The all-root RH entries also retain the marked finite branch point, the finite branch point outside the indexed root set, and infinity separately. For B0 the finite plus infinity ramification is (2+2=4); for B1 it is (2+2=4), each equal to (2\delta-2). The displayed union equations count the finite branch value once, place it in the other index's finite-out term when appropriate, and retain the infinity term. These are separate per-prime equations, not a pooled budget. The preceding source-tree review rules out one actual B carrying both marked M incidences; the split hypothesis explicitly uses two distinct actual primes. Thus the two terms below are distinct valuations, with no overlap or double count.

For the finite separable extension over the generic DVR of \(\Gamma_3\), the degree formula is
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B f_B,
\qquad f_B=[\kappa(B):\kappa(\Gamma_3)]=\delta_B.
\]
The two hypothesized actual primes contribute separately \(3\epsilon_{B_0}+3\epsilon_{B_1}\ge12+12=24\). Every other prime contributes a nonnegative term. This is the claimed necessary bound and supplies no upper bound on \(\mu\).

## First unsupported bridge and surviving suffix

There is no bad implication inside the conditional adapter. The first unsupported bridge for any unconditional source conclusion is the transfer from two abstract curve-ledger slots to two distinct actual finite-normalizer primes with the specified degree-three maps, the marked (M_i) incidences, and the full listed root-by-root \((\rho,T,\beta,k)\) data. The source-tree result only forbids both marks on one prime; it does not rule out marks on different primes or establish that either slot is realized.

**CONDITIONAL SUFFIX THAT SURVIVES:** If those two actual primes and incidences exist, each has \((\delta_B,\epsilon_B)=(3,\ge4)\), forcing \(\mu\ge24\). The complete root/contact/RH ledgers remain valid as equation-level constraints. An independent bound \(\mu<24\) would exclude this exact split profile; absent that bound, it remains undecided.

**NON-CLAIMS:** No source admission, prime realization, m=9 exclusion, actual Keller-pair construction, all-root tripling theorem, or JC2 result. No local residue index is identified with the generic divisor index.

**REOPENING CONDITION:** Re-audit if the source completion permits centers off the full boundary, the marked (M_i) are not the stated first exceptional divisors over distinct smooth points of E, the source Jacobian/form-order convention changes, or the generic-normalizer prime correspondence or complete split ledger changes. To strengthen the conclusion, supply actual two-prime incidence data or an independent upper bound for \(\mu\).
