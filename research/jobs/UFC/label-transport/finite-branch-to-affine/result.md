# Finite target values do not certify affine source membership

26 September 2026. **PRECISE BLOCK.** The four inputs establish multiplicity one after an affine point has been identified; they do not establish that a finite-valued boundary branch is such a point.

## The missing implication

Fix an actual Keller pair and the chosen common resolved completion of its two pencils. At a point (z) on that completion, the statements that (P(z)=p) and (Q(z)=q) are finite are statements about the target coordinates of the extended map. They do not, by themselves, show that the original source coordinates (x,y) are regular at (z). In particular, they do not prove that (z) lies in the embedded original affine plane. A point at source infinity over a finite target value remains possible unless a separate source argument excludes it.

The relevant affine membership test is local to the source coordinates: on the selected model one must establish that both (x) and (y) have no pole at (z), and identify the resulting center with a point of the original affine source. Merely evaluating the extended (P,Q) at (z), or labelling a normalized boundary branch by its finite target pair, supplies neither fact. This result does not claim that such a boundary point occurs for an actual Keller pair; it records that the proposed inference has no proof from finite target values alone.

## What follows once membership is proved

If (z) is independently proved to be an original affine point with (P(z)=p, Q(z)=q), the Jacobian identity makes (P-p,Q-q) regular local parameters. The local intersection length is then one. Likewise, on any affine component (A) of (P=p), (Q|_A) is unramified and its nonempty (Q=q) divisor is reduced. These are exactly the finite-source-unit and nonlinear-certificate results; neither applies to a boundary point solely because its target values are finite.

Thus multiplicity one cannot be applied to the branch until source-affine membership has been proved. The required additional input is a source-valid argument on the fixed compactification that rules out source-infinity points over the relevant finite ((p,q)), or proves regularity of (x,y) and affine membership for each branch under consideration. No such rule is supplied by the four package inputs. The task's falsifier remains open: no actual-source finite-valued boundary branch is exhibited here.

## Scope

This is a precise block on the finite-values-to-affine-membership step, not a counterexample to an actual Keller-source theorem and not a transport result across critical values. It establishes no bound on (k_{D_0}), no T1 divisorwise sign, and no T2 sign-to-degree-one implication. Keep T1 and T2 separate. The ρ=1 chart caveat only blocks an unconditional ρ≥2 assertion and does not settle a positive gap or T1.

## Provenance

Base commit: `8f80d6be36f361b5f86190bea776a5c936a6eca6`. The four package evidence files and UFC_SIGN architecture sections A–B were read at that base. No test, independent review, or promotion is claimed.
