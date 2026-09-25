# Exact-J volume and simultaneous boundary principal parts

Disposition: a source-global principal-part theorem, with no W16 exclusion.

## Frozen scope

Fix one hypothetical polynomial pair
\[
  P,Q\in S=\mathbb C[x,y],\qquad
  J(P,Q)=\kappa\in\mathbb C^*.
\]
Put \(R=\mathbb C[P,Q]\), \(K_0=\operatorname{Frac}(R)\), and
\(L=\operatorname{Frac}(S)\). Let \(A\) be the integral closure of \(R\)
in \(L\), \(Y=\operatorname{Spec}(A)\), and \(X=\operatorname{Spec}(S)\).
Use the reviewed actual-source admission \(X\subset Y\), with complete
nonempty boundary
\[
  D=Y\setminus X=M_1\cup\cdots\cup M_r.
\]
The \(M_i\) are the actual missing height-one primes. No Kummer field is
substituted for \(L\). All statements below are conditional on this reviewed
normalization/source-open carrier; they do not assert that such a nontrivial
Keller pair exists.

## Complete divisor ledger on a resolution

Let \(\omega=dP\wedge dQ=\kappa\,dx\wedge dy\) in \(\Omega_L^2\). On
each actual missing prime \(M_i\), let \(e_i\) be the ramification index
of \(Y\to\operatorname{Spec}(R)\). The reviewed different calculation gives
\[
  \operatorname{ord}_{M_i}(\omega)=e_i-1,
  \qquad \operatorname{ord}_{C}(\omega)=0\quad(C\subset X).
\]
This is the existing codimension-one canonical/different ledger; the local
derivation-lattice calculation is not repeated here.

Resolve \(Y\) by \(\mu:\widetilde Y\to Y\), chosen to be an isomorphism over
\(X\), and make the full boundary
\(E=\widetilde Y\setminus X\) a simple normal crossings divisor. Write
\(\widetilde M_i\) for the strict transforms and \(F_1,\ldots,F_s\) for
all exceptional components, including those over singular points of \(Y\).
Pullback of the Kähler form is regular because
\[
  \widetilde\omega=d\widetilde P\wedge d\widetilde Q
      =\kappa\,d\widetilde x\wedge d\widetilde y.
\]
It is nowhere zero on \(X\). Therefore its complete divisorial ledger on
this resolution is
\[
  \operatorname{div}_{\widetilde Y}(\widetilde\omega)
     =\sum_{i=1}^r(e_i-1)\widetilde M_i
       +\sum_{j=1}^s\sigma_jF_j,
  \qquad \sigma_j:=\operatorname{ord}_{F_j}(\widetilde\omega)\ge 0.
  \tag{1}
\]
The \(\sigma_j\) are the singular/resolution corrections; they are defined
by the actual pulled-back form, rather than inferred from a smooth-branch
ramification index. After the singularities are resolved, a further blowup
at a smooth point where \(\widetilde\omega=f(u,v)\,du\wedge dv\) has
\(\operatorname{ord}_p(f)=m\) adds an exceptional component with coefficient
\(m+1\). At an SNC crossing with component orders \(a,b\) and residual unit
coefficient, this is \(a+b+1\). Thus (1) records the exceptional terms
without silently dropping singular corrections.

## Theorem: one source primitive controls every boundary principal part

There is a single polynomial \(H\in S\), unique up to a constant, such that
\[
  P\,dQ=\kappa x\,dy+dH.                                      \tag{2}
\]
After pullback to \(\widetilde Y\), equation (2) holds across every strict
transform and every exceptional component. In particular, for the full
boundary principal-part quotient
\[
  \mathcal{PP}^1_E
    :=\Omega^1_{\widetilde Y}(*E)/\Omega^1_{\widetilde Y},
\]
one has the simultaneous identity
\[
  [\kappa x\,dy]_E=-[dH]_E\quad\text{in }\mathcal{PP}^1_E.
  \tag{3}
\]
This is one global \(H\in\mathbb C[x,y]\), not independently selected
Laurent data on each branch. The quotient records all negative-order
coefficients, including compatibility at crossings of the resolved boundary.

For every irreducible component \(E_a\) of \(E\), its normal residue also
vanishes:
\[
  \operatorname{Res}_{E_a}(x\,dy)=0.
  \tag{4}
\]
Here the residue is the coefficient of \(t^{-1}dt\) in a local expansion
at the generic point of \(E_a\), with \(t\) a transverse parameter. Formula
(4) includes the strict transforms of all actual \(M_i\) and every
exceptional component over boundary singularities. For logarithmic one-forms
the normal residues are the map in the SNC residue sequence
\[
  0\longrightarrow\Omega^1_{\widetilde Y}
   \longrightarrow\Omega^1_{\widetilde Y}(\log E)
   \xrightarrow{\operatorname{Res}}\bigoplus_a\mathcal O_{E_a}
   \longrightarrow0.
\]
The form \(x\,dy\) may have higher-order poles, so (3) keeps its full
principal part; (4) is the degree \(-1\) normal-residue component of that
class.

