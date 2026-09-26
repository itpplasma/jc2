# G10b — Boundary gradient basepoints and the Le–Weber restriction

24 September 2026. **AUTHOR-PROOF / source-global necessary profile; no status promotion.**

## Claim and disposition

Let (F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}) be an actual polynomial
Keller pair over \(\mathbb C\), with (J(P,Q)=1). Let (E\in H_P) be a
target-polar divisor on a common resolution of the original source, so
\(P|_E\) is nonconstant and \(q=-v_E(Q)>0\). Set
\[
\alpha=-v_E(x),\quad \beta=-v_E(y),\quad M=\max(\alpha,\beta).
\]
If the G09 inequality fails, (q>M), then the reviewed G10 identity and the
reviewed original-plane (t=xy) polar floor give
\[
\delta:=q-M=v_E((P_x,P_y))>0,
\qquad 0<\delta\le\min(\alpha,\beta).
\tag{1}
\]
Thus both coordinates have poles, while both partial derivatives of (P)
vanish along the same boundary valuation.

This packet combines two independent restrictions on that locus:

1. **Derivative-curve intersection restriction.** The projective closures of
   (P_x=0) and (P_y=0) have no common component and meet only on the line
   at infinity. The center chain of (E) lies over a proper common point of
   those closures. Bézout makes this a finite set of candidate centers, but
   does not remove them or compare their intersection multiplicities with
   (q-M).
2. **Le–Weber compactification restriction.** In the minimal compactification
   of (P), (E) is a dicritical component on which (Q) is constant at
   infinity. If it were strongly non-equisingular, the Le–Weber Main Theorem
   would rule out the Keller pair. Therefore it must lie on a one-component
   bamboo and (P)'s compactified morphism has no critical point on (E).
   Since a G09 failure cannot occur for an automorphism, (P) is not a locally
   trivial fibration. Le–Weber then guarantees a different strongly
   non-equisingular (P)-dicritical component; the Main Theorem forces every
   such component to be dicritical for (Q), and both restriction degrees
   there must exceed one.

These are actual-source necessary conditions, not an exclusion. The precise
survivor is a Q-polar one-vertex, noncritical (P)-dicritical lying above a
common derivative basepoint at infinity, accompanied by at least one distinct
strongly non-equisingular common dicritical component of both outputs, with
both map degrees at least two. Neither Bézout nor the cited theorem rules out
that profile. G09 remains open; this packet gives no JC2 conclusion.

## 1. The derivative-curve intersection route

The independently reviewed G10 identity is
\[
v_E((P_x,P_y))=q-M.
\]
When (q>M), both (v_E(P_x)) and (v_E(P_y)) are positive. A polynomial
Keller pair has no affine common zero of (P_x,P_y): such a zero would make
the Jacobian vanish. If one partial is identically zero, the Jacobian identity
forces the other to be a nonzero constant, so a positive gradient-ideal order
is impossible. Otherwise neither partial pair has a common polynomial
factor: a nonconstant common factor has an affine zero over \(\mathbb C\),
again contradicting (J=1).

Consequently the projective closures of the two derivative zero curves have
no common component, their intersection is finite, and every intersection
lies on the line at infinity. Positive valuation of both derivatives means
that (E) lies over one of these common points and over a common infinitely
near point in the corresponding blowup chain. The order \(\delta\) in (1) is
the common divisorial order of the two derivatives at (E).

Bézout bounds the total intersection multiplicity of the two projective
derivative curves by \(\deg(P_x)\deg(P_y)\), when both are nonconstant.
That bound gives a finite global budget for candidate common centers, but no
contradiction: it does not show that a common center cannot also be a
dicritical basepoint of the pencil (P=\lambda), and it does not force
\(\delta=0\). The first unsupported bridge on this route is precisely to
exclude (or bound by zero) the common infinitely-near derivative order along
such a (P)-dicritical valuation using the full companion (Q).

## 2. Adapter to the primary Le–Weber theorem

