# A canonical component-difference obstruction for integral primitives

2026-09-15. Decision: FOLLOW THROUGH on the nonzero descent class of 02.
Status: AUTHOR PROOF, independent review pending. This supplies a finite
pole-removal test for a given rational primitive, not a proof that every
actual H6 corner has a nonzero test.

## 1. Hypotheses and coefficient categories

Let B=C[x,y], P nonconstant, R=C[P], K=C(P), and D=J(P,-). Assume

    (P_x,P_y)=B,       ker(D:B_K->B_K)=K.                         (1)

The first assumption says all finite fibres are smooth. The second is
explicit: no algebraic-constant extension of K is silently identified with
K. It holds for the family P_b of 02 by its displayed K[x,x^-1] dictionary.
For an application where only geometric generic connectedness is known,
the constants-field identification must be checked. This note does not
use a source-root cover as a replacement for that hypothesis.

Fix a in C, f=P-a. Let its smooth irreducible components be C_1,...,C_r.
They are pairwise disjoint, since an intersection or a repeated factor
would make both partial derivatives vanish. Consequently

    B/fB = product_(i=1)^r O(C_i),
    ker(D:B/fB->B/fB)=C^r.                                       (2)

For the second statement, D is a nowhere-zero tangent derivation on each
component. A nonconstant rational function v would make C(C_i) finite
separable over C(v); a derivation zero on v would then be zero on that
field. Thus the constants of a nonzero curve derivation are C. This proves
(2), rather than supposing all componentwise constants are the same.

## 2. The finite pole-order filtration

For k>=0 define an additive space

    Z_(a,k)={q in f^-k B : Dq in B},
    H_(a,k)=image of Z_(a,k) in B_K/(B+K).                       (3)

At k=0 it is zero. Define E_B=B/DB, and write E_B[f^k] for the submodule
annihilated by f^k.

### Theorem 1: exact identification and component leading map

D induces natural isomorphisms

    H_(a,k) --D--> E_B[f^k].                                    (4)

There is a canonical injective map

    H_(a,k)/H_(a,k-1) -> C^r/C*(1,...,1).                       (5)

Equivalently, there is an exact sequence at its first three positions

    0 -> E_B[f^(k-1)] -> E_B[f^k]
      -> C^r/C*(1,...,1),                                     (6)

without any assertion that the last arrow is onto.

### Proof of (4)

For q=g/f^k, f^k Dq=Dg, so its source class is killed by f^k. Changing q
by B+K changes Dq by DB. If Dq=Dh for h in B, then q-h lies in K by (1),
so the kernel is zero. Conversely f^k[e]=0 means f^k e=Dg for some g in B;
then q=g/f^k lies in (3) and maps to [e]. QED.

### Proof and explicit formula for (5)

For q=g/f^k, Dq in B implies Dg in f^kB. Thus g modulo f lies in the kernel
(2). Extract its constant values (c_1,...,c_r) on the components and take

    ell_(a,k)(q)=[(c_1,...,c_r)] mod C*(1,...,1).                  (7)

Adding a polynomial to q changes g by a multiple of f^k. Adding a rational
function of P with pole order at most k changes its top coefficient by
the SAME scalar on all components. A rational function of P with another
pole, or a pole of larger order, cannot be the difference of two elements
of f^-kB modulo B. Hence (7) is well defined on H_(a,k).

If (7) is zero, subtract c/f^k from q using the common component value.
The new numerator vanishes modulo f, so q is in H_(a,k-1). Conversely a
lower-order pole has zero top coefficient. This proves (5)--(6). QED.

All tests use the actual numerator modulo the actual fibre ideal. They
make no sheet choice and add no function supported on an individual
component unless it is genuinely the reduction of that numerator.

## 3. Exact finite algorithm for a given rational source primitive

Suppose q in B_K is given and Dq=beta in B. Factor its finite denominator
in R as a product of powers of P-a. Partial fractions in P decompose its
vertical principal parts. At each a start at the highest pole order k.
Compute (7).

- A nonzero component-difference vector proves [beta]!=0 in E_B.
- If the vector is zero, subtract its common scalar multiple of (P-a)^-k
  and continue at order k-1.

There are only finitely many places and finitely many orders for this q.
The test terminates, and all vectors vanish exactly when q differs from a
polynomial by an element of K. By (1), this is exactly when beta has a
polynomial primitive. Different choices of the original primitive q differ
by K, so the obstruction is independent of that choice.

This is a precise local-cohomology/principal-parts replacement of ordinary
source exactness. Its support is the VERTICAL denominator divisor over
the P-line. It is not mislabeled as H^1 of an infinity cover. Infinity
charts may calculate it only after an actual comparison of their primitive
with this literal B-lattice.

## 4. Two immediate consequences

If the fibre P=a is connected, then r=1 and the target of (5) is zero.
Induction gives E_B[f^k]=0 for every k. Hence, under (1), the R-torsion
kernel of E_B->E_dR is supported only at DISCONNECTED smooth fibres.
If every finite fibre is connected, every B_K primitive of a polynomial
source can be made polynomial by adding a rational function of P.

Also dim_C E_B[f^k] <= k*(r-1), by (6). This bounds the pole-order pieces,
not the entire ambient module and not the torsion exponent of a fixed
source across unbounded corner families.

These conclusions are intentionally about the unbounded ambient primitive
space B. The separate bounded mark quotient F/DW may still obstruct even
when beta has a polynomial primitive outside W.

## 5. Independent geometric verification of the P_b source order

For P_b=x(1+x^b y), the fibre P_b=0 has two disjoint components

    C_1: x=0,       C_2: Z=1+x^b y=0.

For q=1/(b*x^b)=Z^b/(b*P_b^b), its numerator has component values

    (1/b,0).

This is not diagonal. Formula (7) at order b proves [1]!=0; applying the
same calculation to P_b^(b-1)q gives a nonzero order-one class. Together
with D(Z^b/b)=P_b^b this reproves the EXACT annihilator (P_b^b), independently
of the rational-function pole argument in 02.

The two proofs are compatible but genuinely different checks: 02 uses the
rational integration constants and divisorial regularity; here the finite
quotient B/(P_b) and its component constants detect the source.

## 6. What is missing for the universal corner theorem

To turn this into an H9/H10 contradiction one would need, for every actual
nontrivial corner, an explicitly computed rational source primitive with
one forced non-diagonal vector (7), OR a surviving bounded-mark class after
all vertical poles have been removed. No such uniform assertion follows
from the corner shape alone in this note.

In particular, an actual Keller mate Q gives a polynomial primitive and
all of (7) vanish. This is exactly the necessary vanishing that an eventual
corner theorem must contradict, not an argument that it already does.
The construction closes the polynomial-descent test for a supplied generic
primitive; it does not supply that universal forcing theorem.
