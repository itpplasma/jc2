# The G18 component-tube class is not selected by the source frame

24 September 2026. **AUTHOR-PROOF; independent review pending.** This is a
focused comparison for `ROW8C_CONNECTOR`. It neither repeats the projection-
lasso/full-J no-gos nor enlarges the seven-sheet census.

## Scope and direct answer

Retain the literal split first-free carrier, `X=P,Y=Q`, complete reduced
nonproper divisor `D` (active and inactive components, including vertical
lines), `U=A^2 minus D`, G18 basepoint `b`, source fibre `Omega`, and its
original monodromy `rho`. Keep the two distinct marked `(e,f)=(3,1)` primes, the
forced third active component in the distinct-image case, every other prime
including index-one primes, and every source-sheet label.

For a selected generic puncture `p_j` on an active component, let `q_j` be
the chosen point of its positive meridian circle used by the G18 access arc
`alpha_j`, with local meridian `m_j` and based meridian
`gamma_j=alpha_j*m_j*alpha_j^(-1)`. An intended tube must determine a relative
class

```text
[tau_j^tube] in Paths_U(b,q_j) / homotopy rel {b,q_j},
```

the induced lift bijection from every marked source label over `b` to its
endpoint over `q_j`, and the full marked-divisor `P`-braid / van Kampen trace
along that path. The trace must retain every puncture and distinguished arc
of every component, all vertical-lasso data, and the source-prime and
sheet-cycle marks. These data would instantiate
`c_j^tube=alpha_j*(tau_j^tube)^(-1)` in the same based full-complement frame.

**The current G18 source does not specify such a tube class.** It gives the
conditional conjugation identity once a separate component-tube path to the
same local meridian is supplied. The source-certified producer therefore
does not prove that its path is that independently intended tube. There is
no actual-tube class in the frozen inputs against which an equality or
inequality can be decided.

## Exact comparison with the constructed path

The reviewed source-certified producer chooses `s in A_*`, takes `e_j` to be
the length of the actual `gamma_j`-cycle containing `s`, and constructs

```text
tau_j^prod = gamma_j^(-e_j)*alpha_j.
```

It has endpoint `q_j`; its lift from the retained point `b_s` ends at the
same marked point `q_s` as the lift of `alpha_j`, since `gamma_j^e_j` fixes
`s`. In the unchanged left-to-right path convention,

```text
c_j^prod = alpha_j*(tau_j^prod)^(-1) = gamma_j^(e_j).
```

This correction is nontrivial in `pi_1(U,b)`: the reduced equation of the
component met by `m_j` gives a map `U -> C*` with winding one on `gamma_j`,
so its winding on `c_j^prod` is `e_j>0`. The original-plane filling in the
producer gives a word in actual meridians of the **complete** `D`; each
conjugate factor fixes the inverse-transported singleton `{s}`. Its review
passes that path-level claim with scope. It does not give an explicit
finite-G18/full-J word or a complete marked `P`-braid, and it proves no
factorwise certificate on all of `A_*`.

The exact unresolved comparison can be displayed without choosing a
geometric tube. For any actual same-endpoint tube class, there is a unique
based loop `sigma_j` with

```text
tau_j^tube = sigma_j*tau_j^prod,
c_j^tube = gamma_j^(e_j)*sigma_j^(-1).
```

Thus the producer supplies the intended class **iff** the actual source tube
has `sigma_j=1` in the full complement. G18 supplies neither `sigma_j` nor
a condition determining it. The projection-lasso result only kills a
specified correction after it is proved to lie in the corresponding
source-action kernel; it does not determine `sigma_j`.

Endpoint and one-sheet lift matching do not force `sigma_j=1`. As an exact
ambiguity control, `alpha_j=gamma_j^(e_j)*tau_j^prod` has the same endpoint
and the same lift from `b_s`, but its correction is the identity instead of
`gamma_j^(e_j)`. This compares two paths, **not** two asserted component
tubes; it shows why the current endpoint/retained-sheet data cannot identify
the actual tube class. Its nontriviality distinction is detected by the
winding map above.

## Weakest missing source datum and consumer test

For deciding the class comparison, the weakest sufficient additional datum
is the actual tube's relative class in the complete complement, equivalently
its based difference `sigma_j` from `tau_j^prod`, with the common endpoint
fixed. To recover and audit that datum from geometry, supply the actual tube
(or an isotopy relative to endpoints) together with its full marked
`P`-braid/van Kampen trace. The trace must include active and inactive
punctures, all vertical components/lassos, distinguished arcs, and the
labels and prime-cycle clusters transported along the path. A permutation of
punctures or linking vector alone does not determine the pure-braid/meridian
word. For a consumer on `A_*`, also record the lift on every label of `A_*`
and test every conjugated meridian on its inverse-transported marked set.

The producer's theorem certifies the matching lift only for its chosen `s`.
Path lifting also gives, for any label `a`, the endpoint reached by
`alpha_j` from `rho(gamma_j^(-e_j))(a)` (with the fixed left-action
convention). Thus matching the actual tube lift on all of `A_*` requires a
transport comparison on every such label; no pointwise `A_*` identity
follows from the cycle length of `s` alone.

If added correction loops `c_l` are meant to join the `H0`-orbits, preserve
the reviewed necessary costs:

```text
union_l (supp(rho(c_l)) intersect A_*) = A_*,
sum_l |supp(rho(c_l)) intersect A_*| >= |A_*| >= 1+u,
sum_l ind(rho(c_l)) >= b(H0)-1,
```

where `b(H0)` is the number of `H0`-orbits. If every connector fixes
`A_*`, transitivity is impossible. The constructed `c_j^prod=gamma_j^e_j`
fixes `s`, so as a sole added loop it misses `s` from the required support
cover; its support/index are not charged by `(FC)`. No local disk factor is
being treated as the full tube or as this all-core cost.

## Scope ledger

- **Claim:** current G18 data do not instantiate an intended component-tube
  relative class; the producer constructs a different, explicitly specified
  path-level class and comparison word.
- **First gap:** actual source-selected `[tau_j^tube]` (or `sigma_j`) with its
  full marked-divisor braid and source lift on the labels required by the
  consumer.
- **Cheap falsifier:** a source tube trace giving `sigma_j != 1` in
  `pi_1(U,b)` disproves identification with `tau_j^prod`; its transported
  action then tests whether any proposed fixed-core certificate fails.
- **Next test:** freeze one actual tube to `q_j`, compute `sigma_j` in the
  retained complete-divisor frame, retain all component/prime/sheet marks,
  and then audit its support and index against the three costs above.
- **Boundary:** no actual Keller map, tube, braid word, source countermodel,
  orbit join, row-8c exclusion, Q54 identification, or JC2 conclusion is
  supplied here. The seven-sheet `(3)(3)(1)` control is untouched.

## Frozen evidence used

The source definitions and scoped results were read from the exact files
listed in `freeze.json`: the G18 full-fibre result/review; the reviewed
source-certified producer and its review; the full-J active-word and
projection-lasso results/reviews; the G18 marked-braid audit; the row-8c
fixed-core result/review; and the actual split-prime adapter/review. The
source-certified producer review verifies its frozen inputs and accepts
only its path-level theorem. No claim here upgrades that review's scope.