### Proof

On the original affine plane,
\[
  d(P\,dQ-\kappa x\,dy)=dP\wedge dQ-\kappa dx\wedge dy=0.
\]
Write the closed polynomial one-form in the form \(A(x,y)dx+B(x,y)dy\).
Since \(A_y=B_x\), polynomial integration gives a polynomial primitive; for
example,
\[
 H(x,y)=\int_0^x A(u,y)\,du+\int_0^y B(0,v)\,dv.
\]
This proves (2), including the fact that its primitive is a single element
of the whole source ring \(S\).

The elements \(P,Q\in A\) pull back to regular functions on \(\widetilde Y\),
so \(P\,dQ\) pulls back to a regular one-form. The rational functions
\(x,y,H\) are regular on \(X\), hence their poles on \(\widetilde Y\) are
supported only on \(E\). Pulling back (2) therefore proves (3) in the
principal-part quotient for the entire SNC boundary, including exceptional
components and their intersections.

At a generic point of any \(E_a\), write the Laurent expansion of \(H\) as
\(H=\sum_m h_m(z)t^m\), where \(z\) is a residue parameter. The normal
part of \(dH\) is \(\sum_m m h_m(z)t^{m-1}dt\). It has no \(t^{-1}dt\) term:
that term would come from \(m=0\), whose derivative coefficient is zero.
The regular form \(P\,dQ\) has no such term either. Equation (2) then gives
(4) on every component. This proves the simultaneous residue statement
without selecting branchwise residues.

## Scope test: the scalar ledger does not encode these residues

The new data in (3)–(4) lie beyond the orders in (1): the scalar divisor
ledger contains no coefficient of \(x\,dy\). A local differential control
makes that distinction exact. With formal coordinates \((t,z)\), take
\[
  x=t^{-1},\qquad y=t+zt^2.
\]
Then
\[
  x\,dy=t^{-1}dt+2z\,dt+t\,dz,
  \qquad dx\wedge dy=-dt\wedge dz.
\]
The two-form is exact and has order zero along \(t=0\), while the normal
residue of \(x\,dy\) is \(1\). Thus the scalar order and exactness of the
source volume form alone do not force (4). This is only a local differential
control; it is not an actual Keller pair or finite-normalization source.
The actual-source residue vanishing uses the additional regular primitive
\(P\,dQ\) on \(Y\) and the single polynomial primitive \(H\) from (2).

## Disposition and first gap

Exactness on the whole source does force a genuine cross-boundary condition:
all polar parts of \(x\,dy\) on the complete resolved boundary must be the
negative differential of the expansions of one polynomial \(H\), and every
component residue must vanish. This is a coefficient-level strengthening
of the scalar canonical/different ledger, not a contradiction. Equation (2)
constructs the required \(H\) for every actual pair, so no incompatibility
has been established.

The exact first gap for this route is to derive a source-specific restriction
on the one \(H\in S\) that excludes the all-component cancellations in (3)
for a nontrivial actual boundary. Neither the different orders \(e_i-1\),
the exceptional coefficients \(\sigma_j\), nor residue vanishing supplies
that restriction by itself. No branchwise choice of residues was made, and
no exact-J local control is treated as a source contradiction.

## Evidence boundary

Direct dependencies and reviewed scope:

- `W16_ALL_CHARTS_NORMALIZATION_IDENTITY`: independent pass with scope; it
  supplies the actual finite normalization and \(X\subset Y\), but not
  \(A=S\). Review:
  `research/jobs/W16/inverse-consumer/multichart-gluing-20260925/review-independent-luna-low/review.md`.
- `W16_COMMON_SOURCE_FRAME_KUMMER_NORMALIZATION`: independent pass with
  scope; it supports the complete actual boundary. Its auxiliary Kummer field
  is not used here. Review:
  `research/jobs/W16/strategy-astra-max-20260925/children/shared-linear-frame/review-independent-luna-low/review.md`.
- `W16_RETAINED_POLE_DERIVATION_MODULE_NOGO`: independent pass with scope;
  the finite stable-module no-go is separate and unused. Review:
  `research/jobs/W16/strategy-astra-max-20260925/children/derivation-finiteness/review-independent-luna-low/review.md`.

Closest controls checked: the reviewed `derivation-boundary-lattice` packet
already gives the first-order derivation lattices and scalar volume/different
orders; the reviewed `integral-generator-derivative` result and continuation
already give the exact derivative numerator/denominator ledger; and the
reviewed `source-open-ideal` packet gives a separate source-open denominator
identity. This result does not repeat those derivations or infer that a
derivation preserves \(A\).

No external literature theorem or computation is used. No graph, queue,
`PLAN.md`, status, promotion, commit, or push was changed. Independent review
is still required before any mathematical-status promotion.
