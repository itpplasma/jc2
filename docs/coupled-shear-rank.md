# Coupled Keller fibrations under polynomial target shears

9 September 2026. These calculations concern the actual polynomial relative modules of a plane Keller pair under target shears, with the full normalization retained. Author proofs; independent review pending.

**Result:** the actual shear modules fit into a flat one-parameter family with two commuting connection operators. Nevertheless, high-degree shears have an explicitly larger generic affine first Betti number. The resulting rank drop at parameter zero proves that this full family is not finite over its two-dimensional polynomial base near that parameter divisor if \(\mu>1\). Thus compatibility under these shears does not supply the finite lattice needed to remove a pole space. The formulas retain boundary components on which the fixed \(Q\) is constant.

These are complete author derivations using the project's finite-normalization inputs. They have not received independent review, and no historical novelty or unrestricted inverse is claimed.

## The same normalization and both Betti numbers

Let \(F=(P,Q)\) be the actual Keller map, with

\[
 S=\mathbf C[x,y],\quad R=\mathbf C[P,Q],\quad
 \mu=[\mathbf C(x,y):\mathbf C(P,Q)],\quad
 \det J(P,Q)=\kappa\ne0.
\]

Keep its finite normalization \(\pi:X=\operatorname{Spec}A\to\mathbf A^2\), the original open plane \(U=\operatorname{Spec}S\), and every boundary component \(E_j\). The project establishes that each reduced \(E_j\) is an affine line. Let \(e_j\ge1\) be its divisorial ramification index and put

\[
 a_j=\deg(P|E_j),\qquad b_j=\deg(Q|E_j),
\]

with degree zero for a constant function. The pair \(a_j,b_j\) is never \((0,0)\), because the finite map \(\pi\) cannot contract \(E_j\). These degrees are on the actual source boundary: if \(E_j\to D_i^\nu\) has residue degree \(f_j\), then

\[
 a_j=f_j\deg(P|D_i^\nu),\qquad
 b_j=f_j\deg(Q|D_i^\nu).
\]

Thus no residue degree is suppressed. Define

\[
 r_H=b_1(\{H=c\}\subset U)
\]

for a generic value \(c\) of a Keller coordinate \(H\). This is the first Betti number of the connected affine fiber, not the genus or a Picard rank. Every Keller coordinate has geometrically irreducible generic fiber by the project's noncompositeness lemma; no all-fibers irreducibility assertion is needed here.

The same-normalization Euler calculation gives

\[
 r_P=1-\mu+\sum_j e_ja_j,\qquad
 r_Q=1-\mu+\sum_j e_jb_j.                              \tag{1}
\]

Here is a derivation at the exact generic strength used. The normalized preimage of a generic line \(P=c\) is a smooth connected affine curve finite of degree \(\mu\) over the target \(Q\)-line. Choose \(c\) away from the finitely many singular, intersecting, nontransverse, and constant-boundary values. Every missing point is then a generic smooth boundary point, with ramification index \(e_j\), and there are \(a_j\) such points on \(E_j\). Every ramified point belongs to the removed boundary because \(F\) is étale on \(U\).

For this finite curve map, the Euler characteristic is \(\mu-\sum_z(e_z-1)\). Removing the missing points changes it to \(\mu-\sum_z e_z\). This proves the first identity in (1), since a connected smooth affine curve has \(b_1=1-\chi\). Interchanging \(P,Q\) proves the second identity. Equivalently, one can integrate the actual finite-fiber multiplicities as in the project's boundary-budget argument.

Components vertical for the chosen coordinate have no point on a generic level and contribute degree zero. Exceptional finite boundary points are avoided only for this generic rank computation; their corrections remain part of special fibers. This is not a claim that those corrections vanish globally.

## Exact rank growth with the original fixed \(Q\)

Fix a nonconstant polynomial \(h(q)\) of degree \(d\) such that

\[
 d b_j>a_j\quad\text{whenever }b_j>0.                  \tag{2}
\]

Write \(P_h=P+h(Q)\), and retain the vertical-for-\(Q\) contribution

\[
 V_Q=\sum_{b_j=0}e_ja_j.
\]

On every component with \(b_j>0\), the leading degree of \(h(Q|E_j)\) strictly exceeds that of \(P|E_j\); cancellation is impossible. On a component with \(b_j=0\), adding \(h(Q|E_j)\) adds only a constant. Hence

\[
 \deg(P_h|E_j)=
 \begin{cases}
 db_j,&b_j>0,\\
 a_j,&b_j=0.
 \end{cases}                                         \tag{3}
\]

