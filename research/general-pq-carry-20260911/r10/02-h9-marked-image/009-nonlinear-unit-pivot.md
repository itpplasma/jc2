# Exact nonlinear unit-pivot continuation

Evidence: AUTHOR PROOF of the elementary elimination rule; the following experiment is finite and does not assert universal H9.
Decision: PIVOT from wholly linear rows to equations linear in ONE coefficient with a proved constant-unit multiplier. The original nonlinear source ideal remains the target.

The first two exact rounds eliminated 11 and then 4 variables. Every pivot equation was verified as an explicit constant-coefficient combination of the current source rows. The 15 derivations are committed in elimination-trace.json. The resulting source ideal has 876 quadratic generators, 160006 terms and 180 active variables; two independent additive target constants remain present but do not occur in these equations. No constant contradiction was obtained.

The absence of wholly linear rows is NOT the absence of permissible elimination. For example the current row indexed (0,29,11) is

    32449872*z_192-43266496*z_65-4056234*z_196^2=0,

so it yields exactly

    z_192=(4/3)*z_65+(1/8)*z_196^2.

No coefficient depending on an unknown variable is inverted.

## General rule and proof

Let E be the fixed two-root coefficient algebra and a in E a verified unit. If a current equation is a*X+P(Y)=0 with P independent of X, then

    E[X,Y]/(aX+P, I) = E[Y]/I(-P/a,Y).

The maps are X -> -P/a and the identity on Y. They are inverse because aX+P vanishes in the first quotient. Every other equation is substituted in full. Degrees of the remaining equations may increase; no quadratic truncation is allowed. No zero locus or rank-drop stratum is lost.

Likewise two source rows differing by a nonzero constant factor generate the same ideal. Exact unit normalization can remove duplicate scalar multiples, but every claimed equality must be checked. It cannot remove merely similar supports or rows agreeing only at the known control.

## Predictions before this continuation runs

1. The displayed row has the exact substitution above.
2. Every chosen pivot variable must occur only in its singleton monomial in that row; its multiplier is a nonzero element of Q[beta]/(54 beta^2-36 beta+5), verified by the norm inverse.
3. Full substitution must remove that variable from every remaining row; polynomial degrees greater than two must be retained.
4. Normalization may identify exact constant multiples, but not approximate or generic duplicates.
5. No universal or finite-family emptiness is predicted solely from the existence of these pivots. Any constant contradiction requires a saved, independently replayable derivation chain.
