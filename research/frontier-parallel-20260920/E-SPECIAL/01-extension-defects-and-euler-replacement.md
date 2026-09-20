# E-SPECIAL: exact extension defects and an Euler replacement

Status: **AUTHOR-PROOF**, pending fresh Luna review. No CAS, gate, independent-review, or Lean receipt is asserted.

Lane: E_SPECIAL. Authoring route: GPT-6 Astra Pro. Initial live main: `f18ef30dd71a1b213d1c99669025e546682a2992`. Dependency/instruction refresh: `9d8922f51444cbec57d43263654a24e8b815a77f`. Pre-write main: `76bd9de6aee4be9c1b97cc2e342a0fe964fc8a8d`; comparison added a D0 packet and unorthodox-idea material, not changes to the four E notes. This packet writes only inside its authorized lane.

## 1. Source and conditional input

Let A=C[x,y], let P,Q belong to A, and normalize J(P,Q)=1. Assume every closed P-fiber is irreducible; the imported target-coordinate adapter is separate. Put k=C(t), t=P. Let C/k be the smooth projective completion of the geometrically integral generic affine fiber and S its COMPLETE reduced complement. The high-genus branch has g(C)>=2.

Take generic E compatibility as a conditional input: a C-derivation V of C(x,y), extending d/dt, is regular on C and logarithmic along S. Its existence is NOT proved here. On the high-genus branch such a lift is unique. The reviewed source for this input and uniqueness is `research/r30-general-polar-rules/path-e-high-genus-20260920/01-logarithmic-lift-obstruction.md`, with review `04-luna-review.md` in that directory. Its localized pole control remains binding.

## 2. The affine pole criterion is exact

Define the polynomial frame

    D0 = Q_y d/dx - Q_x d/dy,
    Dq = -P_y d/dx + P_x d/dy.

Then D0(P)=1, D0(Q)=0, Dq(P)=0, Dq(Q)=1. Every lift has the unique expression

    V = D0 + h Dq,   h=V(Q).

Because V is regular on the generic affine fiber, h belongs to

    (C[P] minus {0})^(-1) A.

For every open subset U of the ORIGINAL affine plane,

    V is regular on U  <=>  h is regular on U.                 (2.1)

Proof: the reverse implication follows from the displayed polynomial frame; the forward implication follows by applying the regular derivation V to the regular function Q. Thus cancellation between the two coordinate coefficients cannot conceal a pole of h.

Since P-c is prime for every c, write h=a/b(P) and cancel complete prime factors P-c from numerator and denominator. If (t-c)^m divides the reduced b with m>0, h and V have a pole along the generic point of P=c. Conversely, if b(c) is nonzero, V is regular on an open neighborhood of the whole affine fiber P=c. In particular,

    V regular on all of A^2  <=>  h belongs to A.               (2.2)

The fact that D0 and Dq are polynomial does not prove h polynomial. This is the precise gap in an affine-frame denominator argument.

## 3. The local boundary obstruction ideal

Let p:W->A^1 be a morphism from a smooth complex surface and let B be a reduced simple-normal-crossing divisor. Define the intrinsic ideal

    J_log(p,B) = dp(T_W(-log B)) subset O_W.

A regular logarithmic lift of d/dt exists near a point w if and only if this ideal is the unit ideal in O_(W,w).

Indeed, the desired equation is exactly dp(V)=1. In regular local coordinates (u,v), the ideal is generated as follows:

    B empty:       (p_u, p_v),
    B=(u=0):       (u p_u, p_v),
    B=(uv=0):      (u p_u, v p_v).                            (3.1)

These follow by writing the free bases of logarithmic derivations, respectively (d/du,d/dv), (u d/du,d/dv), and (u d/du,v d/dv). Tangency to the ideal of uv entails tangency to each branch, since u and v are relatively prime regular parameters.

Consequences:

* An affine critical point obstructs a lift.
* At a smooth boundary point, the restriction p|B must be unramified there.
* Every boundary crossing over a finite base value obstructs a lift: both generators in the last line vanish at the crossing.
* A vertical boundary component obstructs a lift. At its generic point write p-c=u^m e, with e a unit. A derivation preserving (u) sends p-c into (u^m), so cannot send it to 1.

In particular a successful model cannot merely have SNC boundary: over finite values its boundary must have no crossings, no vertical component, and no ramification over the base. Blowing up a boundary point is not harmless for this problem: it creates a vertical exceptional divisor.

The pointwise unit-ideal criterion is not a global splitting theorem. Where p is smooth and B is a disjoint etale horizontal divisor there is an exact sequence

    0 -> T_(W/A^1)(-B) -> T_W(-log B) -> O_W -> 0.

On a neighborhood U of a compact fiber, the connecting class of 1 in H^1(U,T_(W/A^1)(-B)) is the obstruction to gluing local lifts. This follows directly by choosing local preimages of 1 and taking their vertical differences on overlaps. Generic splitting does not by itself annihilate this class over exceptional values.

## 4. Even the polynomial plane does not extend an arbitrary chosen lift

