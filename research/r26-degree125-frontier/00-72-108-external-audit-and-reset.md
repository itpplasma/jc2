# R26 — external `(72,108)` audit and frontier reset

18 September 2026. Terminal verdict: **OPEN**.

This note records a literature/reproducibility delta that was absent from the current R25 dashboard. It does **not** promote an external result to `PROVED HERE`, and it does not claim JC2. The useful consequence is strategic: the live `g=36`, `(r,s)=(2,3)` source-passport campaign should no longer be treated as the best first target.

## 1. Primary 2022 reduction: the surviving sub-125 case is more specific than our old import

The repository had imported only the degree-pair statement from Guccione--Guccione--Horruitiner--Valqui (GGHV), arXiv:2204.14178: below maximum degree `125`, the only unexcluded pair was `(72,108)` up to order.

The primary paper gives more structure. Its small-case table contains two degree-`108` rows:

```text
A0=(8,28), (m,n)=(3,2), max degree 108,
A0=(9,27), (m,n)=(2,3), max degree 108.
```

The `(9,27)` row is discarded in the paper. The remaining `(8,28)` row is reduced in Proposition 4.3 to exactly two Laurent/Newton configurations over characteristic zero. In the notation used by the later exact-certificate work, these are

```text
Case 1:
N(P)=conv{(0,0),(1,0),(8,14),(8,16),(0,8)},
N(Q)=conv{(0,0),(2,1),(12,21),(12,24),(0,12)};

Case 2:
N(P)=conv{(0,0),(1,0),(8,14),(8,16)},
N(Q)=conv{(0,0),(2,1),(12,21),(12,24)}.
```

Thus the current R25 list of five native `u+v=36` packets is an internal necessary-condition list, not five independent published degree-frontier cases. At the published standard-pair level, the only unresolved sub-125 case was the `(8,28)` chain (up to the degree/order conventions and swapping the pair).

## 2. 2026 exact exclusion now exists for both Proposition 4.3 systems

Billel Helali's public artifact `bilLkarkariy/jc2-72-108-exact-certificates` accompanies the manuscript *Exact Computer-Assisted Exclusion of the (72,108) Frontier in the Two-Dimensional Jacobian Problem* and an archival release. Its explicit claim boundary is appropriate: it proves exact characteristic-zero identities for the **transcribed** two Proposition 4.3 systems; the promotion to exclusion of every `(72,108)` Keller counterexample remains conditional on the correctness/exhaustiveness of the GGHV reduction and faithful transcription.

The certificate architecture is unusually checkable:

- Case 2 is killed by an exact unit-ideal identity;
- Case 1 has an exhaustive `s=+c` / `s=-c` split;
- exact identities force the remaining parameter `h` to vanish on any common zero;
- separate exact unit-ideal certificates exclude the `h=0` specialization on both branches;
- the hard identity is stored explicitly and is replayed by a second arithmetic path.

The public replay reports exact zero/unit remainders, not numerical residuals.

## 3. Independent external audit substantially reduces the trust gap

The repository `wstrinz/plane-jacobian-72-108` contains an independent adjudication of Helali's chain. Its recorded verdict is `SUBSUMES`: Helali Case 1 covers its first configuration and Case 2 its second. The audit reports, among other things,

- a full replay on a different platform;
- byte-identical regeneration of the Case-1 descent checkpoint;
- an independent derivation of the first-block residual generators;
- an exact zero-dimensional degree-35 first block;
- direct independent replay of the large hard identity using different arithmetic code;
- independent replay of the three unit certificates;
- a transcription check against the GGHV Proposition 4.3 source;
- explicit checks of the possible loss mechanisms: variable divisions, case completeness, discarded equations, normalization, and layer completeness.

The audit's principal remaining logical dependency is the same one Helali states: the mathematical correctness/exhaustiveness of GGHV Proposition 4.3 itself. Therefore the correct evidence label here is

```text
EXTERNAL-EXACT-INDEPENDENTLY-AUDITED,
CONDITIONAL on the published GGHV reduction.
```

It is stronger than an unaudited preprint claim, but it is not an internal `PROVED HERE` node and has not been replayed by this repository's gate.

