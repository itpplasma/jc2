# Independent Luna audit: ROW8C connector-class ambiguity

**VERDICT: PASS (`INDEPENDENT-PASS-WITH-SCOPE`).** The frozen packet proves
that endpoint data and the complete finite-source lift do not determine the
based relative class in the full complement. This is an evidence-boundary
theorem conditional on an actual source and the producer hypotheses. It is
not a no-go for an independently prescribed source-compatible geometric tube.

## Freeze and scope

- Base commit `1438fad0608a57f81dfb561c9d7a735971924fc7` exists.
- Recomputed SHA-256 hashes match all 15 listed input files, the result
  (`aecfa45ae1987ff4151ad8b67b19e88a65c1bbf6ce8e317300b370cf6f77112c`),
  and candidate patch (`ec3d921da05f1204c6b719bb27e08618c9e5aff952e6f9e84a8e87b592a4ea0f`).
- The result is reviewed conditional on an actual Keller source in the literal
  split first-free G18 carrier, with the selected active meridian and marked
  cycle hypotheses stated there. No such source is exhibited.

## Proof audit

1. **Finite-order source kernel.** `rho(gamma_j)` is a permutation of the
   finite source fibre, so its order `N_j` is finite and
   `rho(gamma_j^(k N_j))=1` for every integer `k`. Path lifting implies that
   prefixing `tau_prod` by this loop returns every starting sheet to itself
   before the original path is followed. Hence each lift of `tau_k` has the
   same endpoint as the corresponding lift of `tau_prod`. The marked cycle
   length gives `N_j >= e_j > 1`, though only finiteness is needed for the
   kernel assertion.

2. **Full-complement distinction.** The removed irreducible component's
   reduced equation restricts to a map `f_j: U -> C*`. Its winding homomorphism
   takes value `+1` on the specified positive meridian `gamma_j`; the access
   whisker does not change winding. Therefore
   `nu_j(gamma_j^(k N_j)) = k N_j`, nonzero for `k != 0`. This proves the loop
   is nontrivial in the retained `pi_1(U,b)`, regardless of any smaller
   quotient or the full set of other punctures and vertical lassos.

3. **Relative class and endpoint.** In the fixed left-to-right convention,
   `tau_k = sigma_k tau_prod` is endpoint-preserving. The based difference
   between these paths is exactly `sigma_k`; its nonzero winding proves their
   relative classes differ for nonzero `k`. The argument does not infer
   admissibility in a restricted geometric tube class.

4. **Comparison formula.** Inverting the concatenation gives
   `tau_k^(-1) = tau_prod^(-1) sigma_k^(-1)`. Thus
   `c_k = alpha_j tau_k^(-1) = c_prod sigma_k^(-1)` and, using
   `c_prod = gamma_j^(e_j)` and `sigma_k = gamma_j^(kN_j)`,
   `c_k = gamma_j^(e_j-kN_j)`. Its winding differs from that of `c_prod` by
   `-kN_j`, while its monodromy agrees because `rho(sigma_k)=1`. The retained
   frame and conjugation conventions agree with the reviewed G18 interface;
   no relabelling or filling is involved.

## Relation to reviewed G18 interface; novelty

G18 retains the complete based meridians and vertical lassos and states the
comparison identity conditionally when a separate component-tube connector
to the same local meridian is supplied. The reviewed tube-class interface
establishes that G18 does not select that connector's relative class, source
lift, or full marked-divisor braid. The reviewed producer supplies one
endpoint-matched path class. This packet adds the explicit family
`gamma_j^(kN_j) tau_prod`: it is invisible to the entire finite source action
but distinct in the actual full complement, certified by component winding.
That sharpens the interface gap beyond endpoint matching or even full-sheet
lift matching.

The construction is source-compatible as a path ambiguity for every actual
source satisfying the assumptions. It does not show that any altered path is
an admissible geometric tube, that a prescribed tube has nonzero correction,
or that no source can select a unique class through additional geometry. It
therefore is not a true source-compatible no-go for the geometric tube claim.
The exact application bridge still missing is the independently prescribed
tube's relative class (or its full marked trace) and its source lifts on the
labels required by the consumer.

## First gap, nonclaims, and reopening condition

No invalid bridge was found inside the packet's stated evidence-boundary
claim. The first unavailable bridge is from endpoint/full-sheet lift data to
the class of a separately prescribed tube. The packet correctly says its
variants are not asserted to be geometrically admissible.

No actual Keller map, admissible tube, tube inequality, all-`A_*` orbit join,
support/index charge, row-8c exclusion, Q54 identification, or JC2 conclusion
follows. The producer's singleton lift result is not upgraded to all of
`A_*`. Reopen the geometric application when the tube or endpoint-relative
isotopy and its complete marked-divisor trace/lifts are specified in the same
G18 frame; then compute its relative correction and apply the separate
consumer.
