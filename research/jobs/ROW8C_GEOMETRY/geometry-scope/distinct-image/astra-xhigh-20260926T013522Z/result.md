# Primitive scalar pencil and the retained degree forced by its own node

26 September 2026. **AUTHOR-LEVEL; independent Astra xhigh review required.**
Worker 6.7; consumer `ROW8C_GEOM_CONSUMPTION`; mode DISCOVER/NARROW.
Frozen starting commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Exact new delta and scope

Keep the original polynomial Keller map
\(F=(P,Q):X=\mathbb A^2\to\mathbb A^2\), \(J(P,Q)=1\), and
\(R=\mathbb C[P,Q]\subset S=\mathbb C[x,y]\),
\(K=\operatorname{Frac}R\subset L=\operatorname{Frac}S\),
\(\mu=[L:K]\), \(Y=\operatorname{Spec}A\) for the integral closure of
\(R\) in \(L\). Use the reviewed d=0 frame
\[
s=P-\beta,\quad V=Q-\theta P-\zeta,\quad
H=V^2-\lambda^2s(s+\rho)^2,\qquad \lambda\rho\ne0.
\]
Here the target polynomial is denoted \(g\), so \(H=g\circ F\).
The two distinct actual missing primes \(M_0,M_1\) over
\(\Gamma=(g=0)\) each have \((\epsilon,\delta,a)=(3,1,1)\).
Retain their reviewed smooth charts containing every finite normalization
point, with \(U_i\setminus X=M_i\) and source volume form a unit times
\(t^2dt\wedge dw\). No other actual prime or boundary term is removed.

The no-finite-contact branch forces the other active image to be
\(g=\kappa\), \(\kappa=4\lambda^2\rho^3/27\ne0\), by the existing
reviewed classification. The results below do not require absence of
contact with other image components:

1. Every fibre of \(H\) is nonempty and reduced. The geometric generic
   fibre is integral, hence connected; \(H=h(H_0)\) with polynomial
   \(H_0\) forces \(\deg h=1\).
