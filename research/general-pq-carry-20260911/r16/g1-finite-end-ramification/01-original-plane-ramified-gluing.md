# Original-plane ramified ends and an exact gluing obstruction

2026-09-16. AUTHOR-PROOF / explicit negative control; independent review pending.
This is not an FE counterexample: the exact mate is rational, not globally polynomial.
All statements below hold for every integer e>=1. No degree bound is put on alternative mates.

## 1. A submersion on the entire original plane

Let A=C[x,y] and put

    W=1+x^e y, P=xW=x+x^(e+1)y,
    H=W^e/e, q=1/(e x^e), D=J(P,-).

Native differentiation gives

    D x=-x^(e+1), D W=x^e W, D q=1, D H=P^e.       (1)

P is a submersion on ALL of A2: P_y=x^(e+1), and P_x=1 at x=0.
The polynomial H is not a Keller mate, since its Jacobian is P^e.
The rational function q is an exact mate on D(x), but has a pole on x=0.

## 2. True parameter and complete original-fibre calculation

Let p be transcendental, K=C(p), and identify p=P. The original generic-fibre ring is exactly

    S=K tensor_{C[P]} A=K[x,x^-1]=K[z,z^-1], z=1/x.

Indeed xW=p makes x invertible with inverse W/p, and y=(p-x)/x^(e+1).
There is no field extension or root-cover in this identification. On this fibre,

    x=z^-1, y=p z^(e+1)-z^e, P=p,
    W=pz, q=z^e/e, H=p^e z^e/e.                    (2)

Thus z is a TRUE uniformizer at z=0 of the original smooth completion P1_K.
This is a missing end, since x has a pole there. Its q-value is 0 and its
q-ramification index is exactly e. The only other missing point is z=infinity;
there q has a pole of order e. The generic field degree is e: z^e=e q is
irreducible over K(q), for example by Eisenstein at q in K[q][z].

The entire differential identity, not just its leading order, is

    -dx/P_y=z^(e-1) dz=dq.                          (3)

In the original two-dimensional chart the wedge identity is

    dx wedge dy=z^(e-1) dp wedge dz=dP wedge dq.     (4)

Consequently the canonical boundary order is e-1, and the label is e, agreeing
with the finite-end dictionary of R15-P2. Ramification of q, not of the
x-projection, is being calculated. Adding any polynomial c(P) to q changes the
boundary value to c(p) but does not change the parameter, index, or obstruction.

## 3. The local different causes no contradiction

After geometric scalar extension, write v=q=z^e/e. For k[[v]] subset k[[z]]
the different ideal is (z^(e-1)), and the trace-dual module is
z^(1-e) k[[z]]. One can verify the latter without assuming a trace formula:
the embeddings send z to zeta*z for zeta^e=1, whence

    Tr(z^j)=0 if e does not divide j,
    Tr(z^j)=e*(e v)^(j/e) otherwise.

A dual basis to 1,z,...,z^(e-1) is

    1/e, z^(e-1)/(e^2 v), z^(e-2)/(e^2 v), ..., z/(e^2 v).

The relative derivation is D=z^(1-e) partial_z. Its pole at the missing end
is compatible with regularity on S. Neither inverse different, local trace
duality, monodromy, nor exact integration forbids this e. Both (3) and (4)
hold exactly. Global polynomiality of q is the absent condition.

## 4. Exact local mates on a Zariski cover of the WHOLE original A2

The two principal opens D(x) and D(W) cover A2, because W-x^e y=1.
There are actual regular rational primitives on them:

    q_on_Dx = 1/(e x^e),
    q_on_DW = q_on_Dx-1/(e P^e)
             = (y/e)*sum_{j=0}^{e-1} W^(j-e).       (5)

Both have D-derivative 1. On their overlap D(P), their difference is

    q_on_Dx-q_on_DW=1/(e P^e).                     (6)

This is not a failure of local existence, even in the Zariski topology.
It is a failure to glue the same primitive globally.

