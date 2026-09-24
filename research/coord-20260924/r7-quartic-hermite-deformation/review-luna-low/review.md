# Independent Luna Low review: quartic Hermite deformation

Date: 2026-09-24.

## Frozen inputs

- Base commit: `e39a9f6f4b80f6e6ba16d90effbc9971315e6e80`.
- Candidate proof SHA-256: `3993d7a9c0fa7e3bc869d7f52ff1632c97aa1090dd02160a7064900fdeba2241`.
- Candidate patch SHA-256: `e0534c14cef65b131a4badf47b462c79f3390ee609e312482573a50db7e8eec0`.
- Both hashes match the supplied freeze record. The review was made against the frozen proof, not later edits.

## Verdict

**PASS WITH SCOPE.** The degree-bounded Hermite deformation produces, under the stated hypotheses, arbitrarily small perturbations preserving the three specified cusp types and having only transverse double points as other finite singularities. The marked F4 complement quotient and its actual-source factorization also follow under the stated local-contact and branch-separation hypotheses. No Keller source admission to this quartic carrier, and no quartic full-complement fixed-point inequality, is proved. Thus this is a producer plus a conditional source consumer, not an R7 or JC2 closure.

## Reconstructed producer

Writing `n=s-D`, the hypothesis gives `n>=3`, so `H={h:deg h<=n}` surjects onto arbitrary first jets at any two distinct regular parameters by cubic Hermite interpolation. Multiplication by `R` is an invertible triangular map on each such jet pair because `R` is nonzero there. The two nontransversality equations use independent value and derivative coordinates, hence impose codimension two over the one-dimensional regular collision curve. Their incidence projects into a proper closed subset of `H`.

For triples of distinct regular parameters in one `p`-fibre, the configuration is finite over the `p`-line and has dimension at most one. Since `n>=3`, evaluations at the three points are independently prescribed; equality of their three `q_h` values imposes two conditions. Triple images are therefore excluded on another proper closed subset. There are finitely many other parameters over each of the three critical values. At each such regular parameter, `R(t)!=0`; varying the constant term of `h` moves its image value while leaving `q_h(c_i)` fixed, so cusp collisions are avoided by finitely many proper affine hyperplanes.

The prescribed vanishing orders of `R` preserve the jets through order `2a_i+1` in the local Morse coordinate, including the nonzero first odd coefficient. This fixes the analytic `A_(2a_i)` type. At every other finite collision the nonzero slope difference gives an ordinary node. The degree-s coefficient stays nonzero near `h=0`. A non-birational map would give a one-dimensional off-diagonal fibre product; on its regular part both collision equations, including the derivative equation, would hold, contradicting the chosen genericity. Thus the perturbed parametrization remains finite birational. The generic open subset meets every Euclidean neighborhood of zero, which gives the claimed arbitrarily small choices.

The infinity statement is appropriately limited: fixed coprime degrees `(4,s)` give one branch and preserve its characteristic pair. This does not mean the projective curve is smooth at infinity; the verified conclusion concerns finite singularities. Wording such as “nodes elsewhere” should continue to be read in that affine sense, as the proof's final sentence does.

## Marked quotient and source interface

For a contact of two smooth graph branches, a small disk around that pair avoids the other two fibre points. In its based pair frame the local braid is a conjugate of `sigma^(2n)` in the embedded `B2` subgroup of `B4`; a small generic perturbation replaces it by `n` simple nodes with the same boundary braid. The reviewed trigonal B2 calculation applies in this embedded subgroup: each node adds the pair commutator, and imposing that commutator makes the entire even-pair braid action trivial. With the same external connector, the nearby full affine group is the old group modulo the normal closure of these based pair commutators. Disjoint pair disks handle distinct pairs over the same `x`-value; absence of a triple point ensures the pairs are disjoint. Cusp disks are disjoint because cusp images are isolated. Hence the cusp markings and generic meridian transport in the same F4 frame.

Under the cited actual-source branch-separation contract, the two branch factors at each old smooth contact have disjoint sheet supports. Their based meridians commute, so the old source action kills the added relators and factors through the nearby complement with its image and cusp-subgroup images unchanged. This is a valid conditional suffix; it does not construct the representation from a quartic target curve.

The proposed spanning-tree producer is sufficient if its hypotheses hold: four support-w meridians generate the action, each of the three cusp subgroups is the based pair subgroup for one tree edge, and each edge support is the union of its endpoint meridian supports. The tree union bound gives `mu <= sum_e |A_e|-2w = w+sum_e delta_e`, hence the required defect inequality. The missing premise is precisely such a source-compatible common F4 frame and edge assignment (or another quartic full-complement inequality). Neither the deformation nor the cited trigonal theorem supplies it.

## Review fields

**REVIEWED SCOPE:** The quartic Hermite interpolation producer, finite singularity classification, F4 contact-to-node quotient, and the stated conditional branch-separation consumer.

**FIRST BAD BRIDGE:** None in that scope.

**EVIDENCE:** Jet surjectivity follows from `deg h>=3`; pair and triple bad incidences have codimension at least one after allowing their one-dimensional parameter spaces; cusp-value collisions are finitely many proper hyperplanes. The quotient uses the same embedded B2 Artin action as the reviewed trigonal argument, with pair disks and fixed connectors in F4.

**REPLACEMENT ARGUMENT:** None needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** A hypothetical actual Keller source in this exact carrier, satisfying the imported branch-separation contract, yields an action of the quartic nodal complement with unchanged transitivity, cusp data, and generic meridian support. It is excluded if a marked full-complement theorem proves the required defect inequality for that action.

**UNNECESSARY DEPENDENCIES:** No finite search, external literature theorem, or bounded computation is needed for the interpolation producer. The topological suffix needs the reviewed B2 quotient calculation and the stated actual-source branch-separation result.

**NON-CLAIMS:** The projective curve can remain singular at infinity. No actual Keller source is shown to enter this quartic carrier. No quartic FF/common-frame theorem or R7/JC2 conclusion follows.

**REOPENING CONDITION:** Reopen if the fixed-jet coefficient space is changed, the claim includes projective smoothness at infinity, or a source application asserts quartic frame acquisition or an FF inequality without a separate proof.
