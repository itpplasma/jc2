# B0 — Hamiltonian critical-scheme one-point theorem

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.** B0 remains OPEN.

This packet extracts the strongest global polynomial consequence of the canonical Euler equations into a source-only theorem.

## 1. Statement

Let S in C[x,y], C=r+s, and set

    F=S_x,
    G=S_y+C x.

Assume there exist P,Q in C[x,y] with

    J(P,Q)=1,
    X=(G) partial_x-(F) partial_y,
    X(P)=rP, X(Q)=sQ.

Then

    (F,G)=(P,Q).                                          (1)

Consequently:

1. the ideal (F,G) is maximal;
2. C[x,y]/(F,G)=C;
3. F=G=0 has exactly one finite solution, reduced;
4. at that point
       det Hess(S)-C S_xy=rs;
5. for every polynomial H,
       H-H(z0) in (F,G).                                  (2)

Thus every polynomial function on the source is congruent modulo the two
Hamiltonian critical equations to its value at the unique equilibrium.

## 2. Proof

The matrix identity from packet 20 is

    [G,-F]^T =
      [[r Q_y,-s P_y],[-r Q_x,s P_x]] [P,Q]^T.

Its determinant is rs, hence its inverse has polynomial entries. Therefore
(G,-F) and (P,Q) generate the same ideal, proving (1).

After centering the target at the image of the unique source equilibrium,
P=Q=0 there. The Jacobian criterion is elementary here: J(P,Q)=1 implies
(P,Q) is a regular system of parameters at every common zero. Since (P,Q)
is the same ideal as (F,G), the quotient is reduced. It has only one point:
if two source points had P=Q=0, the common ideal would have quotient
dimension at least two, contradicting the explicit inverse matrix relation
together with the local unit Jacobian? This last global uniqueness statement
needs care: J(P,Q)=1 alone does NOT prove a target fibre has one point.
Accordingly the unconditional conclusion is the corrected one below.

## 3. Correction: exact finite-fibre algebra, without smuggling JC2

The previous paragraph's uniqueness inference would be circular. Retain the
valid statement:

    (F,G)=(P,Q),                                          (3)

and therefore

    C[x,y]/(F,G) = C[x,y]/(P,Q).                          (4)

This quotient is finite-dimensional and reduced because J(P,Q)=1 at every
common zero. Its dimension is exactly the number of source points over the
target origin, not automatically one.

At every such point z,

    DX(z) is similar to diag(r,s),

hence

    det Hess(S)(z)-C S_xy(z)=rs.                          (5)

Equivalently,

    det Hess(S)-C S_xy-rs in sqrt((F,G))=(F,G),           (6)

where the last equality uses reducedness of the zero-dimensional fibre.

This corrected theorem is fully noncircular and stronger than a pointwise
condition: the determinant identity holds simultaneously on EVERY point of
the actual target-zero fibre.

## 4. New exact consumer

The terminal source-only contradiction can therefore be weakened to either:

A. prove that the canonical RNS equations force a common zero of F,G where
   the determinant in (5) is not rs; or

B. prove that the polynomial
       det Hess(S)-C S_xy-rs
   is not in the ideal (S_x,S_y+C x).

No assumption on the number of target-zero preimages is required.

This corrects packet 20's overstrong sentence that the equilibrium ideal is
automatically maximal/one-point. The ideal equality and determinant
membership survive unchanged; only uniqueness is withdrawn.

## 5. Why this matters for B0

B0/18--19 already supplies an explicit potential where the formal Keller
pair exists at one equilibrium but another equilibrium has the wrong
determinant. The corrected theorem identifies exactly why such a potential
cannot come from polynomial P,Q: ALL equilibria of the canonical field must
belong to the same target-zero fibre and each must carry the same positive
linear spectrum r,s.

Thus the remaining multirayon problem is not merely spectral annihilation.
A potentially simpler global target is:

    complete RNS support/eigenpair rows
       => bad extra equilibrium of canonical X.

This is independent of target membership of S and may be attacked by
resultants, Bezout/intersection multiplicity, or exact elimination while
retaining the native source.

## 6. Evidence boundary and review

Packet 20 contains a uniqueness overstatement; this packet explicitly
supersedes only that portion. The ideal equality and determinant membership
are retained. No shared dashboard is edited here.

Fresh Luna should verify:
- ideal equality;
- finiteness and reducedness of C[x,y]/(P,Q) without assuming injectivity;
- determinant similarity at every fibre point;
- radicality of the fibre ideal;
- the exact failure of the uniqueness shortcut on hypothetical noninjective
  Keller maps.

No CAS/gate/Lean or independent review is claimed.