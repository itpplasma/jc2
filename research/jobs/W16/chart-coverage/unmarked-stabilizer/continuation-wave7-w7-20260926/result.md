# Actual-pair stabilizer: exact equivariance checkpoint

26 September 2026. **NARROWED; no actual-pair countercontrol or exclusion.** This continuation independently audits the missing literal-ring condition for the selected admitted chart and records the strongest pair-specific consequences available from the existing source involution. It does not modify or replace the frozen base result.

## Fixed actual-source data

Keep the selected chart (q=1,e=2,n=3,\beta(w)=w), with source ring (S=\mathbb C[x,y]), (x=u^{-1}), (y=u^3c-u^2), and marked valuation (v=\operatorname{ord}_{u=0}). Fix an actual hypothetical Keller pair (F=(P,Q)) with its literal (R=\mathbb C[P,Q]\subset S), and use exactly the source involution

\[
\phi_m(x,y)=(-x-2y^m,y),\qquad m\ge1.
\]

The source-ring and valuation checks in the frozen base result establish (\phi_m\in\operatorname{Aut}(S)\), (\phi_m^2=1), (\phi_m(v)=v), and (\phi_m(\mathbb C[x])\ne\mathbb C[x]). They do not establish (\phi_m(R)=R\).

## Exact consequence if the missing condition holds

Assume for this same pair the additional condition (\phi_m(R)=R). Restriction gives a target automorphism (\tau\) of (\operatorname{Spec}R\cong\mathbb A^2), with exact equivariance
\[
F\circ\phi_m=\tau\circ F.
\]
The kernel of (\operatorname{Stab}_{\operatorname{Aut}(S)}(R)\to\operatorname{Aut}(R)\) is trivial for an actual Keller pair, so (\tau\ne1); also (\tau^2=1\). Taking Jacobians in the equivariance identity and using dominance of (F) gives (J(\tau)\equiv-1\).

In coordinates (z=x+y^m,y), (\phi_m(z,y)=(-z,y)), so its fixed curve is (L_m=\{x=-y^m\}\). Equivariance implies (F(L_m)\subset\operatorname{Fix}(\tau)). Since (F) is étale, at each (p\in L_m), (D\tau_{F(p)}) is conjugate to \(\mathrm{diag}(-1,1)\); in particular (F|_{L_m}) is immersive and nonconstant. The finite normalization (A\) of this same (R\) in (\mathbb C(x,y)\) is preserved by the induced action, hence its non-étale locus is (\tau\)-invariant. These conclusions constrain a candidate actual pair but do not contradict one.

## Why this remains a precise block

Every conclusion after “Assume” depends on the literal identity (\phi_m(R)=R\). None implies it. The source chart supplies (P,Q\in\mathbb C[u,c]\) and an exact chart Jacobian, but these facts alone give no identity expressing (P\circ\phi_m,Q\circ\phi_m\) as polynomials in the unchanged (P,Q). Replacing (R), changing the source coordinates, or invoking the (q>1) cover would change the stipulated problem. The selected chart is not a universal selector. Thus this continuation neither proves that the three-way stabilizer preserves (\mathbb C[x]\) nor gives a same-pair counterexample moving it.

The next decisive step is pair-specific: for an actual admitted (F), either prove (F\circ\phi_m=\tau\circ F) for a polynomial target involution and thereby provide the requested control, or rule out every such target involution using the exact image of (L_m) and the normalization branch data of that (F). Without an actual (F) satisfying the admission hypotheses, those data cannot be evaluated. Keep (q>1) Kummer covers distinct from (L=\mathbb C(x,y)\); this argument is confined to (q=1\).

## Reproducibility

The exact source involution and valuation input are frozen in the parent capsule. The pair-stabilizer faithful-descent lemma is in `research/jobs/W16/strategy-astra-max-20260925/children/pair-stabilizer/result.md`; the source-to-JC2 architecture and the distinction between chart coverage and literal-ring production are in `research/coord-20260926/proof-paths/w16-assembly.md`. This is a scoped narrowing, not a promotion claim.
