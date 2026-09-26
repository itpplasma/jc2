# Local exponents of the actual Keller relative module

9 September 2026. This paper argument concerns the actual polynomial relative module of a reduced plane Keller pair. The intermediate results are author proofs, with independent review pending.

**Result:** no exclusion of the remaining local monodromy was proved. For the actual reduced Keller module, the exact pole space is governed by the full operator \(T_a-I\), including its unipotent part. A canonical finite lattice exists inside the module. Integral residue eigenvalues alone leave a nilpotent-residue obstruction. The full Keller two-form identity was also tested on the actual compactification; the first unresolved implication remains the vanishing of these pole spaces.

The intermediate arguments below are author proofs with checked primary comparisons, not independently reviewed results or historical novelty claims.

Put

\[
 S=\mathbf C[x,y],\quad B=\mathbf C[P],\quad
 \delta=\frac{-P_y\partial_x+P_x\partial_y}{\kappa},\quad
 \nabla=\frac{Q_y\partial_x-Q_x\partial_y}{\kappa},\quad
 M=S/\delta S.
\]

Use the checked Kaliman reduction in `irreducible-fiber-genus.md` so that every \(P\)-fiber is irreducible. All fibration invariants below concern that reduced coordinate. The established project inputs are \(\delta Q=1\), \(\nabla P=1\), \(\nabla Q=0\), commutation, \(\ker\delta=B\), torsionfreeness of \(M\) over \(B\), and bijectivity of its induced \(\nabla\). Friedland's saturated quotient and this polynomial quotient agree by torsionfreeness; the plane de Rham calculation below proves actual bijectivity.

Here are the two module arguments to keep that distinction explicit. If \((P-a)f=\delta g\), reduction to the smooth irreducible fiber makes the restriction of \(g\) constant: its derivative under the nonzero curve derivation \(\delta\) vanishes. Thus \(g=c+(P-a)h\), and cancellation gives \(f=\delta h\). Multiplication by every \(P-a\) is injective on \(M\), proving \(B\)-torsionfreeness. It follows in particular that \(S\cap\delta(S\otimes_B\mathbf C(P))=\delta S\).

For bijectivity, \(dP,dQ\) identify the two-derivation complex of \(\nabla,\delta\) with the ordinary de Rham complex of \(\mathbf A^2\). Taking \(\delta\)-cohomology first leaves \(B=\ker\delta\) and \(M=\operatorname{coker}\delta\); their remaining differentials are \(d/dP\) and \(\nabla\). The two-column complex has no later differential. Since \(d/dP:B\to B\) is surjective with kernel \(\mathbf C\), while the plane has no positive-degree de Rham cohomology, \(\ker(\nabla:M\to M)=\operatorname{coker}(\nabla:M\to M)=0\). This is a proof on the full module.

## The full module and its generic connection

The Keller frame gives

\[
 \Omega^1_{S/B}=S\,dQ,\qquad d_{S/B}f=(\delta f)dQ,\qquad
 M\simeq H^1(\Omega^\bullet_{S/B}).                    \tag{1}
\]

Thus \([f]\) means \([f\,dQ]\). Lie differentiation along \(\nabla\), which annihilates \(Q\), gives

\[
 \nabla_{\rm GM}[f\,dQ]=[(\nabla f)dQ].                \tag{2}
\]

Also \(dP\wedge df=\kappa\delta(f)\,dx\wedge dy\). Therefore \(M\) is exactly the algebraic Brieskorn module \(\Omega^2/(dP\wedge dS)\), up to a constant factor. Dimca–Saito Theorem 0.3 identifies this with the full Gauss–Manin module when the affine critical locus is empty. Here the Keller condition gives \(dP\ne0\) everywhere, so that hypothesis is automatic. This identification requires neither tameness at infinity nor finite generation over \(B\).

Let \(U=\mathbf A^1\setminus\Sigma\) be an open set where the connection is a vector bundle. Its generic localization is

\[
 E=M\otimes_B\mathbf C(P),\qquad
 r=\dim_{\mathbf C(P)}E=b_1(P^{-1}(u)),\quad u\in U.
\]

Torsionfreeness embeds \(M\) in \(E\). The full module is regular holonomic; its generic connection is regular singular with quasi-unipotent geometric monodromy. Quasi-unipotence permits a nonzero unipotent part and does not mean finite-order monodromy.

## Point-supported extensions

