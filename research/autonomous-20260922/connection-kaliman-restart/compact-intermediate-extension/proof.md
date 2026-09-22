# The actual positive orbit is a compact intermediate extension

22 September 2026. AUTHOR-PROOF; fresh independent review required.
Author: ChatGPT connection continuation. Mathematical base:
`9b5eb29b08ef2eecbf51b024f8115d09451912c4`.
Pre-write main: `51df239398ecf357d2e7220cacaac56e4c00b9c7`; the intervening
addition is a separate A1 area-moment packet and changes no dependency.

This note identifies the LITERAL positive adjoint orbit using the plane
Gauss-Manin weight structure. It proves that, on this actual compact orbit,
trivial local monodromy removes both the connection singularity and the
initial-section obstruction. In an arbitrary differential module the latter
obstruction is independent, as the earlier local-certificates packet shows.
No theorem making the actual monodromy trivial is proved here.

## 1. Statement on the unchanged plane

Use the independently reviewed Kaliman restart in the parent directory.
Write

    S=C[x,y], B=C[u], K=C(u), Jac(u,v)=1,
    delta=Jac(u,-), epsilon=Jac(-v,-),
    H=S/delta(S), nabla[a]=[epsilon(a)].

Every ORIGINAL affine u-fibre is smooth and irreducible. Hence H is
B-torsion-free. Let U_D be the rebuilt actual marked adjoint space, and

    N_+ = sum_(n>=1) B nabla^n[U_D],
    V = K N_+ subset H_K.

The reviewed residue theorem puts V in the complete generic curve's
cohomology C_K=H1_dR(overline X_K/K). It is a differential subspace, with
r=dim_K V<=2g. Under hypothetical noninvertibility it is nonzero.
The complete curve cohomology injects in the affine curve cohomology;
this is the actual residue-kernel inclusion, not a choice of a splitting.

Take a nonempty Zariski open base U on which a smooth projective relative
compactification and its boundary are smooth. Let Lbar be its compact H1
local system. The regular differential subspace V corresponds to a complex
sublocal system L_V of Lbar after harmless further shrinking of U.
Let IC_D(L_V) mean the algebraic regular-holonomic D-module intermediate
extension to A1, identified with its global sections when used below.

**Theorem.** Inside the literal generic module H_K,

    N_+ = H intersect V = IC_D(L_V).                    (1)

The inclusion of IC_D(L_V) is the one supplied by the actual plane
Gauss-Manin system, not an abstract isomorphism with an unspecified image.
For a finite c, let T_c be local monodromy of L_V around c; take T_c=I
at ordinary points. Then the following are equivalent:

(a) the coordinates of all actual positive iterates have uniformly
    bounded pole order at c in one, hence any, fixed rational basis of V;
(b) the local B_(u-c)-module (N_+)_c is finite;
(c) T_c=I on V.

Consequently N_+ is B-finite if and only if all its finite local monodromies
are the identity. If this condition is supplied for every hypothetical
source, the reviewed finite-connection consumer gives the contradiction.
This note does NOT supply that monodromy condition.

## 2. Primary imports and the exact plane applicability

[DS] A. Dimca and M. Saito, Algebraic Gauss-Manin Systems and Brieskorn
Modules, arXiv:math/9906129v2 (14 December 1999),
https://arxiv.org/pdf/math/9906129.
Read: introduction hypotheses; Theorem 0.3; Proposition 0.8 and its stated
weight-spectral-sequence justification; Sections 1.1-1.3, 2.2-2.3 and 3.1.
The displayed weight diagram on PDF page 6 was read as an image as well.
The paper leaves most of Proposition 0.8's proof to the reader: this note
imports that proposition, not an independently reconstructed Hodge-module
proof. It imports no cohomological tameness or finiteness conclusion.

The two needed consequences are:

(i) For a polynomial map A2->A1 with no affine critical points, its
Brieskorn module equals its full algebraic Gauss-Manin module G_u.
The Brieskorn module is Omega2/(du wedge dS).
(ii) For a plane polynomial with geometrically integral generic fibre,
G_u has only weights 2 and 3. Weight 2 is the compact intermediate
extension plus point modules with multiplicities n_c-1; weight 3 is a
sum of intermediate extensions of local systems. Here n_c counts actual
irreducible affine fibre components. Its generic weight-2 inclusion is
the compact-to-affine curve cohomology inclusion.

These are the no-critical-point specialization of [DS, 0.3, 2.2] and the
plane weight statement [DS, 0.8], respectively. The source is A2, the base
A1, the map is nonconstant and smooth, and n_c=1 for every c. No smoothness
of a compact special fibre is required. Where discrete infinity support
is used in the paper, it is available for a plane polynomial: homogenize
u(x,y)-t in P2 times A1. Over any t its boundary is the finite set cut out
by the nonzero binary leading form at Z=0; inside A2 smoothness leaves no
vanishing-cycle support. This possibly singular relative compactification
is permitted in [DS, 3.1]. It proves discreteness, not vanishing, at infinity.
For compact H1 use a separate smooth resolution, without changing A2.

