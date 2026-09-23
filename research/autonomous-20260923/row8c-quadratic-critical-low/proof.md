# Quadratic critical-value route: an exact submersion control

23 September 2026. AUTHOR-PROOF; independent review requested.
Owner: row8c_quadratic_critical_low. No authority edits or Keller realization.

## Claim and frozen carrier

The first non-extremal (N) pattern z=(0,3,1), including the corrected
E1 face, regularity at M, and nonconstant restriction to the source line
L0, does **not** force a polynomial P to have a critical point. This
refutes exactly the proposed P-only root/pole argument; it does not
refute an argument using the full Keller mate or quasi-finiteness of
the pair on every source curve.

Use the original entire source C[f,u] and the lawful marked bb2
compactification with

    y'=f^5 u+l f^2,  l in C*,
    P=f^8 u^2+b u+c,  b in C*, c in C.

The branch y'=l f^2 is smooth and transverse to Gamma={f=0}.
Its five blow-ups give exactly this source chart, as in the reviewed
E1 correction packet. The Gamma-side centres and marked twig are
unchanged. No localization is substituted for the source.

Original carrier: this plane and its same marked compactification.
Information beyond the Morrow/Ramanujam control: P is a global
submersion and P|L0=b u+c is nonconstant. Consumer: the proposed
all-parameter quadratic-critical exclusion of z=(0,3,1).
First decisive checkpoint: beta=l f^2 makes the rational critical
value c-b^2/(4f^8), whose derivative has no finite zero away from A=0.

## Exact valuations and markings

The independently reviewed E2 identity gives p2=deg_u P=2.
The reviewed monomial E3 and N valuations give, term by term,

    v_E3(f^8u^2)=-2, v_E3(bu)=-5, v_E3(c)>=0;
    v_N(f^8u^2)=-6,  v_N(bu)=-19, v_N(c)>=0.

Thus p3=5 and pN=19, without cancellation. In the corrected E1 chart

    f=z^-1, lambda=y'/f^2=f^3u+l,
    u=z^3(lambda-l),
    P=z^-2(lambda-l)^2+b z^3(lambda-l)+c.

Consequently p1=2, its leading face is exactly (lambda-l)^2,
and its E1 face degree equals its u-degree: the corner defect is zero.
The selected point lambda=l is free because l!=0 and finite. Blow it
up using lambda=l+zw; then

    f=z^-1, u=z^4 w, P=w^2+b z^4 w+c.

P is regular along the entire affine M chart and its restriction is
w^2+c, nonconstant, so ord_M P=0. The twig equations yield

    z1=p2-p1=0,
    z2=p3-2p2+p1=3,
    z3=pN-4p3+p2=1.

In particular this realizes exactly the claimed pattern on one source.
The volume form in the last chart is -z^2 dz wedge dw, with the
required order 2 on M. The cubic comparison function Q0=f^12u^3
is also regular on this same Y, has E1 face (lambda-l)^3 and restricts
to w^3 on M; it is not a Keller mate and no quasi-finiteness of
(P,Q0) is asserted.

## Global submersion and every exceptional place

Directly on A2,

    P_f=8 f^7 u^2,  P_u=2 f^8 u+b.

If f=0 or u=0, P_u=b!=0. If both are nonzero, P_f!=0.
Hence dP never vanishes anywhere on the original plane. This is a
complete algebraic certificate, with no finite search or CAS premise.

Here A=f^8 has exactly one root, f=0, already checked directly.
On its complement, the unique critical u in each f-fibre is
u=-b/(2f^8), and its critical value and derivative are

    R=C-B^2/(4A)=c-b^2/(4f^8),
    R'=2b^2/f^9.

There are no zeros on C*. At infinity R is regular, with R-c of
order eight in z=1/f. The rational function R' has a zero of order
nine there (the differential dR has a zero of order seven); these
zeros are at the omitted infinity, not actual critical points of P
on A2. Thus neither counting zeros at infinity nor ignoring A=0
repairs the proposed argument.

Legal polynomial coordinate changes fixing f have the form
u->a u+h(f), a!=0. They preserve whether P has a critical point.
They cannot eliminate beta=l f^2 in the marked chart: doing so
would require u->u+l/f^3. A change of the auxiliary y' coordinate
changes its markings at infinity and cannot retain the old E1 chart.

## Limits and useful surviving mate obstruction

This example cannot be upgraded to a Keller pair on the stated Y.
Indeed every polynomial Q regular along this M has Q(f,0) constant:
substitute f=z^-1,u=z^4w. The w^0 coefficient of Q is precisely
Q(z^-1,0), and regularity at generic M forbids its negative z powers;
terms involving u have positive w degree and cannot cancel them.
Thus both P and every such Q are constant on the source line u=0,
contradicting quasi-finiteness of a Keller pair. This is an independent
pair-level obstruction, not a critical point of P.

Only the M-based line-contraction proof above is claimed as the mate
obstruction. No universal exclusion of the pattern follows from this
particular control. The surviving route must use joint P,Q data, for
example proving that every critical-point-free quadratic in this
marked class forces a common contracted source curve.

Dimension-two step: the marked surface charts and twig intersections
produce the valuation pattern. This is not a dimension-free
invertibility principle. The 3D control in docs/control-normalization.md
has no such marked boundary-curve tree, and is neither contradicted
nor asserted invertible.

## Source-pinned dossier

- bb2-r8c-A-morrow-ramanujam/proof.md, sections 1–3;
- bb3-r8c-keller-leading-forms/proof.md and review-opus/review.md,
  scoped N/E3 valuations and twig equations;
- row8c-e1-face-low/proof.md and review-luna/review.md, corrected
  E1 and E2 charts, lawful beta and permitted coordinate changes;
- FA/11 and docs/control-normalization.md for scope and control.

These paths are under research/coord-20260922,
research/autonomous-20260923 and research/final-assembly-20260921 as
indexed by docs/frontier-index.md. Exact base and patch digest are
recorded beside this file at freeze time. No computation is needed:
the displayed identities and exhaustive two-case derivative argument
are the decisive certificate.