The target shear \((p,q)\mapsto(p+h(q),q)\) is an automorphism. Its fiber \(p+h(q)=c\) is the graph \(p=c-h(q)\), with global coordinate \(q\). The preceding Euler proof therefore applies to that graph using the very same \(A,U,E_j,e_j\). It gives the coupled identity

\[
 \boxed{r_{P+h(Q)}
    =d\,r_Q+(d-1)(\mu-1)+V_Q.}                        \tag{4}
\]

The right side depends on the generic affine \(Q\)-fiber, the field degree, and the retained vertical components. It is not a bound independent of the normalization data.

Now use the actual family

\[
 T_\lambda=P+\lambda h(Q).
\]

For every fixed nonzero \(\lambda\), condition (2) makes exactly the same degree calculation apply. At \(\lambda=0\), the generic affine rank is \(r_P\). Their difference is

\[
 \boxed{\Delta=r_{T_\lambda}-r_P
     =\sum_{b_j>0}e_j(db_j-a_j),\quad\lambda\ne0.}      \tag{5}
\]

If \(\mu>1\), some \(b_j\) is positive: otherwise (1) would give the impossible \(r_Q=1-\mu<0\). Consequently \(\Delta>0\) under (2). This conclusion uses no change of the fixed \(Q\), and components with \(b_j=0\) remain present through \(V_Q\).

## The actual universal quotient is flat over the shear parameter

Let

\[
 \delta=\frac{-P_y\partial_x+P_x\partial_y}{\kappa},
 \qquad
 \nabla=\frac{Q_y\partial_x-Q_x\partial_y}{\kappa}.
\]

On \(S[\lambda]\), define

\[
 \delta_\lambda=\delta-\lambda h'(Q)\nabla,\qquad
 \Theta=\partial_\lambda-h(Q)\nabla,\qquad
 \mathcal M_h=S[\lambda]/\delta_\lambda S[\lambda].
                                                               \tag{6}
\]

These are derivations of the actual commutative polynomial algebra. Direct calculation gives

\[
 \begin{array}{c|ccc}
     &T_\lambda&Q&\lambda\\ \hline
 \delta_\lambda&0&1&0\\
 \nabla&1&0&0\\
 \Theta&0&0&1
 \end{array}
 \qquad
 [\delta_\lambda,\nabla]=[\delta_\lambda,\Theta]
                         =[\nabla,\Theta]=0.          \tag{7}
\]