2. Put \(q_0=(s,V)=(-\rho,0)\), \(N_0=\#F^{-1}(q_0)\), and let
   \(D_0=\sum_{C\text{ missing}\mid\Gamma}\epsilon_C\delta_C\).
   For the **complete** retained degree \(r_0=\mu-D_0\), there is an
   integer \(E_0\ge0\) such that
   \[
   \boxed{r_0=N_0+6+E_0,\qquad
   \mu=D_0+N_0+6+E_0\ge12+N_0.}                 \tag{1}
   \]
   The six retained units are forced at the node of \(\Gamma\) itself.
3. With \(M_0^{\rm extra}\ge0\) the complete omitted-place weight over
   smooth finite points of \(\Gamma\), the scalar fibre satisfies
   \[
   \boxed{\chi_c(H^{-1}(0))=-6-E_0-M_0^{\rm extra}\le-6.} \tag{2}
   \]
   This symbol is a weight, not the missing prime \(M_0\).

## Why the polynomial Stein factor is trivial

The invertible derivative matrix of \((s,V)\) gives equality of ideals
\[
(H_x,H_y)=\bigl(V,(s+\rho)(3s+\rho)\bigr)\subset S.       \tag{3}
\]
The right side cuts out the inverse images of the two target critical
points. A map with everywhere invertible differential is quasi-finite;
these inverse images are finite reduced sets (possibly empty).
Thus \(H\) has no critical curve. Its critical points are Morse: the
target Hessian determinants at \(s=-\rho,-\rho/3\) are respectively
\(4\lambda^2\rho,-4\lambda^2\rho\), and the source determinants are
the same because \(J(s,V)=1\).

Dominance of \(F\) makes \(H\) nonconstant. Every nonconstant polynomial
on \(\mathbb A^2_\mathbb C\) takes every complex value: \(H-c\) is a
nonunit and has a nonempty zero set. A repeated irreducible factor of
\(H-c\) would divide both derivatives, contradicting (3). If
\(H=h(H_0)\) and \(\deg h>1\), choose a root \(a\) of \(h'\).
The nonempty curve \(H_0=a\) would be critical for \(H\), again a
contradiction. This uses the original affine plane, including every level.

For completeness, this also rules out an unaccounted algebraic Stein
factor. Let \(E\) be the relative algebraic closure of \(\mathbb C(H)\)
in \(L\); it is a finite extension. Normalize \(\mathbb A^1_H\) in
\(E\), obtaining a normal affine curve \(C\) finite over \(\mathbb A^1\).
Its coordinate ring embeds in \(S\): every element is integral over
\(\mathbb C[H]\), hence integral over the integrally closed ring \(S\)
inside \(L\). Thus \(\mathbb A^2\to C\) is a morphism. Its restriction
to a suitably chosen affine line is nonconstant, so the smooth projective
completion of \(C\) is dominated by \(\mathbb P^1\) and is rational.
Every unit of \(\mathcal O(C)\) is constant since it is a unit in \(S\).
A rational affine curve with two or more removed points has a nonconstant
unit; therefore precisely one point is removed and \(C\simeq\mathbb A^1\).
Writing its coordinate as \(H_0\in S\) produces \(H=h(H_0)\).
The preceding argument forces degree one, so \(E=\mathbb C(H)\).
In characteristic zero this makes the generic fibre geometrically integral.
The field step is also [Stacks, Lemma 10.47.8](https://stacks.math.columbia.edu/tag/00I2),
combined with geometric reducedness in characteristic zero; no source
connectedness or genus assumption was used to prove it.

The same proof applies to any polynomial Keller pullback of a target
polynomial with finite critical locus. It does **not** assert that every
special fibre is connected, or that the generic source genus is one.

## The opposite branch at the same node forces retained sheets

The normalization of \(\Gamma\) is
\(s=z^2,\ V=\lambda z(z^2+\rho)\). The two node parameters
\(z_+,z_-\), with \(z_\pm^2=-\rho\), are distinct. Each \(M_i\)
has distinct points \(p_{i,+},p_{i,-}\) over them, and all four points
are distinct by the reviewed chart separation. Work at \(p_{i,+}\).
Choose analytic target coordinates \((u,v)\) at \(q_0\) such that the
branch followed by \(M_i\) is \(u=0\), and the other branch is \(v=0\).
The node is ordinary, so \(g\) is a unit times \(uv\) and \(v|_{M_i}\)
has a simple zero. In the source chart, \(t,v\circ\pi\) are coordinates;
rename the second coordinate \(v\). Since the marked divisorial order is
three, \(u\circ\pi=t^3a(t,v)\). The exact volume identity gives
\[
d(u\circ\pi)\wedge d(v\circ\pi)
=t^2(3a+t a_t)dt\wedge dv=t^2\cdot\text{unit}\,dt\wedge dv.
\]
Consequently \(a(0,0)\ne0\). The germ \(B=(v=0)\) is smooth,
transverse to \(M_i\), and maps onto the **opposite** target branch with
curve-map index three. It is a germ of an actual prime over \(\Gamma\),
distinct from \(M_i\). Its generic point lies in \(X\), because
\(U_i\setminus X=M_i\); hence that prime is retained, with
\(\epsilon_B=1\). The identical argument works at all four points.
No assertion that the four global retained primes are distinct is needed.

For every retained prime \(B\mid\Gamma\), use its actual normalization
map \(q_B:\widetilde B\to\widetilde\Gamma\), of degree \(\delta_B\).
Each fixed node parameter \(z_\sigma\) has one forced index-three
point from each \(M_i\), situated at \(p_{i,-\sigma}\). These two
points are distinct even when they lie on the same \(B\). Summing the
full fibre-degree equality over all retained primes gives degree \(r_0\).
Each affine preimage of \(q_0\) contributes one further index-one point
over each \(z_\sigma\): étaleness gives exactly the two branches of an
ordinary node in the pulled-back scalar fibre.

Every remaining point in these two normalization fibres lies outside
\(X\). Let \(E_\sigma\) be the sum of its positive curve-map indices.
Then, **separately for each node parameter**,
\[
r_0=6+N_0+E_+=6+N_0+E_-.
\]
Thus \(E_+=E_-=:E_0\ge0\). The two target parameters are separate
fibres; the six is not counted twice in a generic-degree sum. Adding the
complete missing degree \(D_0\ge6\) proves (1). In particular, \(\mu=12\)
would force \(D_0=6\), \(E_0=N_0=0\) and \(r_0=6\).

An independent local-length check gives the same inequality. The normal
surface \(Y\) is Cohen--Macaulay and finite over the regular target;
the reviewed miracle-flatness argument therefore makes \(\pi\) finite
locally free of rank \(\mu\) (its proof uses no m=7/m=9 restriction).
At each of the four chart points, the fibre ideal is \((t^3,v)\) and
has length three. Each of the \(N_0\) affine preimages has length one.
Every other point of the full finite fibre contributes nonnegative length,
so its total length \(\mu\) is at least \(12+N_0\).

This argument uses the two **different analytic branches of one global
curve**, rather than the prior adapter's different global image curves.
It is valid even when every other active image is affine-disjoint from
\(\Gamma\). There is no application of intersection theory to a divisor
against itself, and no identification of \(M_0\) with \(M_1\).

## Euler consequence and all residual terms

Remove the node from \(\Gamma\). Its normalization becomes
\(\mathbb A^1\setminus\{z_+,z_-\}\), of Euler characteristic \(-1\).
On each retained normalization, the source portion over this curve is
étale. Complete its finite cover before deleting the omitted source places.
Riemann--Hurwitz, with every omitted finite place weighted by its index,
gives
\[
\chi_c(H^{-1}(0))=-r_0-M_0^{\rm extra}+N_0.
\]
Equivalently this is the reviewed critical-level fibration formula (E3)
at level zero. The term \(+N_0\) glues the two branches at each actual
affine node. All points over the two node parameters were already removed
from the base, so none is counted again in \(M_0^{\rm extra}\).
Substitution of (1) proves (2). No genus-zero assumption is made for
retained primes. Every infinity point remains in the completion and RH
calculation; no infinity ramification, signed norm term, or extra active
image is assigned zero. The independent complete ledgers remain
\(\mu=\sum\epsilon_C\delta_C\) and
\(\operatorname{ord}_\Gamma N_{L/K}(xy)=\sum\delta_Ca_C\), with all
signed \(a_C\), and remain separate from the ledger over \(g=\kappa\).

## Checks, limits, and next discriminator

`timeout 120 python3 check.py` passes over exact rational polynomial rings
(with symbolic nonzero \(\lambda,\rho\) for the target calculation).
It checks the critical ideal identities using a nonlinear polynomial
automorphism; the local model \((u,v)=(t^3,w)\) independently has local
degree three by its quotient basis \(1,t,t^2\). The mutation
\((t^3w,w)\) loses the Jacobian unit and finite local degree. These are
calibrations of the proof, not a finite verification of a universal claim.

The capsule's affine-disjoint nodal cubic, smooth-tangency, and node-contact
target controls all pass unchanged. They lack the actual \(M_i\) charts,
so cannot falsify (1). The identity Keller map satisfies primitivity and
the critical calculations but has no marked missing primes; (2) is not
asserted for it. The archived étale \(\mathbb C^*\times\mathbb A^1\)
control cannot replace the original plane in the Stein proof: that source
has nonconstant units. Indeed \((u,v)\mapsto(u^2,v)\) there is étale,
while the pullback of the target coordinate is composite with disconnected
generic fibres. Also \(x+x^2y\) has no critical points but a disconnected
zero fibre, so our generic connectedness assertion does not extend to all
special fibres. No new Keller counterexample is claimed.

**First gap:** equations (1)--(2) do not exclude \(\mu\ge12\). The other
nodal level, all additional active components, and the scalar boundary over
target infinity remain uncontrolled. Generic connectedness supplies no
source genus/puncture ceiling and does not force
\(S_H\subseteq\{0,\kappa\}\).

**Surviving conditional suffix:** the reviewed forced critical-level cubic,
complete divisor/norm/RH identities and Euler integration survive. They
can now use a primitive scalar pencil and the quantitative constraint (2).
The previous finite-contact \(7/13/9\) implications remain valid; for this
nodal d=0 scope the lower bound twelve also holds without third-component
contact. Nothing here treats the cuspidal case \(\rho=0\) in (1)--(2).

**Strongest next discriminator / changed action:** stop testing polynomial
composition and stop requiring a crossing with another active image to
obtain a retained-degree budget. Audit the actual normalization fibres over
the *own* node first. Any proposed profile with \(\mu<12+N_0\), or
\(\chi_c(H^{-1}(0))>-6\), is impossible under the frozen charts. For
survivors compute the remaining source boundary data and the other nodal
level against (2), rather than assuming the Euler-atypical set has size two.

**Cross-profile transfer:** the primitive-pullback lemma works for the
m=7 and m=9 scalar polynomials whenever their target critical locus is
finite. The node argument transfers only with the same full smooth-chart
adapter: a single degree-one missing prime of transverse order \(e\)
over an ordinary node forces \(r\ge e+N_q\); several such separated
primes force \(r\ge\sum e_i+N_q\). This is a local retained-capacity
restriction, not a replacement for their complete residual ledgers.

Exact input and result hashes, the frozen base, and a digest of the precise
two-file uncommitted payload are recorded in `freeze.json`. No shared state
has been edited and no promotion is requested without independent review.
