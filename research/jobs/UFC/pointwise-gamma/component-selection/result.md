# Selecting affine fibre components across critical values

**Disposition: PRECISE BLOCK.** A fixed selector on one fibre is source-valid and already supported. No rule has been found that labels comparable affine components across different critical values while preserving all boundary incidences.

## What the current adapter supplies

For a single critical value `p`, the reviewed branchwise adapter first fixes any one affine component `A=sigma(p)` and proves the complete contact/different identity on that component. It does not construct a selector uniform in `p`, a transport of component labels between fibres, or an estimate uniform in the selector. The componentwise RH sums therefore cannot be compared across critical values by silently reusing a label.

## Why smoothness alone does not choose a label

The Jacobian condition implies `grad(P)` never vanishes, so every affine fibre is smooth. That fact alone does not force a polynomial fibration to have a constant number of irreducible affine components. For example, `P=x+x^2 y` has no critical point: `P_y=x^2=0` forces `x=0`, where `P_x=1`. Yet `P^{-1}(0)` is `x(xy+1)=0` with two disjoint components, while for `p!=0`, `x^2y+x-p` is irreducible (linear in `y`, with coprime coefficients). This is only a submersion control, not a Keller pair; it shows that smoothness by itself is insufficient for component selection.

## Exact missing input

A source-valid comparison needs a construction from the actual pair that carries component and normalized-branch labels through the chosen common compactification, including splits or changes at exceptional finite values, vertical-only branches, and target-infinity incidences. It must also specify how labels transform under allowed target shears. No such carrier/transport theorem follows from the fixed-selector identity or from scalar RH. Until supplied, comparisons across different critical `p` are blocked; no cross-fibre sign, uniform estimate, or UFC_SIGN conclusion is claimed.

## Provenance

The one-fibre adapter and its limits are in `research/coord-20260924/queue/ufc/source-contact-ramification/` and were independently reviewed PASS WITH SCOPE. The displayed polynomial is not a Keller control and is not used to refute a stronger theorem using both outputs.
