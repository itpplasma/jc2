# The full Hamiltonian sl₂ hypothesis reconstructs a Keller pair

9 September 2026. Bounded discovery endpoint with independent review.
Mathematical repository input: `jc2@0e1912721de5c8189a673dfa394b9df7a133f54d`.
The UFD reconstruction passed independent review of the complete argument
at SHA-256 `a58d3e3ce641028c632a915df0000a27aeef075736701c7ccad779be75d9162c`.
The review checked the Hamiltonian constants, Casimir, UFD factorization,
rank minors, fixed scheme, tangent representation, and conditional nilpotence
suffix. No polynomial local-finiteness mechanism or unrestricted inverse
was obtained. The preliminary weaker examples received separate fast screens.

## Exact scope

Let S=C[x,y], with Poisson bracket `{a,b}=a_x b_y−a_y b_x` and Hamiltonian
field `D_a={a,−}=−a_y∂x+a_x∂y`. Suppose polynomial fields e,f,h satisfy

    [h,e]=2e,  [h,f]=−2f,  [e,f]=h,

are divergence-free, have rank two outside a finite set, and have at least
one common fixed point. Then there exist polynomials r,s with

    {r,s}=1,
    e=r D_r,  f=−s D_s,  h=−D_(rs).                       (1)

Conversely any Keller pair with a nonempty zero fiber supplies these
properties. Its common fixed scheme is the reduced zero fiber, and its
tangent representation at each fixed point is the standard two-dimensional
representation. Thus adding that tangent condition does not strengthen the
hypothesis.

An arbitrary Keller pair can enter this scope after a target translation
choosing the origin in its image. This preserves constant Jacobian and the
question of invertibility.

## Proof of the reconstruction

Because each field is divergence-free, polynomial integration gives
Hamiltonians u,v,w with e=D_u, f=D_v, h=D_w. The bracket identities imply
that constants a,b,c satisfy

    {u,v}=w+a,  {w,u}=2u+b,  {w,v}=−2v+c.

Replace u,v,w by `U=u+b/2`, `V=v−c/2`, `W=w+a`. The identities become

    {U,V}=W,  {W,U}=2U,  {W,V}=−2V.                         (2)

The polynomial `K=W²+4UV` commutes with U,V,W under the Poisson bracket.
Their fields span the tangent space on a dense open set, so dK vanishes
there. Hence K is constant. At a common fixed point p all three
differentials vanish. Evaluating (2) at p gives U(p)=V(p)=W(p)=0, so K=0.

Put `E=2U`, `F=−2V`, `H=−W`. Then

    H²=EF,
    {H,E}=−2E,  {H,F}=2F,  {E,F}=4H.                       (3)

Let g be a greatest common divisor of E and F. Write `E=gE₁`, `F=gF₁`
with coprime E₁,F₁. For each irreducible polynomial, its exponent in H is
the average of its exponents in E and F. This is at least the smaller
exponent, so g divides H. Consequently `(H/g)²=E₁F₁`. Coprimality makes
every exponent in each E₁,F₁ even. Over C, constant units have square
roots. Therefore there are coprime r,s with

    E=g r²,  F=g s²,  H=±g rs.                             (4)

The two-by-two minors of the coefficient matrix of D_E,D_H,D_F are, up
to nonzero constants, E,F,H, by (3). If g were nonconstant, the divisor
g=0 would be a rank-drop divisor. The rank hypothesis excludes this.
Thus g is a nonzero constant. Absorb it into r,s and choose their signs
to obtain E=r², F=s², H=rs. Equation (3) now gives

    4rs{r,s}=4rs.

The factors r,s are nonzero polynomials, since otherwise the original
fields would not have generic rank two. Cancellation in the domain S
yields `{r,s}=1`, and the definitions recover (1).

The constant Jacobian makes dr,ds a polynomial coframe. In that coframe
the three fields are exactly the standard sl₂ fields in the functions
r,s. Their common-zero ideal is (r,s); every point is reduced, and the
linearized action is standard. Their minors vanish only at that finite
zero set. This also proves the converse.

## The remaining polynomial assertion

For (1), let `δ_s=D_r`, so `δ_s(r)=0`, `δ_s(s)=1`. Then, on the actual
polynomial lattice S,

    e^n(a)=r^n δ_s^n(a),  for all a∈S and n≥0.              (5)

Thus local nilpotence of e is equivalent to local nilpotence of δ_s.
Local finiteness of the whole sl₂ action would make every root field
locally nilpotent. The usual slice argument would then give S=C[r,s].
This is the known terminal suffix; (2)–(4) supply none of its local
nilpotence premise.

The sharp first missing assertion remains:

    a divergence-free sl₂ triple satisfying all stated hypotheses, with rank two off its
    finite fixed scheme, forces e to be locally nilpotent on S.

The reconstruction shows that these full hypotheses encode the original
Keller pair itself. They are not an additional restriction that has been
proved to exclude a hypothetical counterexample. No independent degree,
sign, integrality, or finite-generation argument for (5) was obtained in
this bounded pass.

## Primary comparison and weaker counterexample

Andriy Regeta, *Lie Subalgebras of Vector Fields and the Jacobian
Conjecture*, arXiv:1311.0232v1 (1 November 2013),
[primary PDF](https://arxiv.org/pdf/1311.0232v1), was opened through its
proofs. Over an algebraically closed field of characteristic zero,
Proposition 3.3 constructs Keller pairs from saff₂ subalgebras;
Theorem 4.1 and Corollary 4.3 identify conjugacy/algebraicity assertions
for saff₂ and aff₂ with JC2. Corollary 4.3 assumes algebraicity before
using group linearization. It supplies no automatic algebraization
theorem for our fields. Remark 4.2 gives a nonalgebraic Hamiltonian sl₂
example, and Lemma 2.2(c)–(d) records the constant-ring/slice suffix.

For clarity, that example contains

    A=x²∂x−2xy∂y,  B=x∂x−y∂y,  C=∂x.

All three divergences vanish and their span is sl₂. Direct calculation
gives `A^n(x)=n! x^(n+1)`, so the action is not locally finite. The minors
generate the ideal (y), and C has no zero. It therefore fails the full
rank and fixed-point hypotheses above. It refutes automatic algebraicity
from Hamiltonian sl₂ brackets, while leaving the precise missing assertion
unchanged.

The surviving result of this pass is the exact reconstruction theorem and
the removal of an unjustified algebraization premise. It is not a new
inversion producer, a counterexample to the full hypothesis, or a solution
of JC2.
