# The same-normalization logarithmic infinity balance

Date: 2026-09-09.
Research base: `itpplasma/jc2@0eff83bc2e784242b5c1d36850b860135a93a7df`.
Status: author paper calculation; independent review pending.
JC2 remains OPEN. This computes the infinity correction; it does not prove
that the boundary is empty and is not presented as a terminal theorem.

## 1. One compactification of the actual map

Keep the exact finite normalization
\(\pi:X\to\mathbb A^2_{r,s}\) of the hypothetical plane Keller map,
with original source \(U=\mathbb A^2\subset X\), boundary lines \(E_j\),
and retained companion divisor \(C\) from
`docs/conductor-companion-intersection.md`.
Let \(d(r,s)\) be a reduced equation of the complete target nonproper curve
\(\Delta\), and let \(D=\deg d\).

Normalize \(\mathbb P^2\) in the SAME field extension
\(\mathbb C(x,y)/\mathbb C(P,Q)\). This gives a finite normal projective
map \(\bar\pi:\bar X\to\mathbb P^2\), whose inverse image of the original
affine target is exactly \(X\). Thus no new finite normalization or
unrelated cover is substituted for the one in the conductor proof.

Take a projective resolution
\(g:W\to\bar X\) which also resolves the support of the inverse image of
\(\bar\Delta\cup L_\infty\), including the closures of all \(E_j\), all
components of \(C\), and the exceptional divisors. Here
\(L_\infty\subset\mathbb P^2\) is the target line at infinity.
Put \(q=\bar\pi\circ g\).

**The map \(\bar\pi\) is finite; the resolved map \(q\) is generally only
proper and generically finite.** No finiteness of \(q\) is assumed after
introducing exceptional curves. The derivation \(V_d\) of the function
field defines the SAME rational vector field on \(W\); its regularity
at infinity is not assumed.

Existence here uses normalization finiteness and projective resolution of
surfaces/divisors over \(\mathbb C\). No particular favorable configuration
of the resolved boundary is inserted into the construction.

## 2. The full logarithmic two-form divisor

On the target put

\[
\eta=\frac{dr\wedge ds}{d(r,s)}.
\]

On \(\mathbb P^2\),

\[
\operatorname{div}(dr\wedge ds)=-3L_\infty,
\qquad \operatorname{div}(d)=\bar\Delta-DL_\infty.
\]

Let \(R_q\) be the zero divisor of the determinant of the differential of
\(q\), viewed as a section of
\(\omega_W\otimes q^*\omega_{\mathbb P^2}^{-1}\).
It includes the exceptional contributions of the resolved map. Pullback
of the actual rational two-form gives the exact identity

\[
\boxed{\operatorname{div}_W(q^*\eta)
 =R_q+(D-3)q^*L_\infty-q^*\bar\Delta.}                    \tag{JINF1}
\]

This is simply the determinant rule for pullback of a top differential
form, applied to the SAME map, and retains every prime divisor of \(W\).
It is not an affine class-group calculation with its infinity terms erased.

At the generic point of the strict transform of an affine boundary line
\(E_j\), the ramification coefficient is \(e_j-1\) and the coefficient
of \(q^*\bar\Delta\) is \(e_j\). Thus (JINF1) gives coefficient \(-1\).
At the generic point of each retained companion component, the map is
unramified and the pullback of the reduced target curve has multiplicity
one, so the coefficient is again \(-1\).

For ANY remaining prime divisor \(Z\subset W\), including every divisor
at infinity and every exceptional divisor above an affine singularity,
set

\[
a_Z=\operatorname{ord}_Z(q^*L_\infty),\quad
b_Z=\operatorname{ord}_Z(q^*\bar\Delta),\quad
k_Z=\operatorname{ord}_Z(R_q).
\]

Its coefficient in (JINF1) is exactly

\[
 k_Z+(D-3)a_Z-b_Z.                                       \tag{JINF2}
\]

These are valuations of the fixed map, not independent free budget
parameters. No universal inequality bounding their combination has been
proved in this note. In particular, exceptional curves must not be dropped
from (JINF1) before intersecting it with a completed boundary curve.

## 3. Residue on a completed boundary line

Fix \(E_j\to D_i\), and use the conductor coordinates already fixed in
the repository:

\[
E_j=\mathbb A^1_w,\qquad \widetilde D_i=\mathbb A^1_t,
\qquad t=\psi_j(w),\qquad f_j=\deg\psi_j,
\]

