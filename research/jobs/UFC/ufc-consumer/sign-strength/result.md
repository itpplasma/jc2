# UFC_CONSUMPTION: the sign threshold and the surviving degree profile

**Disposition: scoped no-go for replacing the sign by the available degree bound.**

## Exact threshold

On each target-polar divisor $E\in H_P$, the reviewed source identity is
$$
 v_E((P_x,P_y))=q_E-M_E,\qquad M_E=\max(-v_E(x),-v_E(y));
$$
symmetrically $v_E((Q_x,Q_y))=p_E-M_E$ on $H_Q$. Thus the minimum uniform source statement that supplies G09 is
$$
 v_E((P_x,P_y))\le 0\ (E\in H_P),\qquad
 v_E((Q_x,Q_y))\le 0\ (E\in H_Q).
$$
Equivalently, $q_E\le M_E$ and $p_E\le M_E$ divisor by divisor. Equality is allowed: no strict negative bound is needed. A single positive order leaves a failed target-polar inequality, which a generic direction cannot repair. G09 then supplies the signed UFC consumer's nonnegative-floor form; this sign step alone is not the terminal global contradiction or a JC2 proof.

## Why the weaker bound leaves the survivor

The reviewed $xy$-floor only gives $q_E\le\alpha+\beta$. If G09 fails, it yields
$$
0<\delta=q_E-M_E\le\min(\alpha,\beta),\quad q_E\ge M_E+1\ge2.
$$
This is a lower bound on the pole order, not the needed upper bound $q_E\le M_E$; it permits positive gradient order. In the reviewed G10c formal ledger, $\alpha=\beta=3, q_E=4, M_E=3, \delta=1$, with $k_E=-5$. The separate strong common dicritical $D$ has both restriction degrees two and $k_D=1$; the chosen $d_P(E)=d_Q(E')=1$ gives the displayed compatible scalar ledger at $\mu=4$. The corrected review expressly treats these degree-one values as a formal specialization, not as forced values or a global realization. In particular, neither $q_E\ge2$ nor a degree estimate that permits this specialization excludes the complete G10 profile at the level of the reviewed conditions.

This is a no-go only for deriving exclusion from the cited identities and scalar ledger: it is not an actual Keller-source counterexample. A restriction-degree theorem or global compatibility result could still eliminate the profile, but the reviewed G10b/G10d controls supply neither. The useful next discriminator is therefore a source-valid positive-gradient-order exclusion (or a global theorem that rules out this entire survivor), rather than another lower bound on $q_E$.

## Evidence and limits

- G10 exact identity and its independent review: `research/coord-20260924/strategy-execution/G10-actual-source-polar-sign/{result.md,review-luna/review.md}`.
- Actual-source G10b survivor and review: `research/coord-20260924/strategy-execution/G10b-boundary-gradient-adapter/{result.md,review-luna/review.md}`.
- Degree correction and reviewed scalar specialization: `research/coord-20260924/strategy-execution/G10d-actual-source-boundary/{result.md,review-luna/review.md}` and `research/coord-20260924/strategy-execution/G10c-leweber-residual/{result-v3.md,review-luna-v3/review.md}`.

The cited reviews pass only with scope. No actual Keller source realizing the scalar ledger, no G09 conclusion, and no UFC_CONSUMPTION/JC2 contradiction is established. `docs/repo-atlas.md` is absent in this checkout.