The rational D-constant field is C(P): in C(P,x), D=-x^(e+1) partial_x.
The D-constant rings on BOTH D(x) and D(W) are C[P]. On D(x) this follows
from A[x^-1]=C[P,x,x^-1]. On D(W), a rational h(P) with a pole at c would
have a pole on a component of P=c in this open: for c=0 use x=0, and for
c!=0 use the whole nonempty fibre xW=c. Thus h has no finite pole.
On the overlap the constant ring is C[P,P^-1].

It follows that no choices of regular local primitives can remove (6):
changing either primitive adds a polynomial in P, whereas P^-e/e is not
polynomial. Equivalently its class in the Cech quotient

    C[P,P^-1]/C[P]

is nonzero. This is a calculation for the sheaf of D-constants, not a false
claim that the structure sheaf of A2 has nonzero H1. It specializes the
component-principal-part obstruction already computed in the one-shot
boundary/cokernel packet; that general classification is not claimed anew.

## 5. Exact component coefficient and exact annihilator of the unit class

The exceptional fibre P=0 has two disjoint smooth components

    C_x: x=0,                 C_W: W=0.

Since P^e q=W^e/e, the leading P-pole coefficient vector is

    ( (W^e/e)|C_x, (W^e/e)|C_W )=(1/e,0).           (7)

It is nonzero modulo the diagonal C*(1,1). A rational correction h(P)
changes the order-e coefficients by the same scalar on both components.
A higher pole of h creates an uncancelled higher pole; a lower pole cannot
remove the first entry. Thus the precise forbidden global datum is (7), not
an aggregate residue or a conjectured higher coefficient at z=0.

In fact

    D(A) intersect C[P]=P^e C[P].                  (8)

Proof: if DR=f(P), every rational solution is R=f(P)q+h(P), h in C(P).
At C_W, q is regular, so h cannot have a pole at 0 when R is polynomial.
On every fibre P=c!=0, q is also regular, so h has no other finite pole.
Hence h is polynomial. At C_x, ord(P)=1 and ord(q)=-e, forcing P^e to
divide f(P). Conversely D(H g(P))=P^e g(P), proving (8).

Consequently [1] in A/D(A) is nonzero and has annihilator exactly (P^e).
Its cyclic C[P]-submodule has length e. This equality of the annihilator
exponent and missing-end index is SPECIFIC to this family. The prior
arbitrary-genus controls have simple affine poles and unbounded end indices;
no universal exponent equality or bound is being inferred.

## 6. This rational model cannot be polynomialized by a dominant rational source map when e>1

Suppose T:A2 --> A2 is dominant rational, and both P'=P o T and
V=q o T are polynomials with constant nonzero Jacobian. Write X=x o T.
Then X^e=1/(e V). V is a nonconstant polynomial submersion, so every prime
component f of V=0 has ord_f(V)=1: a repeated factor would make its gradient
vanish along that component. Such a component exists over C. Taking its
integer-valued valuation gives

    e*ord_f(X)=-1,

impossible for e>1. Polynomial target automorphisms cannot evade the result,
since their polynomial inverse recovers P',V. This excludes this repair of
the model, not arbitrary plane counterexamples. The restriction e>1 is sharp:
for e=1 the rational substitution x=1/V, y=U V^2-V yields P=U,q=V.

## 7. Evidence and scope

scripts/check_finite_end.py checks native derivatives, original Laurent
substitution, the two component coefficients, trace duality by independent
multiplication matrices, and the integer valuation obstruction. The proofs
above are all-index arguments, not extrapolations from the regression range.

P1 already contains the e=1 rational-mate control up to a C(P) correction.
The one-shot packet already contains the general componentwise torsion theorem
and arbitrary-genus rational controls. The added use here is the explicit
all-e true-parameter/gluing/annihilator calculation, its rational-pullback
obstruction, and the polynomial finite-thickening controls in note 02.
No assertion of historical novelty, independent review, FE, or JC2 is made.