\[
H_i(t)\text{ the conductor polynomial},\qquad
c_i=\deg H_i,\qquad
h_j(w)=\frac{H_i(\psi_j(w))}{\psi_j'(w)}\in\mathbb C[w].
\]

The normalized target residue of \(\eta\) on \(D_i\) is
\(\beta_i=\gamma_i\,dt/H_i(t)\), for a nonzero scalar \(\gamma_i\),
with the scalar depending on the fixed conductor normalization. At a
smooth generic ramification point, pullback of a logarithmic residue
multiplies it by the ramification index. Consequently the residue on the
strict transform \(\widehat E_j\) is the rational one-form

\[
\rho_j=e_j\,\psi_j^*\beta_i
       =\gamma_i e_j\,\frac{dw}{h_j(w)}.                  \tag{JINF3}
\]

The generic calculation determines the rational form everywhere on the
normalization of \(\widehat E_j\). Quotient corrections in local
intersection theory do not change this rational identity. They remain in
the ambient divisor (JINF1).

The normalization of the projective closure of \(E_j\) is \(\mathbb P^1\)
with one point \(\infty_j\) added to the original affine line. Resolution
makes its strict transform this smooth curve. The polynomial \(\psi_j\)
extends to a morphism of projective lines, with ramification index \(f_j\)
at that point over \(t=\infty\).

At target infinity,
\(\operatorname{ord}_\infty(dt/H_i)=c_i-2\).
For a differential pulled back by a map with local ramification index
\(f_j\), its order becomes \(f_j\) times the old order plus \(f_j-1\).
Therefore (JINF3) yields, from the actual global logarithmic pullback,

\[
\operatorname{ord}_{\infty_j}(\rho_j)
 = f_j(c_i-2)+(f_j-1)
 = f_j(c_i-1)-1.                                        \tag{JINF4}
\]

The affine conductor theorem gives

\[
N_j=\deg h_j=f_j(c_i-1)+1.
\]

Thus

\[
\boxed{\operatorname{div}_{\mathbb P^1}(\rho_j)
 =-\operatorname{div}_0(h_j)+(N_j-2)[\infty_j].}            \tag{JINF5}
\]

Its degree is \(-2\), exactly the canonical degree of \(\mathbb P^1\).
The infinity term has been computed, not suppressed.

## 4. The Hamiltonian has the precisely corresponding pole

For the actual vector field

\[
V_d=d_r(P,Q)D_2-d_s(P,Q)D_1,
\]

one has on the common function field

\[
\iota_{V_d}\pi^*\eta=-\frac{d(d(P,Q))}{d(P,Q)}.
\]

Comparison at the generic logarithmic pole along \(E_j\) shows
\(\rho_j(V_d|_{E_j})=e_j\). In the fixed conductor normalization this
recovers the repository identity
\(V_d|_{E_j}=\gamma_i^{-1}h_j(w)\,\partial_w\).
Its unique rational extension to \(\widehat E_j=\mathbb P^1\) therefore has

\[
\boxed{\operatorname{div}_{\mathbb P^1}(V_d|_{\widehat E_j})
 =\operatorname{div}_0(h_j)+(2-N_j)[\infty_j].}             \tag{JINF6}
\]

In particular, its pole order at infinity is \(N_j-2\) when \(N_j>2\);
it is nonzero and regular there when \(N_j=2\). The same order follows
directly from \(z=1/w\):

\[
h_j(w)\partial_w=-z^2h_j(1/z)\partial_z.
\]

This direct check agrees with, rather than replaces, the global logarithmic
calculation (JINF1)-(JINF4).

## 5. The exact failure of the degree-only contradiction

The positive affine zero length \(N_j\) does NOT contradict the degree-two
tangent bundle of \(\mathbb P^1\). The missing contribution is exactly
\((2-N_j)[\infty_j]\), and their sum is always two.
For example \((w^2-1)\partial_w\) has two affine zeros and no zero or pole
at infinity. The example \((w^3-w)\partial_w\) has three affine zeros
and a simple pole at infinity. These are divisor calibrations, not claimed
Keller counterexamples.

The first unsupported inference of the proposed degree-only finish is:

> the actual rational lift has no pole, or a uniformly smaller pole,
> at infinity.

It does have the pole allowed by (JINF6). Proving that the full global
resolved Keller geometry forbids these simultaneous poles would be a NEW
statement beyond the canonical degree/residue identity. Negativity,
class-group relations, or monodromy must supply a genuine extra constraint
on (JINF1)-(JINF2), rather than repeat the degree identity.

The finite algebra \(\mathbb C[w]/(h_j)\) also supplies no contradictory
Weyl action: \(h_j\partial_w\) acts as zero on it, whereas
\(\partial_w\) does not descend for nonconstant \(h_j\), because
\(h_j\nmid h_j'\) in characteristic zero.

## 6. Dimension and source boundaries

The plane-specific step is that a completed affine boundary line is a
CURVE \(\mathbb P^1\), on which a rational one-form has canonical degree
\(-2\). In `docs/control-normalization.md`, the exact rank-three control
has an affine boundary SURFACE. Its residue is a two-form, and the
projective-line calculation (JINF4)-(JINF6) does not apply to that surface.
No dimension-independent boundary-emptiness claim has been inferred.

The local conductor and Hamiltonian identities are consumed from
https://github.com/itpplasma/jc2/blob/0eff83bc2e784242b5c1d36850b860135a93a7df/docs/conductor-companion-intersection.md .
The control is
https://github.com/itpplasma/jc2/blob/0eff83bc2e784242b5c1d36850b860135a93a7df/docs/control-normalization.md .
The projective divisor and coordinate calculations above are supplied in
full; no priority claim is made. Resolution/normalization existence is
standard characteristic-zero algebraic geometry and is not a proof of any
new inequality at infinity.

This note does not prove the required whole-matrix impossibility theorem,
HC4 R7, or a carrier-level map from this conductor algebra to a rank-seven
Hessian algebra. All terminal claims remain open.