There is no nonzero point-supported \(D_B\)-submodule of \(M\), since all its elements would be \(B\)-torsion. Surjectivity of \(\nabla\) also rules out point-supported quotients.

For completeness, consider a \(D_B\)-module \(H\) supported at \(a\). Multiplication by \(t=P-a\) is locally nilpotent. The Weyl relation gives a vector-space decomposition

\[
 H=\mathbf C[\nabla]\otimes_{\mathbf C}\ker(t:H\to H).
                                                               \tag{3}
\]

Induction on the least power of \(t\) killing an element proves surjectivity of the displayed presentation: if \(t^k h=0\), subtract an appropriate \(\nabla^{k-1}v\) with \(v\in\ker t\) to reduce the order. The identity

\[
 t^j\nabla^jv=(-1)^j j!v
\]

both supplies the coefficient and proves linear independence by taking the highest \(\nabla\)-degree. Thus \(H/\nabla H\simeq\ker t\), which is nonzero whenever \(H\ne0\). Every quotient of \(M\) inherits \(\nabla\)-surjectivity, a contradiction. Decomposing finite support into its points finishes the argument.

This argument concerns the actual polynomial module. It agrees with Dimca–Saito Proposition 1.3, whose no-discrete-support-quotient assertion does not assume isolated singularities at infinity. It also excludes analytic local point-supported quotients: images of finitely many global \(D_B\)-generators in such a quotient are finite polynomials in \(\nabla\) applied to point generators. The polynomial source relations still hold, yielding a nonzero algebraic point-supported quotient if the analytic quotient were nonzero.

## The exact local pole space

Fix \(a\in\Sigma\), set \(t=P-a\), and let \(V\) be the nearby connection fiber. Choose the logarithm of the monodromy so that its residue matrix \(A\) has eigenvalues in \((-1,0]\). In the analytic canonical frame, with \(\mathcal O=\mathbf C\{t\}\),

\[
 E_a^{\rm mer}=\mathcal O[t^{-1}]\otimes V,\qquad
 L_a=\mathcal O\otimes V,\qquad
 \nabla=\partial_t+\frac At,\qquad
 T_a\sim\exp(-2\pi iA).                               \tag{4}
\]

Here \(L_a\) is the Deligne lattice for the stated interval. Deligne II.5.4–5.6 supplies this constant logarithmic normal form. An arbitrary lattice's integer-shifted, potentially resonant residue cannot replace this normalized matrix.

Let \(N_a=D_{\rm an}L_a\). Direct differentiation of a constant \(v\in V\) gives

\[
 \nabla^kv=t^{-k}A(A-I)\cdots(A-(k-1)I)v,\quad k\ge1. \tag{5}
\]

Each \(A-jI\), \(j\ge1\), is invertible. Hence the image of every matrix product in (5) is precisely \(\operatorname{im}A\), and

\[
 N_a=L_a+\mathcal O[t^{-1}]\otimes\operatorname{im}A.  \tag{6}
\]

This module has no point-supported quotient. Its constant generators satisfy \(t\nabla v=Av\), whereas \(t\nabla\) on a point-supported module has only eigenvalues \(-1,-2,\ldots\), by (3). The spectra are disjoint, so every generator maps to zero. Moreover \(N_a\) is torsionfree because it is inside \(E_a^{\rm mer}\).

The actual analytic module \(M_a^{\rm an}\) and \(N_a\) have the same punctured-disc localization. Their intersection inside \(E_a^{\rm mer}\) has point-supported quotients in both. The absence of such quotients proved above forces the intersection to equal both modules. Thus

\[
 \boxed{M_a^{\rm an}=L_a+
       \mathcal O[t^{-1}]\otimes\operatorname{im}A,}              \tag{7}
\]

and, in this frame, as \(\mathcal O\)-modules,

\[
 M_a^{\rm an}/L_a\simeq
   (\mathcal O[t^{-1}]/\mathcal O)\otimes_{\mathbf C}
                    \operatorname{im}A.                        \tag{8}
\]

This also proves that the actual module is the minimal regular extension of its generic connection; that assertion is a consequence of the preceding argument, not an assumed extension property.

On the nonzero generalized eigenspaces of \(A\), both \(A\) and \(T_a-I\) are invertible. On its zero generalized eigenspace, \(A\) is nilpotent and

\[
 \exp(-2\pi iA)-I=A\,H(A),\qquad H(0)=-2\pi i\ne0.
\]