Take the actual polynomial automorphism P=x, Q=y. On its generic completion P^1_(C(t)) with boundary infinity, the field

    V_bad = d/dx + (y/x) d/dy

is a regular generic logarithmic lift of d/dt. In z=1/y it has V_bad(z)=-z/x, so it is tangent to infinity. It has a genuine pole along x=0 on the original plane.

This does NOT refute the high-genus, unique-lift target: genus zero with one puncture has nonzero vertical logarithmic vector fields, and V_good=d/dx is an everywhere regular alternative. It does refute the unqualified assertion that every generic logarithmic lift on a polynomial Keller source extends. An eventual degree-one argument should construct a good model/lift, not silently extend V_bad.

## 5. Mandatory odd-n control, including its source-global defect

Let n>=5 be odd and let

    X=Spec C[x,y,y^(-1)],   t=y^2-x^n,   q=x.

Then J(t,q)=-2y is a unit on X, but is neither a nonzero constant nor a unit on the full polynomial plane. The normalized horizontal and vertical fields on X are

    D0=(1/(2y)) d/dy,
    Dq=d/dx + (n x^(n-1)/(2y)) d/dy.

The generic logarithmic lift is

    V=(x/n d/dx + y/2 d/dy)/t,
    V(t)=1,   V(q)=x/(nt).

Direct substitution proves both identities. For the projective hyperelliptic generic fiber, g=(n-1)/2. The actual affine source deletes the n points y=0 and the single point at infinity, so its generic puncture count is n+1 and

    chi(F)=2-2g-(n+1)=2-2n.

The fiber at zero is C*: its parametrization is x=z^2, y=z^n, z nonzero. Because gcd(2,n)=1 this identifies its coordinate ring with C[z,z^(-1)]. Its Euler characteristic is zero. All nonzero fibers are isomorphic by local choices of t^(1/n),t^(1/2); going once around zero gives a finite-order geometric transformation, of order dividing 2n. This checks finite monodromy only; no base change is used to extend the original d/dt.

At the generic point of t=0 in X, x is nonzero, so V(q)=x/(nt) really has a pole. High-genus uniqueness prevents choosing another generic logarithmic lift. Neither multiplication of V by t nor omission of t=0 repairs the stated problem.

Crucially,

    chi(X)=chi(A^1)*chi(C*)=0,
    chi(X)=chi(F)+(chi(F_0)-chi(F))=0.                         (5.1)

The analogous original-plane identity has left side 1, not 0. On the full plane the origin is retained and t has an affine critical point there. Thus two source hypotheses must be preserved: a submersion on the WHOLE original plane, and the Euler characteristic of that whole plane. Affine etaleness after deleting y=0 preserves neither package.

## 6. A replacement with a finite, numerical terminal step

Here is a quantified elementary consumer independent of any lift-extension construction.

**Euler lemma.** Let f:X->A^1 be a surjective algebraic family of connected smooth affine curves, topologically locally trivial away from finitely many values. Assume chi(X)=1 and chi(F)=-d with integer d>=2 for a generic fiber F. Assume each exceptional fiber either has Euler characteristic chi(F), is isomorphic to A^1, or is isomorphic to C*. Then exactly one fiber is A^1 and no fiber is C*.

Proof. Let a and b count the A^1 and C* exceptional fibers, and put k=a+b. Additivity of compactly supported Euler characteristic and multiplicativity over the locally trivial part give

    1 = -d + a(1+d) + b*d = a+(k-1)d.                       (6.1)

Smooth complex curves have the same ordinary and compactly supported Euler characteristic, so these are the usual genus/puncture values. If k=0 the right side is -d. If k>=2 it is at least d>=2. Hence k=1, and then a=1 and b=0. Fibers with zero Euler defect contribute no separate defect term, but they remain among the k exceptional values in (6.1). QED.

For the high-genus branch, d=2g+s-2>=3, because a nonempty affine curve has s>=1. The localized control satisfies the analogous formula with chi(X)=0 and k=b=1, so it survives exactly where it should.

**The remaining input to this replacement:** derive the three-way special-fiber condition in the Euler lemma from the generic lift, on the original smooth irreducible-fiber polynomial family. Finite GEOMETRIC monodromy degeneration theory is the relevant interface. Finite order on H^1 alone, or a putative common invariant vanishing-cycle class, is not that interface. An A^1 fiber in the original polynomial plane has a classical rectification consumer; it is not being asserted for arbitrary acyclic surfaces.

## 7. Evidence and finite review obligations

The algebraic/local statements and the Euler lemma above have written proofs, not independent certification. Fresh Luna should check (2.1), all three local ideals (3.1), the vertical-component calculation, the nonunique actual-Keller control, the puncture count and chi=0 in (5.1), and all three integer cases in (6.1). No CAS is needed for these proofs; no CAS execution is claimed.

At this checkpoint neither the canonical E-SPECIAL parent nor E-GENERIC is promoted. This packet isolates the exact extension defects and supplies a materially different terminal mechanism with one named geometric input. Shared dashboards and literature files are untouched; integration proposals belong to the lane's integration note.
