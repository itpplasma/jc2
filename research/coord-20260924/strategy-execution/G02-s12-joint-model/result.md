# G02: the S12 common generic coordinate and the missing contact adapter

24 September 2026. **AUTHOR-PROOF / ADAPTER AUDIT; no promotion.**
Scope is only rational S12: \((\mu,r)=(11,5)\), actual primes
\(E(3,2),E'(2,1)\), fork \((g,k)=(0,4)\), five node occurrences, four polar
marks, \(\deg U=5\), and both complete residue embeddings. No JC2 conclusion.

## Verdict

The generic coordinate in T01 does give **one common birational map over
\(u\)**, and its restrictions to both actual primes are birational. This
follows from the same element \(t\in\mathbb C(Z)\), not from gluing two
separately chosen branch maps.

The complete marked-complement adapter does not follow. At finite base
values the stable four-marked conic determines the balanced-node centers,
but S12 does not say which of the five actual nodes are unbalanced one-mark
tails or where \(E,E'\) meet those components. Contracting such a tail can
make a prime that was disjoint from a polar section meet that section in the
product model. An explicit blow-up calculation below gives intersection
number one in a model with \(u|_E=w^4\) and a birational residue
parametrization. Thus generic rationality and birationality on each prime do
not certify preservation of the original open complement.

This is an obstruction to the **automatic transfer inference**, not a
nonexistence proof for the S12 adapter or for an S12 source. The exact
source-level incidences and infinity valuations needed to finish it remain
open.

## Pinned inputs

Intake checkout was main at
de4c2a107186eeec260021c83740fa3a409a2290; origin/main was fetched and
matched. Existing unrelated untracked research files were left untouched.
S12 proof/review/dependency hashes: d7e14fd700f3387cf66d9796106a050fecde51fa06594f78e0b1c062d33a698f /
35aefc72084b94dfa827e06d5e22fc6b029595fc2744f65764c589d5ac406d51 /
0c0af46bcac96608865c6d105512f4fc976a09a35228c89c4aad202fc6b3d28f.
T01 result hash: 6d43d4c5a6720c7cf584cc3edea7ccaf1655350d00921f7b174e3989f678b51b.
Contact-pilot result/review hashes: b3d35636be806391c05f7a76da34982e50c46e98ac114da9268771cc7fc5a0b9 /
7b0eab8081493c04bf9b30f436919b40f1ff5fb7487606c36e032fed766ec243.
I checked the repo atlas, searched the registry and triage for S12/R4–R5/T01/G02
and the contact mechanism, and read the exact S12 proof/review/freeze
dependencies, T01, and the conditional contact pilot/review. No prior S12/G02
entry is listed.

## The common map that is already forced

Let \(K=\mathbb C(u)\), and let \(Z_\eta\) be the generic fibre of the full
normalizer in the rational branch. S12 gives \(Z_\eta\simeq\mathbb P^1_K\).
T01 chooses its single coordinate \(t\) by the same four labelled polar
sections: \(0,1,\infty,\lambda(u)\). Consequently
\[
  \mathbb C(Z)=K(t).
\]
The rational map
\[
  \Phi=(u,t): Z\dashrightarrow \mathbb P^1_u\times\mathbb P^1_t
\]
is therefore birational and lies over \(u\). Compactify the base and resolve
the graph to obtain a common smooth surface \(W\) with birational morphisms
\(p:W\to\bar Z\) and \(q:W\to\mathbb P^1_u\times\mathbb P^1_t\).
This existence statement is formal from the function-field equality. It
does not identify the centres of \(q\), nor say that \(q\) is an isomorphism
on the retained original plane.

T01's two complete residue embeddings restrict this very same \(t\) to
\(\alpha(w)\) on \(E\) and \(\beta(z)\) on \(E'\). Its stated
field-generation conditions say exactly that the induced maps from the
normalizations of \(E,E'\) to their image curves have degree one.
Thus the common generic map preserves both residue embeddings birationally.
It still may identify points of their images after contracting vertical
curves; degree one on each curve does not prevent that.

The four polar labels are retained as four graph sections: their generic
images are \(t=0,1,\infty,\lambda\). They need not remain disjoint in the
product model. Their collisions are computable from \(\lambda\), as follows.

## Exact labelled section contacts on the stable product

At a finite boundary value \(c\), the collision is simple by S12. The
centres and labels are:

| Condition | Colliding labels | Product centre | Local intersection |
|---|---|---|---:|
| \(\lambda(c)=0\) | \(P_1,P_4\) | \((c,0)\) | \(\operatorname{ord}_c\lambda=1\) |
| \(\lambda(c)=1\) | \(P_2,P_4\) | \((c,1)\) | \(\operatorname{ord}_c(\lambda-1)=1\) |
| \(\lambda\) has a pole at \(c\) | \(P_3,P_4\) | \((c,\infty)\) | \(\operatorname{ord}_c(1/\lambda)=1\) |

For example, at \(\lambda(c)=0\), set \(x=u-c\), \(y=t\). The sections
have equations \(y=0\) and \(y=\lambda(c+x)\), so their local intersection
is \(\operatorname{ord}_x\lambda(c+x)=1\). One point blow-up separates
them. In the blow-up chart with coordinates \(s=y\), \(r=x/y\), the base
map is \(x=sr\), the standard nodal smoothing. The other two
rows follow using \(t-1\) and \(1/t\), respectively. These are the
balanced-node centers on the stabilized four-marked conic.

The complete finite balanced-node count is already forced by T01:

| \(\deg\lambda\) | Behaviour at \(u=\infty\) | Finite balanced centres | Of five node occurrences, tails |
|---:|---|---:|---:|
| 0 | constant outside \(0,1,\infty\) | 0 | 5 |
| 1 | limit outside \(0,1,\infty\) | 3 | 2 |
| 1 | after relabelling, \(\lambda=au+b\) | 2 | 3 |
| 2 | simple pole at infinity | 5 | 0 |
| 2 | double pole at infinity | 4 | 1 |

The five occurrences are \(n_E=(w=0,u=0)\) and
\(n'_j=(z=\xi_j,u=U(\xi_j))\), \(1\le j\le4\), where the \(\xi_j\) are the
simple roots of \(U'\). Their base values may coincide. Each finite balanced
centre is one of these node fibres. In the degree-two simple-pole case, the
five distinct boundary preimages force all five node values to be distinct,
one per centre. In the degree-two double-pole case, the four balanced
centres are distinct and the fifth occurrence may lie in one of those
fibres. The table counts a balanced node separately from any additional
tail nodes in its fibre. It does not label the remaining tail components or
locate \(E,E'\) on them.

There is also a precise **polar-section** ledger at base infinity. Put
\(x=1/u\). If \(\lambda(\infty)\notin\{0,1,\infty\}\), the four limiting
section points are distinct. If the limit is \(0\) or \(1\), the only
collision is \(P_4\) with \(P_1\) or \(P_2\), of order
\(\operatorname{ord}_x\lambda\) or
\(\operatorname{ord}_x(\lambda-1)\). After the S3 relabellings used in
T01, all remaining boundary cases have \(\lambda(\infty)=\infty\); then
\[
 I_\infty(P_3,P_4)=\operatorname{ord}_{x=0}(1/\lambda).
\]
This order is 1 for the degree-one boundary case and for the degree-two
simple-pole-at-infinity case, and 2 for the degree-two double-pole case.
Resolving the section union therefore gives one centre at infinity in the
order-one cases and a second infinitely-near centre in the order-two case.
For a degree-one Mobius \(\lambda\) with nonboundary limit at infinity there
is no section centre there. These are contacts of the four labelled marks;
they do not determine the contacts of \(E,E'\) over infinity.

There is one point of \(E\) and one point of \(E'\) above base infinity,
because \(u|_E=w^4\) and \(u|_{E'}=U(z)\) are polynomials of degrees four
and five. Their local boundary indices are respectively 4 and 5. The
product-model limits are \(a_E=\alpha(\infty)\) and
\(a_{E'}=\beta(\infty)\). At an infinity point shared with a labelled
section, its contact is the order of the difference in a local \(t\)
coordinate: for \(P_1,P_2,P_3\), use respectively
\(\alpha\), \(\alpha-1\), and \(1/\alpha\); for \(P_4\), use
\(\alpha-\lambda(w^4)\) when the common limit is finite, and
\(1/\alpha-1/\lambda(w^4)\) when it is \(t=\infty\). Replace
\(\alpha,w^4\) by \(\beta,U(z)\) for \(E'\).
These are exact formulas, but their orders cannot be evaluated without
the actual residue functions. If \(H_E,H_{E'}\) have the same limit at
infinity, write their leading transverse orders as \(\delta_E,\delta_{E'}\)
in the same local \(t\)-coordinate. When
\(\delta_E/4\ne\delta_{E'}/5\), the contact-pilot formula gives
\[
 I_\infty(H_E,H_{E'})=
 \min(4\delta_{E'},5\delta_E).
\]
At equal slopes, the leading coefficients and higher terms are needed.
Thus the unique points and boundary indices are known, while the actual
contacts remain uncomputed.

## Exact local obstruction to automatic complement preservation

Take a smooth product chart \(T=\mathbb A^2_{x,y}\), with base \(x\) and
one labelled polar section \(P=\{y=0\}\). Blow up \(p=(0,0)\), and call the
exceptional curve \(C\). The fibre \(x=0\) becomes the reduced nodal union
of \(C\) and the strict transform of the old fibre. The section \(P\)
meets \(C\) away from the node, so \(C\) is a one-mark terminal tail.

Now take the smooth branch
\[
  E_0:\quad x=s^4,\qquad y=s.
\]
It has projection degree four, and \(y=s\) generates its normalization
field over \(\mathbb C(x)=\mathbb C(s^4)\). The branch meets \(P\) at \(p\)
with
\[
  I_p(E_0,P)=\operatorname{ord}_s(y(s))=1.
\]
After blowing up, the strict transforms are disjoint: \(P\) meets \(C\)
in the direction \(y=0\), whereas \(E_0\) meets \(C\) in the distinct
direction \(x=0\) (the fibre node). Equivalently,
\[
 I_p(E_0,P)=
 I(\widetilde E_0,\widetilde P)+
 \operatorname{mult}_p(E_0)\operatorname{mult}_p(P)=0+1\cdot1.
\]
Contracting the one-mark tail recovers \(T\) and makes the disjoint source
curves meet with intersection one. Thus even a degree-one residue
parametrization together with \(u|_E=s^4\) does not tell whether the actual
prime stays disjoint from a labelled polar mark after stabilization.

The same local chart with \(x=s^2,y=s\) gives the index-two fold germ:
the transformed branch passes through the fibre node and \(x|_E=s^2\).
For the global degree-five residue pattern one may take
\(U(z)=z^5-5z\), whose four critical points are simple, and
\(\beta(z)=z\); near any critical point \(\xi\), \(U(z)-U(\xi)\) has order
two while \(\beta(z)-\beta(\xi)\) has order one. This confirms the local
fold control with a primitive degree-five residue map. These local
constructions are **family controls only**: they do not realize the
simultaneous disjoint \(E,E'\), the five-node global ledger, the
original-plane complement, or a Keller pair.

The exact missing source hypothesis is therefore not generic rationality
or residue-field generation. It is the full incidence data, on the one
resolved graph, for every actual prime and labelled section against every
vertical component that \(q\) contracts, including all infinitely-near
centres. S12 gives the five node locations on \(E,E'\), but not the
component/passport at each node or these incidences.

## Original-plane open and Jacobian data

On the generic source fibre, the only pole of the normalized coordinate
\(t\) is the selected polar mark \(P_3\), outside the original plane
\(X=\mathbb A^2\). Hence \(t\) is regular on \(X_\eta\), so
\(t=g/h(u)\) for some \(g\in\mathbb C[x,y]\) and nonzero
\(h\in\mathbb C[u]\). The pair \((u,g)\) is a polynomial map with
\(\mathbb C(u,g)=\mathbb C(x,y)\). Writing \(v=v(u,t)\), on \(X_\eta\)
\[
  du\wedge dg
   = h(u)\,du\wedge dt
   = \frac{h(u)}{\partial_t v}\,du\wedge dv.
\]
The original Keller form \(du\wedge dv\) is nowhere zero, and
\(\partial_t v\) has no zero or pole on the generic retained fibre: its
zeros are the omitted \(E,E'\), and its poles are the omitted polar
sections. Thus \((u,g)\) is étale on the generic retained fibre. Its
Jacobian divisor can have only vertical components over special base
values. The contact pilot's \(\mathbb P^1\times\mathbb P^1\) intersection
identity would need the actual components and multiplicities of that
vertical divisor, plus the centers over \(u=\infty\). They are not supplied
by T01's generic equations.

T01's generic-fibre divisor calculation gives the divisor of
\(\partial_t v\): its zeros are exactly the two omitted primes and its poles
are the four polar sections. If
\(du\wedge dv=\kappa\,dx\wedge dy\) on the original plane, then on the
generic source
 \(\operatorname{Jac}(u,g)=\kappa h(u)/\partial_t v\).
After substituting \(t=g/h(u)\), this is a polynomial on the original
plane. Its generic-fibre restriction is a unit; its special-fibre
factorization is exactly the missing vertical ledger.

In particular, resolving \(\Phi\) does not by itself preserve the open
source: a contracted tail has points of \(X\), since S12 proves every
fibre component meets the retained plane. To verify that the original
open is carried correctly one must retain those components on the resolved
graph and compute the rational map \(v=v(u,t)\) and its Jacobian there.
The equality \(\mathbb C(Z)=\mathbb C(u,t)\), or the existence of a
rational \(\mathbb P^1\)-valued projection, contains no such divisor data.

## First missing ledger entries and bounded conclusion

For the five node occurrences, the required source ledger must still state:

1. the exact fibre value and whether each occurrence is balanced or belongs
   to a specified terminal tail (including coincident node values);
2. the component of that fibre met by each branch of \(E,E'\), each of the
   four polar sections, and each retained component of \(X\);
3. all successive blow-up centres and multiplicities for their strict
   transforms, so that no finite or infinitely-near contact remains;
4. the orders and leading coefficients of \(\alpha,\beta\) at \(w=\infty\),
   \(z=\infty\), and at each finite node preimage, plus the corresponding
   local branches of the four polar sections;
5. the vertical factorization of \(\operatorname{Jac}(u,g)\) on the
   original plane and the resolved graph over base infinity.

For the two omitted curves, if their image degrees in \(t\) are
\(d_E=\deg\alpha\), \(d_{E'}=\deg\beta\), the product-model classes are
\([H_E]=d_E F_u+4F_t\) and
\([H_{E'}]=d_{E'}F_u+5F_t\), hence
\[
 H_E.H_{E'}=4d_{E'}+5d_E.
\]
This is the contact pilot's starting intersection number, not a computed
ledger: the missing finite/infinitely-near multiplicities and infinity
contact are exactly the terms needed to subtract from it. No \(F_n\) basis
is needed for this chosen target product. Replacing the target by \(F_n\)
would require its section self-intersection contribution and would not
remove the missing incidence data.
If \(m_{E,p},m_{E',p}\) are strict-transform multiplicities at every
center of a common resolution \(q\), disjointness of the actual curves on
the source resolution gives the exact identity
\[
 \sum_{p\ {\rm finite}}m_{E,p}m_{E',p}
   =4d_{E'}+5d_E-I_\infty(H_E,H_{E'}).
\]
This is independently checkable from Noether's blow-up formula. Here neither
the center list nor the infinity term is determined by the pinned inputs.

**Checkpoint outcome:** the common generic generator and birational
restrictions are established. The full S12-admissible source-to-model
adapter is not. The first precise obstruction is the unrecorded incidence
of the actual residue curves with the one-mark tail contractions; the
blow-up example proves that this incidence affects a labelled finite
intersection even when all generic field-generation conditions hold.
No claim is made that a genuine S12 carrier exists or that the adapter is
impossible.