[D] P. Deligne, Theorie de Hodge II, Publ. Math. IHES 40 (1971), 5-57,
https://www.numdam.org/item/10.1007/BF02684692.pdf.
Read: 4.2.4-4.2.6 and the proof of 4.2.6, printed pages 44-46.
For a smooth projective family over a smooth algebraic base, compact H1
has semisimple COMPLEX monodromy representation. This is global
semisimplicity on U, not diagonalizability of each individual T_c.
The complex assertion is explicit in the proof of 4.2.6.

Regular Riemann-Hilbert and the intermediate extension's lack of nonzero
subobjects or quotients supported at missing points are used in exactly
the sense employed in [DS, introduction and 0.8]. For algebraic regularity
of the generic curve connection we also retain the separate reviewed
finite-connection consumer and its scoped Deligne LNM 163 import.

## 3. Literal quotient, D-action, and compact saturation

Multiplication by Omega=dx wedge dy identifies

    H = S/delta(S) -> Omega2/(du wedge dS),
    [a] |-> [a Omega],

because du wedge dh=delta(h)Omega. For the actual normalized pair,
a Omega=du wedge(a dv), while d(a dv)=epsilon(a)Omega. Thus the usual
Gauss-Manin action partial_u on this Brieskorn module is exactly nabla,
with the positive sign. This can also be obtained from the smooth relative
complex in [DS, 2.2(ii)]. The coframe is polynomial on the WHOLE source.
By import (i) this identifies H with G_u as an algebraic D-module, not
only their generic vector spaces. Empty affine critical locus is essential
for replacing the Brieskorn submodule by the entire G_u.

Let C be the weight-2 submodule of H. Since there is no lower weight and
n_c=1, import (ii) gives

    C = IC_D(Lbar),       C tensor_B K = C_K.            (2)

Moreover H/C is a sum of intermediate extensions, hence has no nonzero
D-submodule supported on a finite set. Its B-torsion is D-stable: if
p h=0 then p^2 nabla(h)=0. Were such torsion nonzero, D applied to one
of its elements would generate a nonzero point-supported D-submodule.
Therefore H/C is B-torsion-free. It follows that

    H intersect C_K = C.                               (3)

Indeed the class in H/C of an h with generic image in C_K is torsion,
so zero. This is the previously missing literal compact-carrier adapter.
It does NOT assert that C is finite over B: an intermediate extension
with nontrivial local monodromy need not be O-coherent at the boundary.

## 4. The compact subspace selected by the actual adjoints

The connection-stable V subset C_K extends to a sublocal system L_V of
Lbar on a dense open U. Any apparent extra punctures used in spreading
out can be removed: the ambient local monodromy is trivial there and
L_V inherits it. By [D], the global representation Lbar is semisimple
over C. Thus there is a complementary sublocal system L_W and

    Lbar = L_V direct_sum L_W.

Regular Riemann-Hilbert transports this splitting algebraically; applying
intermediate extension gives a splitting with the specified generic image,

    C = C_V direct_sum C_W,
    C_V=IC_D(L_V), C_W=IC_D(L_W).                       (4)

In particular C_W is B-torsion-free. Equations (3)-(4) now give the
LITERAL equality

    H intersect V = C_V.                              (5)

An arbitrary local unipotent connection need not split; global proper-family
semisimplicity is the reason (4) is justified. Replacing it by semisimplicity
of each local T_c would be false and is not part of this argument.

The positive orbit N_+ is a D-submodule of C_V: it is stable under B and
nabla and is generated over D by the finitely many nabla[a_i] for a basis
of U_D. Its localization equals V by definition. Hence C_V/N_+ is a
regular holonomic D-module of zero generic rank, supported on finitely
many points. An intermediate extension has no nonzero quotient supported
on those points. The same property holds at additional ordinary points.
Therefore C_V/N_+=0. Together with (5) this proves (1).

The argument uses D-Noetherianity and holonomicity to control this quotient,
not B-Noetherianity before B-finiteness has been established. It does not
change or truncate the positive orbit. Its D-finiteness was automatic;
its B-finiteness is the substantive remaining condition.

## 5. Local monodromy is now the complete local obstruction

By the reviewed restart, (a) and (b) are equivalent, since H injects in H_K
and there is one finite set of possible rational poles. The same elementary
common-denominator argument works after localization at any c.

If (b) holds, the stable torsion-free O_c-module is finite free and defines
an ordinary connection at c. A holomorphic ordinary system has trivial
local monodromy. Its generic system is V, proving (c).

Conversely suppose T_c=I. The regular local system extends across c as a
constant local system on a small disc. Its intermediate extension is the
ordinary rank-r connection, rather than a meromorphic enlargement with a
point quotient. Via regular Riemann-Hilbert, IC_D(L_V) is O-coherent and
nonsingular at c. Equivalently, its Deligne logarithmic lattice with
residues in a length-one interval has zero residue here and is ordinary;
minimality identifies this lattice with the intermediate extension.
This is also an algebraic conclusion: the singular support of this
algebraic regular D-module has no cotangent fibre at c, so it is a finite
algebraic connection on a Zariski neighborhood of c. Thus (1) proves (b).

