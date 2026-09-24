VERDICT: PASS WITH SCOPE

REVIEWED SCOPE:
`research/coord-20260924/quartic-other-low-degree/seed-extension.md`, exactly for every integer \(a\ge 3\) and \(s=2a+3\), over \(\mathbb C\), with the frozen base `356f339f` and the stated sole-active quartic carrier. Hashes of the candidate and all eight pinned dependencies match `seed-freeze.json`; HEAD is the pinned base commit.

FIRST BAD BRIDGE: none.

EVIDENCE:

- **Uniform seed nodality.** With \(m=2a+1\), \(q\) is odd and \(p\) is even. Opposite collisions reduce to \(q(t)=0\), giving only the single noncritical pair \(t^2=(m+2)/m\); its root is simple and transverse because \(H(t)=-H(-t)\ne0\). Complementary collisions reduce exactly to \(N(r)=0\). Tangency requires \(r^{m-2}=1\), and substitution gives \((m-2)(1-r^4)=0\). Since \(\gcd(m-2,4)=1\), only \(r=1\), the diagonal, occurs. The \(t=0\) complementary case is excluded by the explicit extra-preimage calculation. The intersection of opposite and complementary loci lies at \(t^2=1\), where the \(q\)-values differ.

- **Critical and triple-image cases.** The outer critical fibre is exactly \(\{\pm1\}\) and has distinct \(q\)-values. The middle fibre’s extra points \(\pm\sqrt2\) do not map to the middle cusp. Any triple in a nondegenerate four-point fibre contains an opposite pair; oddness then forces all three \(q\)-values to be zero, implying both square values equal \((m+2)/m\), contradicting \(t^2+z^2=2\). Degenerate fibres are covered by the preceding checks. Thus all remaining finite singularities are ordinary nodes.

- **Minimal-degree jet rank.** At the high cusp, \(q'=p'H\) and the vanishing of the \(a-1\) relevant odd \(H\)-jets is triangular under the Morse-coordinate substitution, with unit diagonal pivots. Rank is therefore exactly \(a-1\) everywhere; the kernel is a vector bundle over the labelled simple-critical quartic base. The next odd coefficient, outer \(H'\)-values, and top-degree coefficient are independent open nonvanishing conditions, simultaneously realized by the seed.

- **Openness and connectedness.** The imported reviews’ regular-diagonal inverse-function argument, critical-diagonal fixed odd coefficient, and coprime \((4,s)\) infinity asymptotics apply here. Hence the nodal/isolated-cusp locus is a nonempty Zariski-open subset of a smooth irreducible coefficient space, therefore connected over \(\mathbb C\). The real seed supplies the marked corridor with four real punctures for \(-1<x<0\), and repeated projection critical values cause no issue because the plane cusp images are distinct and pair disks remain disjoint.

- **Source interface.** The reviewed varying-\((p,q)\) contact quotient and saturated positive-defect argument apply with inactive decorations and repeated critical values exactly as scoped. They act on the original source representation; no deformed Keller map is asserted. The conclusion is only the stated sole-active-carrier exclusion.

CONDITIONAL SUFFIX THAT SURVIVES:
The marked four-meridian frame, support inequality, and source contradiction survive under the imported branch-separation and saturation contracts.

MINOR EXPOSITORY NOTE:
“the exact next odd coefficient at degree \(2a-1\)” should be read as the next odd coefficient of \(H\); the corresponding \(q\)-coefficient is at degree \(2a+1\). This is not a mathematical gap.

NON-CLAIMS:
No \(s=2a+5,2a+7,2a+9,2a+11\); no arbitrary quartic admission; no multiple-active support result; no row 8c or JC2 closure.

REOPENING CONDITION:
Reopen only if the coefficient-space incidence properness, the complementary-collision algebra, or the imported marked contact/source contract changes.
