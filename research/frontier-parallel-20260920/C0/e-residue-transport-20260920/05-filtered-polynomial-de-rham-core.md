# E continuation: the remaining obstruction is a filtered polynomial de Rham class

20 September 2026. **AUTHOR-PROOF / reduction; fresh Luna review required.**
Authoring route: GPT-6 Astra Pro. Pre-write main: `cefdd4148f0bad3754df1905c4257dd896d2d8c6`.
No CAS, gate, Lean or independent review is claimed.

## 0. Purpose

E-GENERIC/15 identifies the stable finite-boundary lattice
[
\mathfrak M=I_M^{-1}(A^\vee)^2
]
and shows that the finite pole bounds of the E transport problem are already
source-global. Its remaining mismatch is at projective infinity. This note
separates two issues which should not be conflated:

* the literal Keller derivation (D_0) preserves the E infinity filtration;
* the denominator-cleared Hamiltonian (mathscr L) can lose that filtration.

Thus infinity loss of (mathscr L) is an artifact of denominator clearing,
not the original one-step obstruction. The actual unresolved class is a
filtered polynomial de Rham class at the finite missing boundary.

## 1. Literal (D_0) has no infinity defect

On the complete generic (P)-fiber write at a (Q)-pole (a)
[
Q=u z^{-m},qquad u\in\mathcal O_a^*.
]
The coefficientwise derivation defining (D_0) fixes (Q). In the local
coordinate (z),
[
0=D_0(Q)=\delta_z(u)z^{-m}-m u z^{-m-1}D_0(z),
]
hence
[
D_0(z)=\frac{z\,\delta_z(u)}{m u}.
]
Therefore (D_0(z)\in z\mathcal O_a): the literal horizontal Keller field
is regular and tangent at every (Q)-pole of the generic curve. Consequently
for every rational function (f),
[
v_a(D_0f)\ge v_a(f).
]
In particular (D_0) preserves both infinity thresholds occurring in
(mathcal F) and (mathcal A).

By contrast E-GENERIC/15's estimate for the global Hamiltonian
(mathscr H=\Delta_QD_0-\Delta_PD_Q) loses up to ((d-1)m). This loss
comes from multiplication by the high-pole coefficient (Delta_Q(P,Q)).
It must not be promoted to an obstruction for (D_0) itself.

## 2. (D_Q\mathcal A) cannot repair a bad infinity term anyway

At the same pole,
[
D_Q=\frac1{Q_z}\frac d{dz}
]
up to the coefficientwise convention. Since (v(Q_z)=-m-1),
[
v_a(D_Q h)\ge v_a(h)+m.
]
Thus
[
h\in\mathcal A,quad v_a(h)\ge m+1
\Longrightarrow
v_a(D_Qh)\ge2m+1,
]
which is already the (mathcal F) threshold. Hence a correction
(D_Qh) cannot cancel any term of order below the (mathcal F) threshold.
The bounded equation
[
D_0f=g+D_Qh,qquad f,g\in\mathcal F, h\in\mathcal A
]
has no independent infinity-repair freedom: infinity is automatically legal
on both terms once (f,h) satisfy their stated bounds.

Therefore the one-step obstruction is entirely the finite missing-point
principal-part class already measured by the E residue functional (Lambda).

## 3. Exact filtered polynomial complex

Return to the original source (S=\mathbf C[x,y]). Let
[
M_F=S\cap\mathcal F,qquad M_A=S\cap\mathcal A,qquad
M_B=S\cap\mathcal B
]
be the finite free (mathbf C[P])-lattices of C0/e-residue-transport/03.
Define the two-term filtered source complex
[
K^0=M_A
\xrightarrow{\ D_Q\ }
K^1=M_B/M_F.
]
For (f\in M_F), its horizontal derivative gives
[
\Theta(f)=[D_0f]\in H^1(K)=M_B/(M_F+D_QM_A).
]

The generic fiber of (H^1(K)) is one-dimensional and its coordinate is
exactly (Lambda(f)). Thus the remaining E producer is equivalent to the
vanishing of one specified class in this **filtered polynomial source
complex**. Ordinary polynomial de Rham exactness proves only that
(D_0f) has an unrestricted polynomial primitive; it does not put that
primitive in (M_A).

This is the same logical shape as A0's reviewed restricted-primitive gap:
acyclicity of the ambient polynomial de Rham complex does not imply
acyclicity of a valuation-filtered subcomplex.

## 4. Rees formulation

Let the complete finite missing divisorial valuations be (v_1,\ldots,v_s).
For the finite thresholds defining (M_A,M_F,M_B), form the multi-Rees
modules
[
\mathcal R(M)=
\bigoplus_{\nu\in\mathbf Z^s}
F_\nu(M)\,T^\nu,
qquad
F_\nu(M)=\{f\in S:v_i(f)\ge\nu_i\ \forall i\}.
]
The bounded primitive problem is a homogeneous cohomology problem for the
Rees lift of the Keller de Rham differential. A theorem asserting exactness
of the relevant homogeneous degree would close the generic E bridge.
Forgetting the Rees grading recovers the ordinary exact polynomial complex
and therefore loses precisely the information at issue.

This gives a finite algebraic target: prove the required homogeneous
cohomology vanishes for the actual Keller divisorial filtration, or exhibit
its nonzero source class. No compactification flow or anonymous cover is
needed for this formulation.

## 5. Mandatory control

The localized hyperelliptic and quartic controls remain legal because their
source rings are not (\mathbf C[x,y]); their filtered complexes can have
the corresponding nonzero class. Any proposed Rees-exactness theorem must
use a genuinely whole-plane Keller hypothesis and must be tested against
those controls after removing that hypothesis.

The argument also explains why the stable module (mathfrak M) of
E-GENERIC/15 is useful but not terminal: stability under the
denominator-cleared Hamiltonian does not imply exactness of this filtered
(D_Q)-complex.

## 6. First open implication

The lane is reduced to the following source theorem:

> For the actual divisorial filtration arising from the complete missing
> boundary of a polynomial Keller map, the distinguished class
> (Theta(f_*)) in the relevant homogeneous Rees/de Rham quotient vanishes.

Equivalently one may prove that this class is necessarily nonzero and then
derive an incompatible independent source evaluation. No such theorem is
proved here.

Fresh Luna review should check the local infinity formulas, compare the
filtered complex with C0/e-residue-transport/03, and verify that no claim of
ambient-to-filtered exactness has slipped into the reduction.