Consequently \(\operatorname{rank}A=\operatorname{rank}(T_a-I)\), and

\[
 M_a^{\rm an}\text{ finite over }\mathcal O
       \iff A=0\iff T_a=I.                            \tag{9}
\]

Integral exponent classes only imply that \(A\) is nilpotent in the normalized interval. A nonzero nilpotent \(A\) still produces every pole order in (5). No new model is needed to see this: it is the local calculation on this actual module.

There is a compatible fiber calculation. Reduction of (1) modulo \(t\) gives \(M/tM\simeq H^1_{\rm dR}(P^{-1}(a))\); this is a direct cokernel identity. Equation (7) gives \(M_a^{\rm an}/tM_a^{\rm an}\simeq V/\operatorname{im}A\), and therefore

\[
 r-b_1(P^{-1}(a))=\operatorname{rank}(T_a-I).           \tag{10}
\]

This is a dimension equality. It asserts no canonical specialization isomorphism with monodromy invariants. Smoothness and irreducibility of the affine fiber do not rule out loss of cohomology at infinity.

## Testing the full Keller identity at the missing boundary

The companion gives more than the exact class \([dQ]=[1]=0\): the actual meromorphic extensions obey

\[
 dP\wedge dQ=\kappa\,dx\wedge dy                       \tag{11}
\]

on every compactification of the original source. The following test uses (11), the actual source coordinate functions, and every coefficient of the relevant local expansion.

Take a smooth resolution of the rational maps \(P,Q\) on a compactification of the original plane. Let \(D\) be a vertical boundary divisor with \(P=a\), and let \(m=\operatorname{ord}_D(P-a)>0\). At a generic smooth point of \(D\), away from the other boundary components, local analytic coordinates \(u,z\) can be chosen with

\[
 P-a=u^m,\qquad Q=\sum_{j\ge -n}q_j(z)u^j.
\]