For example, differentiating the coefficient of \(\delta_\lambda\) by \(\partial_\lambda\) contributes \(-h'(Q)\nabla\), canceled by the commutator with \(-h(Q)\nabla\). This cancellation is essential. The plain parameter derivative does not preserve the image being quotiented out.

Thus \(\mathcal M_h\) is a module over \(B_h=\mathbf C[T,\lambda]\), with \(T\) acting by \(T_\lambda\). The induced \(\nabla,\Theta\) give a flat connection, differentiating \(T,\lambda\), respectively.

For each \(c\in\mathbf C\), specialization of the cokernel is exact:

\[
 \mathcal M_h/(\lambda-c)\mathcal M_h
  \simeq S/(\delta-c h'(Q)\nabla)S.                   \tag{8}
\]

This is the full polynomial relative module of \(P+c h(Q)\). It is not identified with the original module by a target-coordinate conjugacy.

To prove flatness over \(\mathbf C[\lambda]\), suppose

\[
 (\lambda-c)f=\delta_\lambda g.
\]

At \(\lambda=c\), the restriction of \(g\) belongs to the kernel of the Hamiltonian of the Keller coordinate \(P+c h(Q)\). That kernel is \(\mathbf C[P+c h(Q)]\), including when some special fiber of this coordinate is reducible. Therefore \(g|_{\lambda=c}=p(P+c h(Q))\) for some \(p\in\mathbf C[t]\). Subtract the exact lift \(p(T_\lambda)\), which lies in \(\ker\delta_\lambda\), and write

\[
 g-p(T_\lambda)=(\lambda-c)k.
\]

Cancellation yields \(f=\delta_\lambda k\). Hence multiplication by every \(\lambda-c\) is injective on \(\mathcal M_h\). It is torsionfree, and therefore flat, over the principal ideal domain \(\mathbf C[\lambda]\).

The full connection operator \(\nabla:\mathcal M_h\to\mathcal M_h\) is also bijective. Indeed \(\ker\delta_\lambda=\mathbf C[\lambda,T_\lambda]\). Over \(\mathbf C(\lambda)\) this follows from the same Keller noncompositeness argument; clearing a minimal parameter denominator and specializing its root proves the polynomial intersection assertion. The commuting two-derivation complex of \(\nabla,\delta_\lambda\) is the relative de Rham complex of \(S[\lambda]\) over \(\mathbf C[\lambda]\). Its positive cohomology vanishes. Taking \(\delta_\lambda\)-cohomology first leaves ordinary differentiation in \(T\) and the induced \(\nabla\), proving bijectivity just as for the original plane.

The universal construction also preserves the normalization literally. Its target automorphism is

\[
 (p,q,\lambda)\longmapsto(p+\lambda h(q),q,\lambda).
\]

The integral closure for the extended map is \(A[\lambda]\), and the original open is \(S[\lambda]\). Normality of \(A[\lambda]\), its integrality over \(R[\lambda]\), and its fraction field prove the integral-closure assertion. All boundary components are \(E_j\times\mathbf A^1_\lambda\). The new relative map is projection to \((T,\lambda)\), so the relative fibers change even though this total normalization is fixed.

## The rank drop obstructs a finite family lattice

Equations (5) and (8) coexist with the proved parameter flatness. When \(\mu>1\), they imply a concrete nonfiniteness statement:

\[
 \boxed{\mathcal M_h\text{ is not finite over }\mathbf C[T,\lambda]
 \text{ near the generic point of }\{\lambda=0\}.}    \tag{9}
\]

To see this directly, pass to \(K=\mathbf C(T)\) and the local ring \(K[\lambda]_{(\lambda)}\). The localized module has generic rank \(r_{T_\lambda}\), while its residue vector space has dimension \(r_P\), by (8). Multiplication by \(\lambda\) is still injective. If this module were finite, it would be finite torsionfree over this discrete valuation ring, hence free. Its generic and residue dimensions would then agree, contrary to \(\Delta>0\). Equivalently, a coherent module cannot have this downward fiber-rank jump.

This proves neither a particular local residue matrix for the parameter connection \(\Theta\) nor an equality between \(\Delta\) and the rank of its monodromy minus identity. Those would require further extension arguments. It does prove that the actual two-parameter relative quotient has an unavoidable failure of finite generation along the parameter divisor in the hypothetical \(\mu>1\) case.

The attempted positive bridge was to turn compatibility of all these modules into a finite family lattice, then transport finiteness back to \(\lambda=0\). The first unsupported implication is now explicit:

\[
 \text{actual polynomial universal frame and }
 \mathbf C[\lambda]\text{-flatness}
 \ \Longrightarrow\
 \text{finite }\mathbf C[T,\lambda]\text{-generation}. \tag{10}
\]

The exact same-normalization rank calculation shows that (10) would already exclude every \(\mu>1\) Keller map. The frame and the flatness proof do not establish it. No uniform finite generating set, polynomial horizontal transport, or cancellation of the new infinity contributions has been produced.

Special fibers of \(T_\lambda\) may be reducible even if the original \(P\) had all fibers irreducible; their torsion contributions have not been removed. Neither flow completeness nor a fixed local system under shears is assumed. The result is an actual coupled-family obstruction, rather than another application of exponent arithmetic to a fixed connection.

## Provenance and scope

The finite normalization, generic-fiber degree \(\mu\), all boundary components, and their generic ramification indices are the author inputs in jc2's proof.md, normalization-boundary-budget.md, and zero-correction-cyclic-germs.md. The generic connectedness and Hamiltonian-kernel premise are the noncompositeness argument of generic-fiber-mordell-weil.md, Lemma 1.1. That argument applies to every new Keller coordinate; it does not require irreducibility of every special fiber.

The generic specialization of the Euler formula appears in generic-fiber-mordell-weil.md, Proposition 7.3. Its needed generic case is rederived above from a finite curve map; the all-special-fiber Suzuki inequality is not used. The weighted coordinate minimum in target-coordinate-minimum.md already restricts coordinate reduction. Formula (4) concerns a different comparison: exact growth under high shears and the resulting failure of finite generation for their shared parameter family.

The relative de Rham/Gauss–Manin identification uses the same convention as the preceding actual-module report and the checked primary source Alexandru Dimca and Morihiko Saito, *Algebraic Gauss-Manin Systems and Brieskorn Modules*, [arXiv:math/9906129v2](https://arxiv.org/pdf/math/9906129v2), 14 December 1999. No one-dimensional residue theorem is applied to the two-dimensional base. The flatness and commutator arguments in (6)–(8) are direct algebraic proofs; the source's finiteness statements are not being extended to this family by analogy.

No new external theorem, numerical rank bound, toy model, or finite computational test is used. This report does not establish a vanishing pole space, degree one, or any polynomial inverse. The exact obstruction is the unproved finite-generation implication (10), with its required rank consequences now computed on the same map.