## 4. Consequence for the current R25 `(2,3)` campaign

If the published GGHV reduction and the independently audited exact exclusion are consumed, then the degree pair `(72,108)` is impossible. In the standing RNS `(r,s)=(2,3)` sector this removes

```text
g=u+v=36
```

entirely. In particular the five R25 packets

```text
(8,28), (10,26), (12,24), (14,22), (16,20)
```

must not be spent on as the first live degree frontier under that evidence package. Notes 23--24 remain useful controls for the source-degree machinery.

Within the same `(2,3)` sector the next possible gcd is then

```text
g>=42,
```

because `3g>=125`. The inherited native inequalities at `g=42` give exactly

```text
(u,v,e; mu-range)
(10,32,53; 106..116)
(12,30,47;  94..116)
(14,28,41;  82..116)
(16,26,35;  70..116)
(18,24,29;  58..116)
(20,22,23;  46..116).
```

For the narrow first packet `(u,v,e)=(10,32,53)`, the exact generic-line budget is

```text
126 = 6 + C_other + A_inf,
A_inf >= mu+c_inf >= mu+1,
C_other > 0 and is a multiple of 3.
```

Hence for `mu=114,115,116` one necessarily has

```text
C_other=3,
```

so there is exactly one non-selected affine boundary divisor and it has

```text
a_1=f_1=m_1=1,
deg D_1=3,
A_inf=117.
```

At the extremal sheet degree `mu=116`, `c_inf=1`, so the generic target-infinity divisor is unique and

```text
(e_inf,f_inf,a_inf,k_inf)=(116,1,117,118).
```

This is the literal R25 source-degree continuation if one chooses to remain in the `(2,3)` sector.

## 5. But the global degree frontier moves first to `(75,125)`

The conditional exclusion of `(72,108)` raises the degree frontier to maximum degree at least `125`. The published complete-chain census places a degree-`125` Family-F2 candidate at

```text
(deg P,deg Q)=(75,125),
gcd=25,
(r,s)=(3,5),
A0=(5,20),
```

up to swapping conventions. Current public work on this case is still OPEN. Importantly, it identifies a source-level gap rather than merely a large CAS problem: an actual standardized F2 pair has not yet been connected by a proved coefficient/support theorem to the normalized carrier model used by the strongest local obstructions.

A separate public post-freeze calculation reports that the literal `(75,125)` source bracket already reproduces its common-power/carrier recurrence through the first resonance, and that later source bands eliminate some but not all K5 strata. The remaining work is explicitly a source-support/attachment problem plus a finite Hermite/cokernel continuation; no degree-`(75,125)` exclusion is claimed there.

This matches the strongest reusable asset of `itpplasma/jc2`: R23/R24 were precisely about converting local Newton common-prefix information into literal original-ring polynomial/support data without confusing a formal recentering with a legal source move.

## 6. Strategy reset

For unrestricted JC2, the highest-value next mathematical target is therefore **not** another `g=36` source tree. It is to construct or refute the actual-pair-to-source/carrier attachment for the degree-`(75,125)` F2 row, using the repository's native-support and common-prefix machinery as the adapter.

The concrete first tasks are:

1. import the exact published F2 `j=1` chain and all coordinate changes into repository notation, with no extrapolation from the old `(50,75)` calculation;
2. identify the literal toric/source variable and the first five source rows on both sides (our RNS recurrence versus the public F2 source recurrence);
3. prove a typed coefficient map through the first resonance, or locate the first coefficient where the two normalizations cease to agree;
4. consume only original-ring polynomial/support statements after that point; no carrier witness may replace the missing attachment theorem;
5. in parallel, keep the `g=42`, `(2,3)` packet above as a sector-specific fallback, not as the global lowest-degree frontier.

A successful attachment would let the existing exact F2 K5/K7 obstructions act on an actual Keller survivor. A refusal theorem would be equally valuable: it would identify precisely which source coefficient/support condition the normalized carrier omits and provide a new global constraint to feed into either the F2 calculation or RNS.

No polynomial inverse or counterexample is produced here. JC2 remains **OPEN**.
