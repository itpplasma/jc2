# R15-P2: fixed original-plane resolution model

2026-09-16. AUTHOR-PROOF / working producer; independent review pending.
No degree-one conclusion or terminal JC2 proof is asserted by this checkpoint.

## Read scope and source pins

Base main: 2918f53dd669cb0c0dabb99a2375e3bd8958d2f0.
Assigned ref: worker/r15-p2-resolved-boundary-20260916.

Read the requested O-2026-09-09 section of docs/obstructions.md both at
3993334f77732aebb21e5ae40e7a4c215c919501 and on current main; R11 Sol
r11/gordian-knot-sol/01-global-euler-hamiltonian-normal-form.md at
4c16d2fc3fce1fe228c8aecbd92de74c51493d50; R14 P2 notes 01-native-ramification.md
and 02-same-source-punctures.md at f6176582959f98af00eb45a2a3be2e765b3fa282;
and R14 C0 STATUS.md at 55515c490756ad1c0de3b97f4c98963570351c85.
Paths beginning r11 or r14 are relative to research/general-pq-carry-20260911.
No coefficient-saturation archive was ingested.

The live R14 refs were fetched: C0 55515c490756ad1c0de3b97f4c98963570351c85;
HC1 90d6a6ee02a6c31e7edfdaae216076705be4d583;
P1 47883e8100dfb765a3f5799d71ea57018c9d0a67;
P2 f6176582959f98af00eb45a2a3be2e765b3fa282;
X1 d0ee708e578ef963c3f1d3625a84df4c7a64df63;
X2 a4a52d98d2058675f488e89827dcbbd79e2d388f.
These additional heads are metadata, not additional theorem imports.

Shell git transport failed with DNS resolution of github.com. Repository reads
and commits use the authorized GitHub connector. There is no full local checkout,
repository gate execution, or formal verification claim.

## 1. Fields, surfaces, and two different vector fields

Let U=Spec C[x,y], F=(P,Q), J(P,Q)=kappa in C*, L=C(x,y), and
mu=[L:C(P,Q)]. Let d(r,s) be the nonzero reduced target polynomial used in the
boundary-Hamiltonian packet and put G=d(P,Q). No arbitrary choice of d is
silently identified with the actual nonproperness polynomial.

The divergence-zero field X_G is the level-set Hamiltonian of G. The R11 field
V=m P D_P+n Q D_Q has divergence m+n and is generally NOT X_G. Its polynomial
Hamiltonian perturbation S is likewise NOT G. A first integral for X_G supplies
no rational eigenfunction for V without a separate argument.

## 2. A precise minimality convention

Consider finite sequences of blowups of closed points over the line at infinity
of the fixed source P2, with final surface X and boundary D=X\U, such that:

1. P,Q,G extend to morphisms p,q,g:X -> P1;
2. D is SNC, and D together with the closures of the zero divisors of P,Q,G
   has SNC support in a neighborhood of D;
3. every specified original finite-normalization boundary divisorial valuation,
   in particular the selected terminal valuation when supplied, occurs on X.

Only finitely many divisorial valuations are prescribed. Resolution of the
boundary base ideals and embedded curve germs gives such sequences. No blowup
inside U is allowed. In particular this does NOT assert that a possibly singular
affine zero fibre becomes SNC while U remains unchanged.

Choose a sequence having the minimum number N of point blowups among these
sequences and fix it for the remainder of the argument. Uniqueness is neither
needed nor asserted. This is minimal relative to the specified source P2 and
all three maps, not a freely chosen relatively minimal model of just g.

Every numerical assertion is made on this fixed X. Contracting a (-1)-curve
is allowed only if the maps, the prescribed valuations, the morphism to the
fixed source P2, and the boundary SNC condition all survive. Minimality alone
never says that all remaining negative curves have square -1 or -2.

## 3. Boundary topology and exact integral lattice

D is a connected rational tree. Its components form a Z-basis of Pic(X).
Indeed the original line generates Pic(P2), and each blowup adds its exceptional
class; replacing total transforms by strict transforms is an integral unipotent
basis change. Thus, for the COMPLETE boundary intersection matrix I,

    det I=(-1)^N,    signature(I)=(1,N).

The complete boundary is NOT negative definite. A proper subconfiguration of a
connected fibre of g is negative definite only when it omits a component of
that connected fibre. This condition must be checked componentwise; a fibre
of a composite polynomial need not be connected. The full boundary determinant
cannot be assigned to a selected fibre submatrix.

For a boundary curve E, E^2=-1 minus the number of later centers on its strict
transform if E was exceptional at birth; for the original line replace -1 by
+1. This is a bookkeeping identity, not a uniform lower bound.

## 4. Original finite normalization versus auxiliary extension

Over the finite target A2, the proper map (p,q) factors through the normalization
of C[P,Q] in the ORIGINAL L. Its selected divisors can therefore be compared
on X. This normalization is not the R14 auxiliary normalization in L(Yhat).
R14-P2's mixed ramification theorem expressly prevents replacing the latter by
an automatically etale cover of the source plane.

Next calculations: divisor identity for BOTH P,Q; exact corner indices for the
saturated foliation dg=0; comparison of positive canonical labels with individual
finite-q missing points of the generic P-fibre. No terminal coverage or degree-one
arrow is added merely by choosing this model.
