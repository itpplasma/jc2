# Audit of the claimed mixed-hyperbolic terminal assembly

20 September 2026. **AUTHOR-AUDIT / TERMINAL CLAIM REJECTED.**
Base inspected before integration: main@ee6ca404bef983566150056772d29847c46cabbb.

The proposed Theorems 5--8 do not exclude every mixed-hyperbolic
proper-power edge. The exact assembly identity is valid, but its passage
from the first Hamiltonian layer to a contradiction uses an invalid
saturation inference. The reduction of JC2 to same-sign branches is
therefore not promoted.

## 1. Existing homogeneous input

For the grading w(x)=-a, w(y)=b with a,b>0 and gcd(a,b)=1, the reviewed
hyperbolic no-mate theorem says that a homogeneous H with
J(H,R) in C^* has H, up to scalar, equal to x or y. The possible
T^k-cancellation edge must be retained in that theorem. For homogeneous
J(F,G)=0, the common-power conclusion is only automatic in the nonzero
weight sector; at weight zero, F and G may both lie in C[x^b y^a].

## 2. Exact assembly identity

Assume
\[
P_0=\alpha H^r,\qquad Q_0=\beta H^s,
\]
and, after exchanging components if necessary, r>s>=1. Put
\[
k=r-s,\qquad \gamma=\frac{\alpha r}{\beta s},\qquad
T=Q-\beta H^s,
\]
\[
K=P-\alpha H^r-\gamma H^kT.
\]
Direct expansion gives
\[
J(P,Q)=\gamma k H^{k-1}T\,J(H,T)+J(K,\beta H^s+T). \tag{2.1}
\]
The displayed term is Hamiltonian:
\[
\gamma k H^{k-1}T\,J(H,T)
=J\left(H,\frac{\gamma k}{2}H^{k-1}T^2\right). \tag{2.2}
\]

## 3. Central pieces must be peeled

The lowest homogeneous piece S of T need not be transverse. Higher-weight
pieces can commute with H and hence lie in the positive/nonzero-weight
centralizer C[H]. Such terms can be peeled algebraically, but the peeling is
not automatically a legal target shear: removing c H^m through P requires
the corresponding exponent to belong to the proper-power semigroup. This is
the same fractional-power obstruction recorded in the proper-power lane.

## 4. The parallel part cannot be ignored

Write K=K_parallel+K_perp with K_parallel in C[H,T]. In general
J(K_parallel,beta H^s+T) does not vanish. It is, however, a polynomial
multiple of J(H,T) and can be rewritten as J(H,R_parallel(H,T)) after
polynomial integration in T. Thus the contribution from C[H,T] is
Hamiltonian with respect to H, but it may occur at the same weight as the
trial term. A phrase such as maximal K_parallel is not canonical without a
graded complement to C[H,T].

## 5. The fatal saturation gap

After a first transverse seed S is chosen, an equal-weight cancellation can
give an equation of the form
\[
\frac{\gamma k}{2}H^{k-1}S^2-\beta s H^{s-1}K_0
\in C[H]. \tag{5.1}
\]
The proposed proof then concludes K_0 in C[H,S]. This is false: (5.1)
only places a multiple of H^{s-1}K_0 in C[H,S]. In general
\[
H^m K_0\in C[H,S],\quad K_0\in C[x,y]
\]
does not imply K_0 in C[H,S]. The subalgebra need not be saturated under
division by H.

## 6. Exact homogeneous countercontrol

Take w(x)=-1, w(y)=1 and
\[
H=x(1+xy),\qquad S=Hy.
\]
Then H has positive hyperbolic edge data, is multi-term, and is not a
proper power; S has weight zero and J(H,S)=H J(H,y) is nonzero. Set
\[
(r,s)=(3,2),\quad k=1,\quad \alpha=\beta=1,\quad \gamma=\frac32,
\quad K_0=\frac38 H y^2.
\]
The two first Hamiltonian primitives cancel:
\[
\frac{\gamma k}{2}H^{k-1}S^2-\beta sH^{s-1}K_0
=\frac34S^2-\frac34H^2y^2=0. \tag{6.1}
\]
But
\[
K_0=\frac38\,\frac{S^2}{H}\notin C[H,S],
\]
because H and S are algebraically independent and H does not divide S^2
in C[H,S] isomorphic to C[U,V]. The corresponding finite pair
\[
Q=H^2+Hy,\qquad
P=H^3+\frac32H^2y+\frac38Hy^2
\]
has the first negative layer cancelled, while
\[
J(P,Q)=-\frac38 H y^2 J(H,y),
\]
so it is not a Keller pair. It is an exact control for the invalid
saturation inference.

## 7. What survives

After central peeling, the first possible post-leading terms have the
Hamiltonian forms
\[
A=\gamma kH^{k-1}S\,J(H,S),\qquad
B=-\beta sH^{s-1}J(H,K_0),
\]
with J(K_0,S) heavier by the positive weight gap. The first layer is
Hamiltonian after including any C[H,T] contribution. If its weight is zero,
the reviewed no-mate theorem can be used. If its weight is negative, its
vanishing may create a polynomial only after division by H; the countercontrol
shows that the new element need not remain in C[H,S].

The live target is therefore the finite generator-transition/saturation
problem: classify negative Hamiltonian cancellations while preserving actual
membership in C[x,y]. A terminal result would need to show that a Keller
chain either returns to C[H,S], produces a polynomial mate of H, or violates
finite Newton support.

## 8. Scope verdict

The opposite-sign contradiction and the claimed same-sign reduction are not
established. Weight-zero leading pieces and divisorial valuations distinct
from the monomial filtration remain separate cases. This note is a negative
control and a precise handoff, not a JC2 conclusion.

**Status:** exact assembly identity retained; mixed-hyperbolic terminal claim
rejected; saturation/generator transition remains OPEN.
