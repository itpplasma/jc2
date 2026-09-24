# Independent review of G10d — actual-source boundary correction

**Verdict: PASS.**

## Reviewed scope

The frozen G10d correction accurately identifies the unsupported degree-one inference in G10c-v2, gives a valid smooth-projection countercontrol to the abstract differential implication, and correctly preserves the narrow G10c formal scalar assignment with `d_E=d_E'=1`. This review does not establish a global compactification realizing the ledger, an actual Keller source, or JC2.

## Frozen inputs

The stated G10d, G10b, G10b-review, G10c-v2, G10c-v2-review, and primary-PDF SHA256 hashes all match the files reviewed. The base commit `eda429d19935a4e1aae6192c3c98057ce0e1236f` resolves. G10b was read from that base; the untracked packets were checked at their listed exact hashes. The primary PDF hash is `a12ff5c987b2a9a6993959a610ef64b9f7cb30345773d815e8bd9854f9b93d82`.

## Evidence

1. **Le–Weber distinguishes the two notions of criticality.** On printed p. 379, the paper first defines “non-equisingular” using a critical point of the restriction `phi|D`, but “strongly non-equisingular” using a critical point of the surface map `phi` on `D` (or a bamboo with at least two vertices). The proposition proof explicitly says its conclusion is a critical point of `phi` itself, “not its restriction.” The Main Theorem's degree-one exclusion is stated only for a *strongly* non-equisingular dicritical. Thus a singleton-bamboo `E` with no surface critical point is outside that degree-one condition even if its restriction is ramified.

2. **The reviewed G10b survivor does not force `deg(P|E)=1`.** G10b establishes that the surface morphism has no critical point on `E`, while `P|E` is nonconstant. These facts do not imply that the restriction is unramified. The separate strongly non-equisingular component `D` required by G10b can satisfy Le–Weber's “at least one strong component” proposition; the Main Theorem then requires `D` to be common dicritical with both restriction degrees at least two. This puts no degree-one or unramifiedness condition on the non-strong `E`.

3. **The degree-two graph is a valid countercontrol for the disputed implication.** The projection `phi:P1_z x P1_t -> P1_z` is smooth everywhere, and the graph `E` of `t -> t^2` is a smooth rational divisor. Its restriction is the degree-two map `t -> t^2`, ramified at zero and infinity. The example refutes the general inference from no surface critical points along a smooth divisor to an unramified/degree-one restriction. As G10d says, it is not a polynomial-pencil or Keller-source realization and does not by itself refute a stronger source-specific theorem.

4. **The G10c-v2 degree-one ledger remains a valid narrow formal assignment.** G10c-v2 chooses the positive integer values `d_E=d_E'=1`; it does not need degree one to be forced in order to exhibit one scalar assignment. The Le–Weber conditions stated in G10b/G10c do not prohibit this value for the non-strong singleton `E` or `E'`. The separate strong common dicritical `D` has degree two under both maps, so the proposition's existence condition and the Main Theorem's degree condition are compatible with the chosen values. The displayed G08 pole, signed-degree, and Euler arithmetic in the frozen G10c-v2 packet is unchanged. This preserves only formal satisfiability of those listed scalar restrictions, not simultaneous geometric realization.

## First bad bridge

In G10c-v2, the sentence “The G10b survivor is noncritical for the compactified P-map on E; in characteristic zero an unramified P1-to-P1 map has degree one” changes “the surface map has no critical point on E” into “the restricted map `P|E` is unramified.” Le–Weber's definitions do not justify that implication. G10d correctly removes it while retaining `d_E` as a free positive integer and treating one as a chosen ledger value.

## Conditional suffix and non-claims

The G10c-v2 scalar ledger survives as a formal assignment at `d_E=d_E'=1`, subject to its already stated conditional dependencies. Neither G10d nor this review proves the ledger is realized on one surface, that all local branches glue, that a polynomial Keller source with the profile exists, or that G09/JC2 is resolved.

## Reopening condition

A degree-one conclusion for `E` would require a separate theorem using additional polynomial-pencil or source-global hypotheses to show that `P|E` is unramified or has degree one. The graph control only rules out deriving it from surface noncriticality alone.
