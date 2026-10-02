# Joint-flow worker A: exact product normalization and composition obstruction

RESULT: source-global all-degree reduction of the joint torus/translation
correspondence to products of the original normalization. The joint formal
Lie/group laws do not alone eliminate its branch or omitted loci.
No JC conclusion or proof-state promotion.

Frozen HEAD: 1c31b4fefc97e258b4545d3ac71fca91ccdaab61.
Full tracked HEAD patch SHA-256:
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
Named single-flow control input SHA-256:
ffc2d0adb390e5913416e6ac105f44138497c1c7095fb7f2a34f92eb1ab32efc.
No children, shared-state edits, commit/push, hosts, or clusters.

## 1. Actual source and complete normalization

Let f=(P,Q):X=A2->V=A2 be any Keller map, J(P,Q)=kappa!=0.
R=C[P,Q] subset S=C[x,y], K=Frac(R), L=Frac(S), mu=[L:K].
Let A be the integral closure of R in L. Then A is finite over R and
A subset S: elements integral over R are integral over the normal S.
The normal quasi-finite source factors as an open immersion
j:X->Y=Spec(A), followed by the finite map pi:Y->V (ZMT).

Write E=Y\X for the FULL omitted closed subset, including all divisors
and any isolated points. Write N_pi for the full nonetale locus of pi,
B=pi(N_pi), and Sigma=pi(E). Both image sets are closed because pi is
finite. Since f is etale, N_pi subset E and B subset Sigma. No omitted
unramified branch is silently removed.

## 2. Universal translation correspondence is exactly a product

Use initial source point x in X and endpoint y in a second copy of X.
The retained translation correspondence is

Z_tr=X_x times X_y,
Phi_tr(x,y)=(x,a=F(y)-F(x)) in X_x times Ga2_a.

Change the base coordinates by v=a+F(x). This is a polynomial
isomorphism over X; its inverse is a=v-F(x). Under this change,
Phi_tr becomes id_X times f. Therefore its finite normalization is
EXACTLY X times Y, finite over X times V, of generic degree mu.
Polynomial extension preserves normality, so this is the integral closure
in the actual correspondence field, not just a birational candidate.

Its retained open is X times X. Its omitted set is X times E, and its
nonetale set is X times N_pi. In the original translation coordinates,
its branch image and omitted image are respectively

{(x,a):F(x)+a in B},
{(x,a):F(x)+a in Sigma}.

Consequently the translation parameters move the same original boundary;
they do not independently force its disappearance.

The identity section a=0,y=x lies in the retained unramified open. This
says nothing about OTHER sheets over the same parameter point, including
ramified or omitted sheets when F(x) lies in B or Sigma.

## 3. Adding the torus leaves the same complete boundary

Let T=Gm2 and G=T semidirect Ga2 act on the target by

g(v)=t*v+a,   t=(t1,t2), a=(a1,a2).

The retained universal affine-group correspondence is

Z_G=X_x times X_y times T,
Phi_G(x,y,t)=(x,t,a=F(y)-t*F(x)) in X times T times Ga2.

The polynomial/Laurent base coordinate change v=a+t*F(x) identifies
this map with id_X times f times id_T. Thus the complete normalization
is X times Y times T, with exactly the retained, omitted and nonetale
markings X times X times T, X times E times T, X times N_pi times T.
This is uniform in mu and in all degrees of P,Q.

For the PURE torus correspondence, put U={PQ!=0} in V and
X_U=f^(-1)(U), Y_U=pi^(-1)(U). On this precise restriction,
(x,t)->(x,v=t*F(x)) identifies X_U times T with X_U times U.
The retained correspondence is X_U times X_U, its normalization is
X_U times Y_U, and the omitted marking is X_U times (E intersection Y_U).
Target-axis components omitted by this restriction remain present in the
full affine-group correspondence above. No global boundary is discarded.

## 4. Composition is a mu-squared correspondence, not a global action

For translations, retain initial x, intermediate y, endpoint z. The
composition relation is

a=F(y)-F(x), b=F(z)-F(y).

The base coordinate change
v1=F(x)+a, v2=v1+b
is polynomial and invertible. The retained total space is X^3; after
this change its map is id_X times f times f. Its finite normalization
is X times Y times Y, with generic degree mu^2 over X times V times V.
Here normality follows because products of complex normal varieties are
normal. These are independent output variables, not a heuristic sheet count.

The endpoint relation only imposes F(z)=F(x)+(a+b). Keeping v1 as an
auxiliary base variable, its normalization has one Y factor and degree mu.
Forgetting the intermediate normalized sheet maps the mu^2 composition
correspondence to the degree-mu endpoint correspondence with generic
multiplicity mu. Ramification in the first Y factor can disappear under
this projection; it does not force the endpoint branch set invariant.

For G=T semidirect Ga2 the same calculation uses
v1=t1*F(x)+a1, v2=t2*v1+a2.
With t1,t2 retained as independent torus variables, this is again a
polynomial/Laurent triangular base isomorphism. The finite normalization
is X times Y times Y times T times T. Endpoint group composition is
(t2*t1, a2+t2*a1), as required; it forgets the intermediate Y sheet.
Thus the exact semidirect group law survives as a correspondence law
without supplying single-valued global source automorphisms.

Near the identity diagonal the etale formal lifting selects a distinguished
branch, and uniqueness supplies all formal composition identities. Extending
this selected branch across the complete boundary is an additional global
claim, not a consequence of the complete correspondence's group law.

## 5. Sharp first failure and surviving narrowing

The polynomial commuting frame D_P,D_Q and all affine Lie relations hold
on S, the retained open algebra. They need not preserve A, the finite
normalization lattice. At an omitted ramified geometric DVR branch
u=w^e, a target normal coordinate derivation satisfies

partial_u(w)=(1/e)w^(1-e).

For e>1 this is not in the normalization DVR, although it is allowed in
the omitted Laurent source sector. Polynomiality of the frame on S
therefore does not make pi etale or remove B. A proposed globally lifted
translation action on Y would require precisely this absent extension.

The strongest surviving quantitative statement is exact: one joint
correspondence has generic degree mu and preserves every original omitted
and ramified marking; k successive independent translations have normalization
X times Y^k and generic degree mu^k. Endpoint projection forgets k-1
normalized sheets. Extra group parameters add smooth product factors, not
new boundary constraints.

FIRST GAP: extend the identity formal branch to a global action, or produce
a new source theorem forcing the full normalization lattice A stable under
the target translations. Neither follows from the polynomial frame on the
larger open algebra S. Any argument that assumes discriminant invariance
under all translations has already assumed this missing extension.

This no-go does not say joint polynomial-source structure is useless. It
isolates why correspondence composition and branch propagation ALONE do
not promote that structure to completeness. The single-flow countercontrol
is not substituted for the actual Keller source in this proof.
