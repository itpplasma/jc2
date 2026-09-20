# E continuation: Bezout descent reduces denominator clearing to a finite infinity matrix

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Authoring route: GPT-6 Astra Pro. Pre-write main: `8427ed9fadf4843faa0b88938019abed661276f7`.
No CAS, gate, Lean or independent review is claimed.

## 0. Exact question

E-GENERIC/14--15 give a source-global stable Hamiltonian
[
\mathscr H=\Delta_QD_0-\Delta_PD_Q
]
on the finite-boundary lattice, while the desired bounded step uses the
undivided (D_0). Division by (Delta_Q) is legal in the generic value
algebra but not automatically in a source subspace.

This packet proves that the division problem has no infinite-dimensional
part: after one base discriminant multiplier it reduces to a finite
principal-part problem at the (Q)-poles.

## 1. Polynomial Bezout identity

Let
[
\Delta(t,q)\in\mathbf C[t,q]
]
be monic and squarefree in (q), of degree (d). Put
[
\delta(t)=\operatorname{Res}_q(\Delta,\Delta_q)\ne0.
]
The Sylvester identity gives polynomials (A,B\in\mathbf C[t,q]) with
[
oxed{A\Delta+B\Delta_q=\delta(t).}                 	ag{1.1}
]
We may take (deg_qB<d). This is the standard resultant Bezout identity;
no inverse in an unspecified source ring is assumed.

For any source function (f),
[
\mathscr Hf=\Delta_qD_0f-\Delta_tD_qf.
]
Multiplying by (B) and using (1.1) gives
[
\delta D_0f
=
A\Delta D_0f+B\mathscr Hf+B\Delta_tD_qf.
]
Leibniz rewrites the last term:
[
B\Delta_tD_qf
=
D_q(B\Delta_t f)-D_q(B\Delta_t)f.
]
Hence the exact source identity
[
oxed{
\delta D_0f
=
G_f+D_qC_f
}                                                       	ag{1.2}
]
with
[
C_f=B\Delta_t f,
]
[
G_f=A\Delta D_0f+B\mathscr Hf-D_q(B\Delta_t)f.       	ag{1.3}
]

All symbols in (1.2) are literal rational functions on the SAME source.
If (f) is an original polynomial then (C_f,G_f) are original
polynomials. No trace or branch selector enters.

## 2. Finite missing-boundary legality

Let (mathfrak M=I_M^{-1}(A^\vee)^2) be E-GENERIC/15's finite stable
lattice. It is an (A)-module and is (mathscr H)-stable.

At a finite omitted point, multiplication by target polynomials preserves
membership in (mathfrak M_k). Thus for (f\in\mathcal F\subset
\mathfrak M_k), every term in (1.2) belongs to the same finite
missing-point lattice. The only possible failure of
[
C_f\in\mathcal A,qquad G_f\in\mathcal F
]
is at projective (Q)-poles.

This uses the stable finite lattice only at its stated scope; it does not
claim that target multiplication preserves the stronger infinity
filtration.

## 3. The defect is finite dimensional

Fix a (Q)-pole (a) of order (m_a). The legal bounds are
[
v_a(C)\ge m_a+1,qquad v_a(G)\ge2m_a+1.
]
The explicit (C_f=B\Delta_t f) can violate the first bound by only
finitely many Laurent coefficients, because (B\Delta_t) is one fixed
rational function on the complete generic curve. Let
[
J_A(C_f)
]
be the vector of coefficients of the forbidden powers
(z^r, r<m_a+1), at every (Q)-pole, retaining residue fields and all
conjugates. This lies in a finite-dimensional (k=\mathbf C(t))-space
(J_A).

Similarly define the forbidden coefficient vector (J_F(G_f)) below
(2m_a+1).

Equation (1.2) itself imposes a relation between them. Locally
[
D_q\sim u(z)z^{m_a+1}\frac d{dz},
qquad u(0)\ne0.
]
Thus every forbidden coefficient of (D_qC_f) is a linear function of the
finite forbidden jet of (C_f). Since (delta D_0f) is already legal at
infinity (C0/e-residue-transport/05), one has
[
oxed{
J_F(G_f)=-J_F(D_qC_f).
}                                                       	ag{3.1}
]
Therefore there is only ONE finite infinity-defect vector, not two
independent defects.

## 4. Exact repair criterion

Let
[
\operatorname{pp}_\infty:\mathcal A_{\rm finite}
\longrightarrow J_A
]
denote the principal-part map from functions satisfying all finite
missing-point bounds but with no infinity restriction. Its legal kernel is
exactly (mathcal A).

A bounded correction for (delta f) exists if and only if the defect
(J_A(C_f)) lies in the image of the same principal-part map restricted to
functions (r) whose (D_qr) has no new finite-boundary defect. In that
case choose such (r), put
[
a=C_f-r,
qquad
g=G_f+D_qr.
]
Then (a\in\mathcal A), and (3.1) makes (g\in\mathcal F), while
[
\delta D_0f=g+D_qa.
]

Conversely any legal decomposition of (delta D_0f) differs from (1.2)
by precisely such an (r). Hence this finite principal-part condition is
necessary and sufficient.

This is just the divisor exact sequence on the complete curve, applied to
the explicitly fixed source lattice; no dimension count is substituted for
surjectivity.

## 5. Consequence for computation and proof

The denominator-clearing problem is now a finite matrix problem once complete
bases of the relevant Riemann--Roch spaces are certified. Its matrix consists
only of Laurent coefficients at the actual (Q)-poles. It retains:

* every infinity point and residue degree;
* the exact pole order (m_a);
* every finite missing-boundary constraint through (mathfrak M);
* the literal source functions (A,B,\Delta,\Delta_t);
* the base discriminant factor (delta(t)).

A vanishing determinant/minor statement for this matrix would be a genuine
source-forcing theorem. A nonzero cokernel vector would be an exact surviving
infinity class. Either outcome is stronger than the previous statement
"division by (Delta_q) may be illegal."

## 6. Why a base multiplier cannot hide the obstruction

The multiplier (delta(t)) is a unit on the generic (P)-fiber. It changes
no (Q)-pole valuation. Therefore it cannot repair a failed infinity bound.
Its only role is to replace the value-algebra inverse of (Delta_q) by the
literal polynomial Bezout identity (1.1).

At exceptional finite parameters, zeros of (delta(t)) must be retained in
the polynomial lattice/Smith-form analysis; they are not cancelled.

## 7. Controls

For a simple (Q)-pole (m=1),
[
D_q\sim u z^2d/dz.
]
A correction coefficient of order (z^0) is invisible to (D_q), whereas
a (z^{-1}) coefficient maps to order (z^0). Thus the local jet matrix
has a genuine kernel; one must solve the full global principal-part problem
rather than invert a diagonal order count.

For the localized hyperelliptic controls, the same finite matrix may have a
nonzero defect. This does not refute a whole-plane theorem because their
source ring is not (mathbf C[x,y]).

## 8. Remaining theorem

The exact open statement is now:

> For the actual whole-plane Keller source and the distinguished E section,
> the finite infinity defect vector produced by (1.2) belongs to the legal
> principal-part image.

Equivalently, prove the corresponding finite cokernel class vanishes by a
whole-plane source identity. This packet does not prove that final
vanishing.

Fresh Luna obligations: verify (1.1)--(1.3), the finite-lattice membership,
the local (D_q) jet map, and the necessity/sufficiency of the repair
criterion. No E or JC2 closure is claimed.