The primary source is Lê Dũng Tráng–Claude Weber, “A geometrical approach to
the Jacobian conjecture for (n=2),” *Kodai Math. J.* 17 (1994), 374–381,
local canonical PDF `literature/le-weber-1994.pdf`, SHA256
`a12ff5c987b2a9a6993959a610ef64b9f7cb30345773d815e8bd9854f9b93d82`.
I read the compactification setup and theorem statements on pp. 376–380;
the exact restrictions used here are the definitions and Proposition/Main
Theorem on pp. 378–379. The registry entry `LEWEBER94-HYP` was already
primary-text checked.

For a polynomial (f), Le–Weber resolve the rational pencil (f:\mathbb P^2
\dashrightarrow\mathbb P^1) by boundary point blowups and use a minimal
compactification \(\phi:X_f\to\mathbb P^1\). Its boundary graph is a tree;
each component of the complement of \(\phi^{-1}(\infty)\) is a bamboo with
one \(\phi\)-dicritical. They call a dicritical **strongly non-equisingular**
if either its bamboo has at least two components or \(\phi\) has a critical
point on that component. Their Proposition and Main Theorem state:

- if (f) has no critical points and is not a locally trivial fibration,
  there is at least one strongly non-equisingular (\phi)-dicritical;
- for critical-point-free (f,g), a Jacobian pair is impossible if a
  strongly non-equisingular (\phi)-dicritical is not (\psi)-dicritical;
- it is also impossible if a strongly non-equisingular (\phi)-dicritical
  has degree one under either \(\phi\) or \(\psi\).

### Source adapter

Both (P) and (Q) have no critical points: if either gradient row vanished
at an affine point, then (J(P,Q)=0). The divisor (E) on the common
resolution represents a (P)-dicritical valuation in the minimal
compactification of (P). Indeed, (P|_E) is nonconstant, so (E) cannot
be contracted while retaining a morphism to \(\mathbb P^1\); any extra
blowups after that morphism is resolved have constant (P)-restriction.
The valuation satisfies (v_E(Q)<0), so the rational (Q)-map is defined
generically on (E) with value infinity; (E) is not a \(Q\)-dicritical.

If (E) were strongly non-equisingular, the second bullet (Main Theorem
condition 1) would contradict the actual Keller pair. Therefore a possible
failure divisor must have a one-component bamboo and no critical point of
\(\phi=P\) on (E). The degree-one condition does not close this survivor:
it requires strong non-equisingularity, which the survivor lacks. If (E)
were strong, condition 1 already applies because \(\psi|_E\) is constant
infinity (degree zero), regardless of \(\deg(\phi|_E)\).

There must nevertheless be another strongly non-equisingular (P)-dicritical
because (P) is not locally trivial. If it were locally trivial, the
Abhyankar–Moh embedding theorem makes (P) a polynomial coordinate; after a
source automorphism, (F=(x,\widetilde Q)) with
\(\partial_y\widetilde Q\) a nonzero constant, so (F) is an automorphism
and has no G09 failure. For the other strong dicritical, Le–Weber condition 1
forces it to be (Q)-dicritical as well. Their degree-one condition forces
both restriction degrees to be at least two. They fall among the
common-dicritical cases the paper leaves untreated (including its cases
1a(iv) and 2a(ii)); the theorem does not exclude them.

The symmetric argument applies to a failure on (H_Q).

## Exact gap, consumer, and scope

To exclude G09 by the derivative-intersection route, one still needs a theorem
that uses the common Jacobian identity and dicritical-fibre structure to
exclude (1) over every common derivative basepoint at infinity. To exclude it
by Le–Weber, one must rule out the residual one-component, noncritical polar
dicritical in the presence of the separate common strong dicriticals. Neither
bridge is in the cited paper or follows from its stated Main Theorem.

This is not equivalent to JC2: G09's sign property is a narrower assertion
and G08/G09 do not prove that the signs imply invertibility. The result here
proves only that any actual failure must occupy the stated boundary profile;
it neither proves such a source exists nor rules it out.

## Provenance

The packet is frozen against exact base
`45e9c87031288f1df488004c6b0672006b9b62c4`. The frozen inputs and patch
digest are recorded in `freeze.json`. The rational full-J G09 control remains
the closest local comparison and is not polynomial on \(\mathbb A^2\); it is
not used as a synthetic source. No authoritative files were changed. This
author packet awaits independent review.
