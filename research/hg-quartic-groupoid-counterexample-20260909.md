# A quartic counterexample to HG

9 September 2026. Author proof; independently reviewed by Sol on the frozen proof below.
Statement tested: A2 (HG) in jc2
`cb1936156b86f7411b3cf90ab8678901fbfc459e`,
`research/bigger-picture-screen-20260909/SURVIVORS.md`.
The input worktree was clean; empty patch SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
This refutes the stated generalized HG assertion. Frozen reviewed SHA-256:
`9bdb62eaf235da97957ef08592659fa4684695eb957efae1ea0d1f531b33dbdf`.
It is not a plane Keller counterexample and does not resolve JC2.

## The polynomial map

On V times V with coordinates (x,y,u,v), use the linear Darboux coordinates

    q=x-u, r=(x+u)/2, p=(y+v)/2, s=y-v.

Thus `dx wedge dy-du wedge dv=dq wedge dp+dr wedge ds`.
Put k=q²p-2 and define two polynomials, each of total degree four:

    A=ks+qr(1-s²),
    B=qk-q²rs.

The map H=(A,B):A4->A2 satisfies all three HG hypotheses, and its zero scheme
is the nontrivial full equivalence relation described below.

## 1. Global Poisson commutation

One can expand the standard Darboux bracket directly to obtain `{A,B}=0`.
Here is an independent structural derivation of that identity.

Regard (q,s) as base coordinates with momenta (p,t), where t=-r. On D(q),
the translation `p'=p-2/q²` preserves the symplectic form, because the
one-form `2q^-2 dq` is closed. The two Hamiltonians become

    A=q²s p'+q(s²-1)t,
    B=q³ p'+q²s t.

These are the cotangent-linear Hamiltonians of the vector fields

    xi1=q²s partial_q+q(s²-1) partial_s,
    xi2=q³ partial_q+q²s partial_s.

They commute: the q-components of xi1(xi2)-xi2(xi1) are both 3q^4 s,
and the s-components are both q³(3s²-1). Cotangent-linear Hamiltonians
therefore Poisson commute. Since A and B are polynomials, their bracket
vanishes identically on all A4, not merely on D(q) or on the zero fiber.

## 2. The full Jacobian-minor ideal is the unit ideal

For the ordered columns (p,r), the Jacobian minor of (A,B) is

    M_pr=-q^4.

On q=0, one has A_s=-2, B_q=-2, and B_s=0. Thus the ordered (q,s) minor
restricts to -4. The differential has rank two at every point of A4.

For an explicit polynomial unit certificate, set

    M=M_qs
     =-3p²q^4+6pq³rs+8pq²-3q²r²s²-q²r²-8qrs-4,
    T=(M+4)/q,
    U=-(1/4) sum_{i=0}^3 (qT/4)^i.

Here T and U are polynomials, and the geometric-sum identity gives

    U M-(T^4/256) M_pr=1.

Thus the stated global Jacobian condition holds as an ideal identity, with
no appeal to behavior only along the relation.

## 3. Exact zero-scheme decomposition

Let J=(A,B) in C[q,r,p,s]. The identity

    qk=qs A+(1-s²)B

puts qk in J. The factors q and k are comaximal:

    1=(qp/2)q-k/2.

The quotient by qk therefore splits into its q=0 and k=0 factors.
On the first, A=-2s and B=0, so J induces (s).
On the second, q is invertible, B=-q²rs and A=qr(1-s²).
These generate (r), since `r=r(1-s²)+s(rs)`. Consequently

    C[q,r,p,s]/(A,B)
      = C[r,p] times C[q,q^-1,s],
    (A,B)=(q,s) intersection (r,q²p-2).

This is a scheme identity. It includes every component and every point of
the zero fiber; no saturation or deletion is used.

## 4. The complete equivalence groupoid

The first component q=s=0 is the diagonal (u,v)=(x,y).
On the second, r=0 gives u=-x and q=2x; q²p=2 gives
`x²(y+v)=1`. Hence this is exactly the closed graph on D(x) of

    sigma(x,y)=(-x,-y+x^-2).

The graph is closed in A2 times A2, with equations
`u=-x, x²(y+v)=1`, and is disjoint from the diagonal.
Both projections are etale open immersions onto D(x); the graph is
isomorphic to Gm times A1. The identity component projects isomorphically
to V. Thus both projections of the full zero scheme are etale and
quasi-finite.

The involution sigma has square the identity and determinant one.
The relation has two points in each class on D(x), and one point in each
class on x=0. Its inverse exchanges the endpoints; its identity arrows
are the full diagonal. Composition is the usual composition of identity
arrows and sigma arrows; two sigma arrows compose to the identity.
All these maps are regular on their actual fiber-product domains, since
1/x is regular on D(x). This verifies the equivalence relation as a
scheme with its full composition, not just as a set of pairs.

For example (1,0) is related to (-1,1), so the zero scheme is not the
diagonal. This completes the counterexample to the stated HG implication.

## Scope and verification

The construction preserves V=A2, its constant symplectic form, two globally
polynomial commuting Hamiltonians, global nonsingularity, the complete
zero scheme, and the finite equivalence groupoid. It does not assert that
A and B are endpoint differences of two source polynomials. That additional
hypothesis was explicitly absent from HG and remains load-bearing for the
original Keller adapter.

Author replay with SymPy under `/usr/local/bin/sage -python` expanded the
bracket to zero, verified M_pr=-q^4 and M_qs|q=0=-4, and returned the Groebner
basis `[pq²s-2s, pq³-2q, rs, qr]` for (A,B). The scheme proof and explicit
minor certificate above do not depend on that replay. Independent review verified global commutation, the unit minor certificate,
the full scheme identity, and every equivalence-groupoid hypothesis.
This is a paper counterexample to HG, not a formal verification or JC2 result.