Notice the improvement over `../local-certificates.md`: the ACTUAL initial
sections are already in the intermediate extension by (1). One no longer
has to prove their correct integral orders as an independent source
obligation once trivial local monodromy is known. A meromorphic gauge may
still have a pole in an arbitrary chosen rational basis; finite bounds in
that basis are obtained from an ordinary local basis.

If (c) holds at every finite c, C_V is an algebraic connection on all A1,
finite over B; affine quasi-compactness gives finite generation of its
global sections. In the hypothetical noninvertible case N_+ is nonzero,
contradicting the reviewed consumer. It is enough to test the finite
singular set of V, not every singular point of the ambient compact family.

## 6. Controls preventing overextension

1. Wrong initial order with trivial monodromy. The rank-one module with
nabla e=e/z has horizontal basis h=z^-1 e. Its intermediate extension is
O_c h. The earlier bad initial section z^-2 e=z^-1 h is NOT in it; its
D-orbit is the meromorphic enlargement O_c[z^-1]h, with a nonzero
point-supported quotient over O_c h. This is why that control defeats
trivial-monodromy alone in the abstract category but not (1)'s actual
source carrier. The control is retained, not reclassified as a Keller pair.

2. Global semisimplicity does not imply locally semisimple matrices.
A compact variation can have nonidentity unipotent Picard-Lefschetz
monodromy. Such a matrix is a genuine remaining obstruction here, not
removed by invoking [D]. Identity eigenvalues without T_c=I are insufficient.

3. Punctured elliptic control. On C[x,y,y^-1], u=y^2-x^3, v=x,
the nonzero compact generator obeys nabla e=-e/(6u). Its local character
is nontrivial. Thus even at rank one the monodromy condition can fail.
The volume there is -2y dx wedge dy and the source is not A2. Neither the
plane weight identification nor the actual Jacobian hypothesis is
transferred to that control; its already known growth is simply consistent
with the local regular-connection criterion.

4. Disconnected original fibres. If n_c>1, [DS] has point submodules
in weight 2 and H can have B-torsion. Our equalities use the lawful
reselection; they do not repair an old arbitrary fixed direction by
silently identifying its quotient with the rebuilt one.

## 7. Relation to the retained-cycle bound and exact research target

The earlier retained-cycle proof gives a sufficient period-rank condition
for boundedness without using the weight decomposition. The present
argument removes the possibility of an additional wrong-order initial
section after local monodromy has been shown trivial on V. It does NOT
assert that all affine special-fibre cycles span nearby homology, or that
such detection follows just from irreducibility.

The remaining source theorem can now be written as

    for the selected actual Keller positive orbit,
    T_c|V = identity for every finite exceptional c.     OPEN

It is enough instead to produce a nonzero compact sublocal system with
trivial finite local monodromy and its actual intermediate extension in H;
the same finite-submodule consumer excludes it. The full ambient curve
need not have trivial monodromy for that weaker contradiction route.

No argument in this note shows T_c=I from polynomiality of v, constant
adjoint residues, unit-ideal generation, or smoothness of the affine
fibres. These already constrain the source, but nonproper degenerations
at infinity can still carry compact monodromy. The monodromy theorem is
not a mechanical matrix computation supplied by (1).

The decisive distinction is between a D-finite pure compact module and a
B-finite ordinary connection. The former is established here using the
primary imports; the latter still requires killing genuine local monodromy.
This is a structural actual-source result, not a claim of a JC2 proof.

## 8. Evidence and review boundary

The proof consists of the source/Gauss-Manin identification, the stated
primary imports, the torsion-free quotient argument, and intermediate-
extension minimality. No bounded CAS computation is used as evidence for
those geometric statements. No independent review or Lean implementation
is claimed for this packet.

Reviewer priorities: (i) the exact global H=G_u and connection-sign map;
(ii) applicability and natural compact inclusion in [DS, 0.8]; (iii) the
B-torsion-free quotients, not just absence of torsion in H; (iv) global
complex semisimplicity rather than a false local semisimplicity claim;
(v) N_+=IC_D(L_V) from a point-supported quotient; (vi) descent of local
ordinaryness to algebraic O-coherence. A defect in any item must restrict
the claimed source theorem before authoritative promotion.

Existing dependencies, reused unchanged: the parent Kaliman review;
`../../adjoint-connection-orbit-low/review-astra/review.md`;
`../../finite-connection-consumer-low/review-astra/review.md`.
The retained-cycle packet is context, not a prerequisite of (1).
No novelty priority is asserted: the global weight description belongs
to Dimca-Saito, semisimplicity to Deligne, and the connection criterion
uses intermediate-extension theory. The new contribution is their exact
composition on this repository's rebuilt positive orbit and its source
sections. No PLAN, proof-graph status, previous proof or review is changed.
