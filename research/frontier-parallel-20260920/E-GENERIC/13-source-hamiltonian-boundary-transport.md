# E-GENERIC 13: source-forced Hamiltonian transport on the actual boundary ring

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-5.6 Sol. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, repository gate, Lean run, or independent review is asserted.

This packet responds to the current PLAN E-T/E-V requirement and, in
particular, to its warning that a boundary component must not be identified
with its normalization without proof.

Pre-write main: \`6a470cfedbc5993b1bd5a8876cee98236d6783d5\`.
The rewritten AGENTS/workflow, current PLAN, the reviewed E-GENERIC/08 scope,
and the concurrent valuative-row packet were read before this write.

## 0. Safe source object: keep the boundary ring distinct from its normalization

Let
\[
F=(P,Q):\mathbf A^2\to\mathbf A^2,\qquad J(P,Q)=\kappa\in\mathbf C^*,
\]
and let
\[
R=\mathbf C[P,Q]\subset S=\mathbf C[x,y]\subset L=\mathbf C(x,y).
\]
Let \(A\) be the finite normalization of \(R\) in \(L\),
\(X=\operatorname{Spec}A\), and \(U=\operatorname{Spec}S\hookrightarrow X\)
the actual source open immersion.

Fix one reduced missing irreducible component
\[
E\subset X\setminus U
\]
with prime ideal \(I_E\subset A\). Write
\[
B_E=A/I_E.
\]
Do **not** assume that \(B_E\) is normal.

The reviewed/source boundary package gives a finite bijective normalization
\[
\nu_E:\mathbf A^1_w=\operatorname{Spec}\mathbf C[w]\longrightarrow E.
\]
Thus
\[
B_E\subset\mathbf C[w]
\]
is a finite birational subring with the same fraction field \(\mathbf C(w)\).
This distinction is retained throughout.

Let \(D=\pi(E)\) be the irreducible target image, with reduced equation
\[
H(U,V)=0.
\]
Its normalization is
\[
\nu_D:\mathbf A^1_t\to D,\qquad
t\longmapsto(p_D(t),q_D(t)).
\]
The map on normalizations is a polynomial
\[
t=\psi(w),\qquad \deg\psi=f_E,
\]
so
\[
P|_{E^\nu}=p(w)=p_D(\psi(w)),\qquad
Q|_{E^\nu}=q(w)=q_D(\psi(w)).
\]

The selected target coordinates are chosen so that \(D\) is finite over the
\(P\)-axis, hence \(p'(w)\not\equiv0\).

Put
\[
\mathcal U=H(P,Q)\in R\subset A.
\]

## 1. The finite normalization ring is inside the original polynomial ring

The elementary inclusion used below is safe without any boundary-normality
assumption:
\[
\boxed{A\subset S.}                                      \tag{1.1}
\]

Indeed every \(a\in A\) is integral over \(R\), so the same monic polynomial
also shows that \(a\) is integral over \(S\supset R\). Since \(a\in L\) and
\(S=\mathbf C[x,y]\) is integrally closed, \(a\in S\).

Consequently every element of the ACTUAL boundary ring \(B_E=A/I_E\) has a
lift in the original polynomial ring \(S\). This is weaker than saying that
the normalization coordinate \(w\) lifts: \(w\) need not belong to \(B_E\).

## 2. A Hamiltonian derivation descends to the actual boundary ring

For \(a\in B_E\), choose any lift
\[
Z_a\in A\subset S.
\]
Define provisionally
\[
\partial_E(a)
=
J(Z_a,\mathcal U)|_E.                                   \tag{2.1}
\]

We prove that this is well-defined and belongs to \(B_E\).

At the generic point of \(E\), use a DVR uniformizer \(s\) and the
normalization residue parameter \(w\). Write
\[
\mathcal U=s^{e_E}u_0(w)+O(s^{e_E+1}),
\qquad u_0\ne0,
\]
and
\[
Z_a=a(w)+O(s).
\]

As usual,
\[
v_E(dP\wedge dQ)=e_E-1
\]
and the Keller identity gives
\[
v_E(dx\wedge dy)=e_E-1.
\]
Therefore
\[
dZ_a\wedge d\mathcal U
=
a'(w)e_Eu_0(w)s^{e_E-1}\,dw\wedge ds+O(s^{e_E}),
\]
so
\[
v_E(J(Z_a,\mathcal U))\ge0.                              \tag{2.2}
\]

The source polynomial \(J(Z_a,\mathcal U)\) is regular on \(U\). Its possible
pole divisors on the normal surface \(X\) are therefore boundary components.
Those components are pairwise disjoint in the reviewed boundary package.
After shrinking around \(E\), (2.2) leaves no negative height-one valuation.
Normality of \(X\) then makes \(J(Z_a,\mathcal U)\) regular on a neighborhood
of all of \(E\), including isolated singular points of \(X\). Its restriction
is an element of \(B_E\).

If \(Z_a'\) is another lift, then
\[
K=Z_a-Z_a'\in I_E.
\]
Write \(v_E(K)=r\ge1\). The same local wedge calculation gives
\[
v_E(J(K,\mathcal U))\ge r\ge1,
\]
so its restriction to \(E\) is zero. Thus (2.1) is independent of the lift.

The Poisson bracket is a derivation in its first argument, hence
\[
\boxed{
\partial_E:B_E\to B_E
}
\]
is a genuine \(\mathbf C\)-derivation forced by the ORIGINAL polynomial
source.

This is already a source-forcing implication: no compactified logarithmic
lift or boundary normality is assumed.

## 3. Explicit formula on the normalization

Pull (2.1) to \(\mathbf C[w]\). The local calculation above shows that there
is one rational function \(\gamma_E(w)\in\mathbf C(w)^*\), independent of
\(a\), with
\[
\boxed{
\partial_E(a)
=
\gamma_E(w)\,a'(w)
\quad\text{for every }a\in B_E.
}                                                        \tag{3.1}
\]

Compute it using \(a=p=P|_E\). By the chain rule,
\[
J(P,\mathcal U)
=
\kappa H_V(P,Q).
\]
Therefore
\[
\boxed{
\gamma_E(w)
=
\kappa\,\frac{H_V(p(w),q(w))}{p'(w)}.
}                                                        \tag{3.2}
\]

The derivative relation
\[
H_U(p,q)p'+H_V(p,q)q'=0
\]
equivalently gives
\[
\gamma_E(w)
=
-\kappa\,\frac{H_U(p(w),q(w))}{q'(w)}
\]
where the displayed quotient is interpreted in the common function field.
No division by a polynomial which might vanish at isolated points is used in
the definition of the derivation.

Thus
\[
\boxed{
\gamma_E(w)\frac d{dw}(B_E)\subset B_E.
}                                                        \tag{3.3}
\]

Equation (3.3) is the normalized-curve replacement for the stronger
E-GENERIC/10--12 assertions that required a lift of the normalization
coordinate itself.

## 4. Relation to the target conductor

Let
\[
A_D=\mathbf C[p_D(t),q_D(t)]
\simeq \mathbf C[U,V]/(H)
\subset
\mathbf C[t]
\]
and let
\[
h_D(t)\mathbf C[t]
\]
be its conductor in the normalization.

The complete-intersection finite-duality calculation written in
E-GENERIC/12 gives a scalar \(\lambda\in\mathbf C^*\) with
\[
H_V(p_D,q_D)=\lambda h_D p_D',
\qquad
-H_U(p_D,q_D)=\lambda h_D q_D'.                          \tag{4.1}
\]

Substitute
\[
p=p_D\circ\psi,\qquad q=q_D\circ\psi.
\]
Then (3.2) becomes
\[
\boxed{
\gamma_E(w)
=
\Lambda\,
\frac{h_D(\psi(w))}{\psi'(w)}
}
\qquad
(\Lambda\in\mathbf C^*).                                \tag{4.2}
\]

Hence the source-forced derivation on the actual possibly nonnormal boundary
ring is
\[
\boxed{
\partial_E
=
\Lambda\,\frac{h_D(\psi)}{\psi'}\,\frac d{dw}.
}                                                        \tag{4.3}
\]

This is an exact tangential transport law. Poles of the rational coefficient
are allowed a priori; equation (3.3) says precisely that they are cancelled
on the ACTUAL subring \(B_E\).

If later review promotes the stronger QS statement \(E\simeq\mathbf A^1\)
as a scheme, then \(B_E=\mathbf C[w]\), and (3.3) forces
\(\gamma_E\in\mathbf C[w]\). In that stronger scope E-GENERIC/10--12 recover
their polynomial conductor identity. The present theorem does not assume it.

## 5. The target Hamiltonian field is preserved exactly

The target curve ring
\[
A_D\hookrightarrow B_E
\]
is generated by
\[
p_D(\psi)=p,\qquad q_D(\psi)=q.
\]

Equation (3.2) gives
\[
\partial_E(p)
=
\kappa H_V(p,q),
\qquad
\partial_E(q)
=
-\kappa H_U(p,q).                                       \tag{5.1}
\]

Therefore the derivation on \(B_E\) extends the intrinsic tangent Hamiltonian
derivation
\[
\boxed{
\theta_D
=
\kappa\left(
H_V\frac{\partial}{\partial U}
-
H_U\frac{\partial}{\partial V}
\right)
}
\]
on \(A_D\).

On the target normalization, (4.1) identifies
\[
\theta_D
=
\Lambda\,h_D(t)\frac d{dt}.                             \tag{5.2}
\]

Thus the WHOLE polynomial Keller source forces a finite differential-algebra
extension
\[
\boxed{
(A_D,\theta_D)
\longrightarrow
(B_E,\partial_E).
}                                                        \tag{5.3}
\]

This object survives every distinction emphasized by the current PLAN:
source boundary versus normalization, normal residue versus tangential
motion, and finite value algebra versus source-field trace.

## 6. Smooth target images are forced to degree one WITHOUT assuming E normal

Suppose \(D\) is smooth. Since its normalization is \(\mathbf A^1\),
\[
A_D=\mathbf C[t],
\qquad
h_D=1.
\]
The pullback
\[
t\mapsto\psi\in B_E
\]
is now an actual element of the boundary ring, because \(t\) is a regular
function on \(D\).

After rescaling the derivation by \(\Lambda^{-1}\), (4.3) gives a
\(\mathbf C\)-derivation
\[
\delta:B_E\to B_E
\]
satisfying
\[
\boxed{\delta(\psi)=1.}                                 \tag{6.1}
\]

The finite morphism \(E\to D\) makes \(B_E\) a finite torsion-free module
over the PID \(\mathbf C[\psi]\). Hence it is finite free, of rank
\[
f=f_E.
\]

Choose a \(\mathbf C[\psi]\)-basis \(b_1,\ldots,b_f\). Write
\[
\delta(b)=M(\psi)b
\]
for a matrix
\[
M(\psi)\in M_f(\mathbf C[\psi]).
\]

Let
\[
G(\psi)=
\bigl(
\operatorname{Tr}_{K/\mathbf C(\psi)}(b_i b_j)
\bigr)_{ij}
\]
be the field-trace Gram matrix, where
\[
K=\operatorname{Frac}(B_E).
\]
The extension is separable in characteristic zero. The derivation commutes
with field trace, so
\[
G'
=
M^T G+GM.                                                \tag{6.2}
\]

Let
\[
\Delta(\psi)=\det G\in\mathbf C[\psi]\setminus\{0\}.
\]
Taking determinants in (6.2),
\[
\boxed{
\frac{\Delta'}{\Delta}
=
2\,\operatorname{tr}M
\in\mathbf C[\psi].
}                                                        \tag{6.3}
\]

A nonconstant complex polynomial has a logarithmic derivative with a pole at
each root. Therefore (6.3) forces
\[
\Delta\in\mathbf C^*.
\]

So the trace pairing is perfect everywhere and the finite free algebra
\(B_E/\mathbf C[\psi]\) is etale. A connected finite etale cover of
\(\mathbf A^1_{\mathbf C}\) is trivial. Equivalently, compactify and use
Riemann--Hurwitz. Hence
\[
f=1
\]
and
\[
\boxed{
B_E=\mathbf C[\psi].
}                                                        \tag{6.4}
\]

Thus a smooth target image forces not only tangential degree one but also
the boundary component itself to be a smooth affine line, **without using
the unreviewed stronger boundary-normality premise**.

The classical affine-line nonproper-set consumer may then be applied at its
separately checked scope. It is not part of the proof of (6.4).

## 7. A differential discriminant constraint in the singular case

For singular \(D\), the same differential extension (5.3) remains valid.
The vector field on the normalized target is
\[
h_D(t)\frac d{dt},
\]
so it vanishes exactly on the conductor divisor.

If one passes to the normalized finite cover
\[
\mathbf C[t]\subset\mathbf C[w],\qquad t=\psi(w),
\]
the coefficient in (4.3) is
\[
\frac{h_D(\psi)}{\psi'}.
\]
Thus every tangential ramification point of \(\psi\) which would create a
pole must lie over a zero of \(h_D\), with sufficient multiplicity for the
ACTUAL boundary subring to absorb the transport.

This recovers the support statement of E-GENERIC/11 but now with the correct
boundary-ring scope. It does **not** assert that the normalized derivation
preserves all of \(\mathbf C[w]\); that stronger assertion is equivalent to
the extra divisibility used in E-GENERIC/10--12.

## 8. Why this is a new E-T source object

Current E-T asks for a constraint on the ACTUAL source image under bounded
tangential transport rather than another value-algebra criterion.

The finite differential algebra
\[
(A_D,\theta_D)\to(B_E,\partial_E)
\]
is such an actual source object:

* \(B_E\) is the scheme-theoretic boundary ring, not its normalization;
* \(\partial_E\) is induced by a literal source polynomial Hamiltonian
  \(J(-,H(P,Q))\);
* its normalized coefficient is the conductor-weighted velocity
  \(h_D(\psi)/\psi'\);
* no source-field trace, compactified logarithmic lift, or guessed
  surjectivity is substituted.

The next source-forcing question is therefore finite and explicit:

> Classify finite birational/boundary rings \(B_E\subset\mathbf C[w]\) which
> are stable under
> \[
> (h_D(\psi)/\psi')d/dw,
> \]
> simultaneously with the normal ramification index \(e_E\), the reviewed
> sheet budget, and the fact that the ring comes from the SAME global
> normalization \(A\subset\mathbf C[x,y]\).

A classification showing that only \(B_E=\mathbf C[w]\) is possible would
validate the stronger polynomial-conductor route. A nonnormal survivor would
give an exact new control instead.

## 9. Controls and scope

### Cusp target

For
\[
D:\ V^2-U^3=0,\qquad
p_D=t^2,\quad q_D=t^3,
\]
the conductor is \(h_D=t^2\).

If \(\psi=w^f\), then
\[
\partial_E
\sim
w^{f+1}\frac d{dw}.
\]
This derivation preserves many proper cofinite subrings of \(\mathbf C[w]\);
therefore singular \(D\) does not automatically force boundary normality.
This is why Section 6 is genuinely a smooth-target theorem.

### Cusp boundary ring

For
\[
B_E=\mathbf C[w^2,w^3],
\]
the derivation
\[
w\frac d{dw}
\]
preserves \(B_E\), whereas \(d/dw\) does not. Thus replacing (4.3) by an
unweighted derivative would silently assume normality. The conductor factor
is not cosmetic.

### Smooth target

If \(h_D=1\), any proposed proper finite subring over \(\mathbf C[\psi]\)
stable under the lifted derivative is rejected by the discriminant argument,
including cusp-like examples such as
\[
\mathbf C[w^2,w^3]\supset\mathbf C[w^2].
\]

## 10. Evidence boundary and next implication

Established inside this author packet:

1. the source Hamiltonian descends to a derivation of the actual boundary
   ring \(B_E\);
2. its normalized formula is \(\gamma_E d/dw\);
3. conditional on the independently reviewable plane-curve conductor formula,
   \(\gamma_E=\Lambda h_D(\psi)/\psi'\);
4. smooth target images force \(B_E=\mathbf C[\psi]\) and \(f_E=1\) without
   assuming \(E\) normal.

Not established:

* \(B_E=\mathbf C[w]\) for singular target images;
* the stronger polynomial-degree formula of E-GENERIC/12 without the
  boundary-normality input;
* a universal regular affine source direction;
* bounded generic-fibre E lift existence;
* a source-velocity theorem or unrestricted JC2.

Fresh Luna obligations:

1. audit the neighborhood-regularity argument for \(J(Z_a,\mathcal U)\);
2. verify lift-independence and the exact normalized formula (3.2);
3. check that the derivation preserves \(B_E\), not merely its fraction field;
4. reconstruct the trace-Gram differential equation and the etale conclusion
   in the smooth-target case;
5. replay cusp/non-normal boundary controls;
6. review the conductor formula separately before using (4.2) as established.

This packet repairs the normalization issue flagged by current PLAN and
produces a source-forced tangential transport object rather than assuming a
generic lift.
