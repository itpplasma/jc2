# REFUTED: terminal contact does not by itself force a finite nonproper cusp value

Status: **REFUTED inference**. Retained so the failed compactification shortcut
cannot be reused. Universal positive-contact emptiness remains OPEN.
Decision: PIVOT to the complete marked incidence.

## False implication

The preceding version used the terminal valuation

    ord_p(s)<0,       ord_p(y)>0

and the étale normalized cusp pullback to claim that the connected component
`pi:X->A^1_s` could not be surjective. The load-bearing step was the earlier
Lemma 17.1

    pi etale and pi(X)=A^1  ==>  X=A^1 and pi is an isomorphism.

This is false for nonproper étale morphisms.

## Exact counterexample

Let

    X=A^1_z \ {1,-1},       pi=z^3-3z.

Then `pi'=3(z^2-1)`, so pi is étale on X. It is nevertheless surjective:
- over -2, the removed ramified point z=1 is accompanied by retained z=-2;
- over 2, the removed ramified point z=-1 is accompanied by retained z=2;
- all other values have retained points.

Thus a ramified compactification point at a finite target value can be removed
while another unramified point of the SAME connected component still attains
that value. Consequently the terminal point at infinity and the positive zero
of y do not force a finite missing parameter or nonproper value by themselves.

## What survives

Only the following statements from the normalization lane remain usable:

1. `C_tilde=Spec C[x,y,s]/(P-s^m,Q-mu*s^n)` is the normalization of the global
   defect curve and is étale over `A^1_s` (note 016).
2. A selected terminal B-root gives an original boundary valuation satisfying
   `ord_p(s)<0` and `ord_p(y)>0` after the correct chart ramification quotient
   (note 017).
3. The divisor of y on the projective completion therefore has compensating
   poles elsewhere. Complete fibres above their s-values must be retained.

No finite omitted cusp parameter, nonproper target value, or contradiction
with the known geometry of the nonproper set follows.

## Next action

Return to the finite marked-defect consumer of note 013 and the complete
source/Poisson incidence. Any global replacement must control ALL points in a
fibre, not only a missing compactification point. The canonical SourceClass
construction of note 012 and the Poisson/marked-module reductions on R10-07
and R10-02 remain valid and unaffected by this refutation.