The root of the initial unit in \(P-a\) is absorbed into \(u\). Let \(j_0\) be the first index with \(q'_{j_0}\ne0\). Such an index exists: otherwise \(dP\wedge dQ\) would vanish on an open set, contradicting (11). Then

\[
 dP\wedge dQ
   =m q'_{j_0}(z)u^{m+j_0-1}du\wedge dz
        +\text{higher powers of }u,
\]

so the full Keller condition forces the exact equality

\[
 \operatorname{ord}_D(dx\wedge dy)=m+j_0-1.           \tag{12}
\]

When the leading coefficient \(q_{-n}\) is nonconstant, this reads \(m-n-1\). Keeping \(j_0\) is necessary: pure \(u\)-terms of \(Q\) disappear from its relative differential, so the order of \(Q\) itself cannot always be substituted.

For an actual polynomial \(f\in S\), write its meromorphic expansion as \(\sum_\ell f_\ell(z)u^\ell\). On the local nearby branches \(u^m=t\), its relative form is

\[
 f\,d_{S/B}Q
   =\sum_{\ell,j}t^{(\ell+j)/m}
                      f_\ell(z)q'_j(z)\,dz.           \tag{13}
\]

Formula (12) controls one divisor order and a leading coefficient. It does not impose that all \(\ell+j\) contributing in (13) are divisible by \(m\), nor prove cancellation of their periods. The exactness of \(dQ\) annihilates its own closed periods; multiplication by \(f\) changes those coefficients to \(f_\ell q'_j\), for which no general exactness follows.

These powers are chart expansions, not a list of Gauss–Manin exponents. Deciding which terms survive in global vanishing-cycle periods requires the boundary gluing and cancellation that this calculation has not supplied. Boundary intersections and other components remain present; none is discarded because the displayed chart avoids them. The calculation therefore does not claim that a nontrivial local monodromy is realized by a Keller map. It identifies the first missing bridge in using the full two-form identity to exclude it: (11)–(13) do not establish that every surviving fractional or logarithmic period coefficient vanishes.

The lifted \(\nabla\) can have poles on these missing charts while remaining polynomial on the original plane. Neither (11) nor polynomiality on the source proves preservation of the Deligne lattice or of the finite normalization. The project's explicit normalization control is consistent with that distinction.

## The unresolved implication and surviving suffix

The source comparison and the local proof produce a global Deligne lattice \(L\subset M\), finite and free over \(B\). Choose polynomial representatives \(f_1,\ldots,f_r\) of a \(B\)-basis of \(L\). The missing assertion is

\[
 [\nabla f_i]\in L\quad\text{for every }i,              \tag{14}
\]

or, equivalently,

\[
 \boxed{\text{actual polynomial Keller companion }Q
      \ \Longrightarrow\ A_a=0\text{ for every finite }a.}      \tag{15}
\]

Polynomiality of \(\nabla f_i\) proves only membership in \(M\). Its coefficients in the generic basis can have precisely the poles in (5). Thus a finite lattice with polynomial representatives is not a finite generating set for the full polynomial quotient.

Nor may \([dQ]=[1]=0\) be multiplied by arbitrary source polynomials: the established multiplier theorem says that if \(M\ne0\), the multipliers preserving \(\delta S\) are exactly \(B\). Changing \(Q\) to \(Q+h(P)\) changes the lift to \(\nabla-h'(P)\delta\), inducing the same connection on \(M\). This does not change its residues.

No proof of (14) or (15) was found. Excluding nonintegral residues alone would settle only the semisimple part of this obligation. Equations (7)–(10) retain its entire nilpotent part and the exact fiber defect.

The absence of a global monodromy-fixed class concerns the intersection \(\bigcap_a\ker(T_a-I)\), after choosing based loops. It is not a statement that each \(T_a\) lacks eigenvalue \(1\), nor that any residue vanishes. Also \(\nabla Q=0\) does not make this Gauss–Manin monodromy a finite group of deck transformations over \(Q\): that inference requires its trajectories to exist along the loop on the entire fiber. The [independent flow report](../research/unconventional-flow-dmodule-20260909.md) identifies escape to infinity as the missing completeness premise. The local boundary calculation above retains that possibility.

The conditional suffix survives: (15) removes every finite pole space, so \(M=L\) is finite over \(B\). Friedland's coordinate criterion then applies to the nonsingular polynomial with irreducible fibers. In polynomial coordinates \(P,T\), the Keller determinant forces \(Q=cT+h(P)\), \(c\ne0\). Transporting through the target automorphism recovers automorphy of the original pair. The missing premise is not established by this suffix.

## Primary provenance

**Dimca–Saito.** Alexandru Dimca and Morihiko Saito, *Algebraic Gauss-Manin Systems and Brieskorn Modules*, [arXiv:math/9906129v2](https://arxiv.org/pdf/math/9906129v2), 14 December 1999. Directly inspected Theorems 0.3 and 0.5, Proposition 1.3, and Sections 3.1–3.3; the separate source worker checked the same adapter. The empty affine critical locus supplies \(M=G_P\). The pole-part diagram specializes to

\[
 0\longrightarrow L\longrightarrow M\longrightarrow
 \bigoplus_{a\in\Sigma}\mathcal P_a(E'_{a,\infty},T_a)
 \longrightarrow0.
\]

This is a \(B\)-module quotient: \(L\) need not be a \(D_B\)-submodule. All infinity vanishing-cycle eigenspaces, including eigenvalue \(1\), enter. The no-point-supported-quotient assertion of Proposition 1.3 has no additional infinity hypothesis. The local proof above recovers the required consequences directly.

**Deligne.** Pierre Deligne, *Équations différentielles à points singuliers réguliers*, Lecture Notes in Mathematics **163** (1970), [author's IAS scan](https://publications.ias.edu/sites/default/files/Number9.pdf). Directly inspected II.5.4, II.5.5(ii), and II.5.6, printed pp.94–96: prescribed-residue extension, constant logarithmic normal form, and monodromy exponential under nonresonance. Distinct residue eigenvalues in \((-1,0]\) satisfy the stated nonresonance condition. This is the precise source for (4), rather than an assertion about arbitrary residue representatives.

**Friedland.** Shmuel Friedland, *Some finitely generated modules and cohomologies and the Jacobian conjecture*, Annales Polonici Mathematici **76** (2001), **101–112**, DOI [10.4064/ap76-1-10](https://doi.org/10.4064/ap76-1-10), [publisher PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/85208). Directly inspected Theorem 1 and Corollary 2, printed pp.105–106. His Hamiltonian is \(\kappa\delta\), giving the same quotient. Finite generation is an explicit hypothesis, which remains unproved here.

The report claims no dimension-independent exclusion of the project's three-variable control, no derivation stability of the finite normalization, no omitted boundary components, and no polynomial inverse or Keller counterexample. Its endpoint is (15), with the actual pole space and the failed boundary-exponent bridge displayed above.
