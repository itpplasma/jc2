# Luna review 186 — M2 coordinate-residue and section control

Review status: `INDEPENDENT-PASS-WITH-SCOPE`; no promotion to a JC2 closure.

The explicit model checks out:

* (S=mathbf C[h,t,z]/(z^2-z-ht)) is smooth and normal, and (X=D(h)\cup D(z)) with missing (E=(h,z)).
* (P=h+t^2, Q=t^3-t) has generic degree six over (mathbf C[P,Q]), with (d=Q^2-P(P-1)^2=-hK).
* (a=dx=-h^2K, b=dy=-K(z-1)), so (B=S[a/d,b/d]); the nodal endpoint data are correct.
* (J(P,Q)=(2z-1)(3t^2-1)), so the control is non-Keller.

The safe general content is the coordinate-residue lemma: for a missing height-one valuation in an open embedding of (mathbf A^2), at least one source coordinate has negative valuation and the generic pencil value ([x:y]) is constant. The same proof applies to any polynomial coordinate pair generating (B). The statement for an arbitrary polynomial function is false; (t=xy^2+y) in the control is a direct counterexample.

The filtration identities (F_nF_m\subset F_{n+m}) and (B=\bigcup F_n) require positive order of (d) at every missing prime. “Every (J_n) is nonprincipal” is not general: the contradiction from (J_n=gS) additionally needs ((J_n)_E=S_E), which can fail because valuation semigroups have gaps. The logarithmic two-form identity is exact but non-obstructive.

**First unsupported implication:** a Keller-specific branch selector/section obstruction from the constant coordinate pencil and the logarithmic identity. The explicit model falsifies the proposed principality/pencil shortcut at nonconstant Jacobian. Multiple missing components, infinity and singular/unibranch strata remain uncovered. No JC2 conclusion follows.

**Verdict:** `CENTRAL IDEA FALSIFIED, WITH USEFUL SURVIVOR CLASS`.
