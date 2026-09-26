# Independent Luna Max audit: source-certified connector path class

**VERDICT: PASS (`INDEPENDENT-PASS-WITH-SCOPE`).** No invalid bridge appears in the claimed path-class theorem. The universal ROW8C connector question remains open.

## Frozen inputs and reviewed scope

Fresh reviewer: `gpt-6-luna`, maximum reasoning. The candidate result, package freeze, candidate patch, and all 34 files listed as source inputs match their frozen SHA-256 values. The review manifest is `review-freeze.json`.

- Base commit: `ebd55100e6b40901b775978ea914ec3f994b92d2`.
- Candidate result: `860e952d9b868a2ac6fdbcffe6ea1c8ee7d944e1b5ef4092546269219070aa1f`.
- Package freeze: `bf5c8a97bf5fb1e97d75f433ec9a1ada057bbc5044f5917b0fb49d11aff946ec`.
- Candidate patch: `30177f5983e1fe63aa1c1086226396ce7aeae63a28404f6e441f49092a1e7789`.
- Review-input freeze: `cbc5c8b8d6389d7f14809f6052e6c8f7ec2d12c09384802ff2f8424477051039`.

The scope is conditional on an actual Keller source satisfying the frozen split first-free G18 interface, an affordable selected family with nonempty fixed core, and the fixed G18 basepoint/frame. The construction proves a source-lifted path-class relation for one retained sheet. It does not assert that this path class is an independently prescribed component tube.

**FIRST BAD BRIDGE:** none inside that scope. To apply the result to the intended tube requires identifying its relative path class and source lift with the constructed class. Any orbit-joining conclusion further needs a consumer that charges movement on the full protected core.

## Evidence

1. **Same endpoint and fixed frame.** With G18's path-concatenation convention, `tau_j = gamma_j^(-e_j) alpha_j` is a path from the fixed `b` to the same circle point as `alpha_j`. The initial loop lifts from `b_s` back to `b_s` because `e_j` is the actual marked cycle length containing `s`; the remaining lift of `alpha_j` ends at the same marked point `q_s`. Cancellation gives `c_j = alpha_j tau_j^(-1) = gamma_j^(e_j)` in the unchanged based frame. The component equation for the branch hit by `m_j` defines a map `U -> C*` with winding one on the positive meridian, so `c_j` has winding `e_j > 0` and is nontrivial in `pi_1(U,b)`.

2. **G18 tube clause.** G18 gives its conjugation identity conditionally for a *separate component-tube connector* to the same local meridian. It does not select that connector's endpoint, relative class, source lift, or marked braid. The constructed `tau_j` is a valid endpoint-matched path class; the frozen sources do not identify it as that independently intended tube. For this chosen class, the general connector identity and `c_j=gamma_j^(e_j)` do imply `tau_j m_j tau_j^(-1)=gamma_j`, without claiming tube admissibility.

3. **Source filling and exceptional points.** The two lifted paths end at `q_s`, so their concatenation is a closed loop at `b_s` in the original `A^2`; simple connectivity supplies a disk with this boundary. The singular and intersection set of `D`, together with the finite `P`-critical sets on nonvertical components, is finite. Since a Keller map is quasi-finite, its preimage is finite. The boundary avoids that set and `E`; a relative perturbation can avoid the finite exceptional preimage and be transverse to the smooth branches of `E`. The resulting compact discrete intersection set is finite, and etaleness carries transversality to the target. Vertical components remain in the full complement and their meridians are retained. The argument does not expand these local factors into a reduced word in G18's finite generator alphabet.

4. **Whisker transport.** Each whisker is lifted from the same base label `b_s` and ends at its disk intersection `z_nu`. Because `F` is a local biholomorphism there, that local sheet extends across the smooth branch of `D`, so its meridian fixes the endpoint label `rho(a_nu)^(-1)(s)`. The frozen left-action convention then gives `rho(a_nu m_nu^(epsilon_nu) a_nu^(-1))(s)=s` factor by factor. This is a certificate on the same base singleton `{s}`; the transported local sheet may differ from one disk puncture to another, and no certificate on all of `A_*` follows.

5. **Fixed-core consumer.** The whole-loop equality `rho(c_j)(s)=s` already follows tautologically from `c_j=gamma_j^(e_j)` and the cycle length. The disk adds the factorwise certificate. Neither it nor connector letters are charged by `(FC)`, which counts the selected local groups. A single added loop fixing `s` cannot make the augmented action transitive. More generally, a transitive augmentation must collectively move every label of `A_*`, so its connector supports must cover `A_*`; joining the `H0` orbits also requires the corresponding total index cost. The candidate supplies neither such all-core movement data nor a consumer charging that cost. Any family made by this construction with the same `s` still fixes `s`.

## Conditional suffix, non-claims, and reopening condition

The surviving theorem is an actual-source conditional: for each Keller source in scope and each chosen `s` in an affordable fixed core, it produces a nontrivial based class with an original-plane filling whose full-complement meridian factors each fix `{s}`. It is not an explicit Keller map or source model. The full-J braid expansion, the seven-sheet census, Q54, and the nodal longitude precedent are not used to prove it.

There is no claim that an actual Keller source in the carrier exists, that the constructed class is the prescribed component tube, that its factors fix all of `A_*`, or that it closes ROW8C, identifies Q54, or implies JC2. No replacement argument is needed for the narrow theorem.

Reopen the prescribed-tube application when its relative path class and source lift are specified in the same frame. Then record its marked filling-disk word in the retained full-complement generators and test every factor on the labels needed by the consumer. A full orbit-joining claim additionally needs a separate bound charging connector support and index across `A_*`.

## Separate supplement status

**No separate supplement was created; none is needed.** The proposed clarifications are already stated in the frozen `result.md` and are included in this audit.
