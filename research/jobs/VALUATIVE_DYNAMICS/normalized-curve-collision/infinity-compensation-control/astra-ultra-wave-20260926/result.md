# Exact Hénon infinity-compensation control

Status: independently authored proof and scoped no-go; fresh Luna review pending.
Worker: lead6/worker5. Consumer: VALUATIVE_DYNAMICS.
Mode: FALSIFY the transfer from degree/genus growth to finite collisions.

## Frozen inputs and scope

The inspected HEAD is `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
The SHA256 of `git diff --binary HEAD --` restricted to the four input paths
below is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty patch). Exact file SHA256 values:

| Input | SHA256 |
| --- | --- |
| `research/coord-20260926/replenishment/normalized-curves-proposal.md` | `4b039cc4ae0f7f52e331ba9b447234ddb59ffa3fc3f20861ce8382ded0c6ed89` |
| `research/coord-20260926/replenishment/freeze.json` | `ec5a049d583b814e777fa132dba7ff622c6d83656d9f110316ec9538b49df748` |
| `docs/agent/mathematical-contract.md` | `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5` |
| `docs/agent/rules.md` | `812e3234086823cfa84d1fa51ab69cf58f2d1e06e36894da446d0f8ca6eebeee` |

Dispatch: `python3 scripts/proof_context.py job
VALUATIVE_DYNAMICS/normalized-curve-collision/infinity-compensation-control`.
The author proposal's A/B lemmas and unreviewed idea-bank assertions are not
premises of the following proof. No archive or external literature is used.
The coefficient field is C; d is any integer at least 2; n is any integer
at least 0. There is no degree/iteration cutoff or computational extrapolation.

## Theorem and exact recurrences

Set H_d(x,y)=(y,y^d-x), C_0=V(y^2-x^3), and C_n=H_d^n(C_0).
Define p_0=t^2, p_1=t^3, and p_(n+2)=p_(n+1)^d-p_n. Then
gamma_n(t)=(p_n(t),p_(n+1)(t)) is the primitive normalization of C_n.
Writing D_n=deg(C_n), A_n=delta_aff(C_n), and I_n for the sum of
projective-closure delta invariants at infinity gives

    D_n = 3 d^n,               D_(n+1) = d D_n;
    A_n = 1,                  A_(n+1)-A_n = 0;
    I_n = D_n(D_n-3)/2,        I_0 = 0;
    I_(n+1)-I_n = (d-1)D_n((d+1)D_n-3)/2;
    I_(n+1) = d^2 I_n + 3d(d-1)D_n/2.

The arithmetic genus is g_a(n)=(D_n-1)(D_n-2)/2=1+I_n.
Every C_n has exactly one finite singularity, an ordinary cusp at (0,0).
Its affine conductor ideal, under the common normalization C[t], is
t^2 C[t]; its sole finite branch semigroup is <2,3>. The projective closure
has exactly one point and one analytic branch at infinity, namely [0:1:0].
No two distinct finite normalization parameters are ever identified.

## Proof

1. **Actual automorphism and common affine algebra.**
The Jacobian determinant of H_d is 1, and H_d^(-1)(x,y)=(x^d-y,x).
Induction gives gamma_n=H_d^n(t^2,t^3). Applying the polynomial inverse
gives both inclusions in

    C[p_n,p_(n+1)] = C[t^2,t^3] inside C[t].

Thus the function field is C(t), with t=t^3/t^2, and the parametrization
is primitive. The normalization is C[t]: t is integral over C[t^2,t^3]
and C[t] is integrally closed in the same function field. The quotient
C[t]/C[t^2,t^3] has basis the class of t, hence length 1. Its conductor
is t^2 C[t]. Away from t=0, t=t^3/t^2 is regular locally, so there are
no other finite singularities. The map H_d fixes (0,0) and is a local
analytic isomorphism everywhere, preserving the cusp germ and its
semigroup <2,3>. Finally, (s^2,s^3)=(t^2,t^3) implies s=t; composing
with an automorphism preserves this injectivity. These facts do not
depend on the pending general normalization or conductor lemmas.

2. **Exact pole orders and projective degree.**
All p_n are monic. Their degrees satisfy

    deg p_0=2,    deg p_1=3,
    deg p_n=3d^(n-1) for n>=1.

Indeed, d deg p_(n+1)>deg p_n at every step, beginning with 3d>2,
so the leading term in the recurrence never cancels. A generic affine
line pulls back by gamma_n to a polynomial of degree deg p_(n+1)=3d^n.
Since gamma_n is birational, its projective image has this degree D_n.
Equivalently, the line bundle of its basepoint-free homogenized
parametrization has degree D_n and the map onto its image has degree 1.

3. **Complete infinity support.**
Homogenize [p_n(t):p_(n+1)(t):1] to degree D_n on P^1. There is no
base point: on finite t the last coordinate is nonzero, and at t=infinity
the monic second coordinate is nonzero. The unique preimage of the line
at infinity is t=infinity, whose image is [0:1:0], since deg p_n<D_n.
This morphism P^1 -> closure(C_n) is finite and birational, so it is the
normalization. Consequently there is exactly one analytic infinity branch.
For w=1/t, the chart Y!=0 has local coordinates

    u=p_n/p_(n+1),    v=1/p_(n+1).

Their orders are (1,3) for n=0 and
(3d^(n-1)(d-1),3d^n) for n>=1. Thus the intersection multiplicity of
the infinity branch with the line at infinity is D_n; its multiplicity
is 1 for n=0 and 3d^(n-1)(d-1) for n>=1. One infinity branch does not
mean a bounded infinity delta, and its semigroup is not preserved by
the affine automorphism.

4. **Exact defect, with no omitted singularities.**
For the normalization nu:P^1 -> closure(C_n), the exact sequence

    0 -> O_(closure(C_n)) -> nu_* O_(P^1) -> Q -> 0

has Q of length equal to the sum of all projective local delta invariants.
Taking Euler characteristics gives length(Q)=g_a(n), since P^1 has genus 0.
The complete finite contribution is 1 by step 1 and the complete infinity
support is the single branch in step 3. Hence

    I_n = (D_n-1)(D_n-2)/2 - 1 = D_n(D_n-3)/2.

Substitution of D_(n+1)=dD_n proves both displayed infinity recurrences.
In particular, I_n tends to infinity while A_n remains 1. This proves
the theorem for all d>=2 and all n>=0.

## Independent exact checks and a mutated control

These checks concern mathematical behavior, not whether repository state
matches this text. They are not the basis for universalization.

* **Independent implicit-degree check.** Write H_d^(-n)=(a_n,b_n).
  Then a_0=x, b_0=y, a_(n+1)=a_n^d-b_n, b_(n+1)=a_n.
  For n>=1, deg a_n=d^n and deg b_n=d^(n-1), with leading monomials
  x^(d^n) and x^(d^(n-1)). The irreducible defining equation
  b_n^2-a_n^3 therefore has degree 3d^n. This independently checks
  the generic-line degree calculation.
* **Local infinity check at d=2,n=1.** Here C_1 has equation
  (x^2-y)^3-x^2=0. At [0:1:0] its equation is
  (u^2-v)^3-u^2 v^4=0. Put z=u^2-v; (u,z) are analytic coordinates.
  The exact parametrization is u=w^3/(1-w^4), z=w^10/(1-w^4)^2.
  Its value semigroup is <3,10>: distinct monomials of weight below 18
  cannot have equal weight (the first such equality has weight 30),
  and <3,10> already contains every integer >=18. Its gaps are
  1,2,4,5,7,8,11,14,17, giving local delta 9 independently of the
  global genus calculation. This agrees with 6(6-3)/2=9.
* **Initial check.** The projective cubic C_0 has one affine cusp of
  delta 1 and smooth infinity parameter orders (1,3), so I_0=0.
* **Deliberately mutated recurrence.** Deleting the subtractive term
  in p_2=p_1^d-p_0 gives (t^3,t^(3d)). Its reduced image is the smooth
  graph y=x^d of degree d, and its normalization map has degree 3.
  Thus “degree equals maximum pole order” would fail without primitivity.
  Keeping only leading monomials destroys the exact common-algebra proof.

## Exact no-go and the surviving source gap

The control refutes each of the following implications without extra source
hypotheses: unbounded plane degree forces a finite collision; increasing
arithmetic genus forces increasing affine delta; fixed finite branch germs
and a fixed number of infinity branches provide a fixed total projective
genus budget. Here all genus growth occurs at infinity, and no collision
occurs. The geometric genus remains zero throughout.

It does **not** refute an upper bound on affine delta. It satisfies the
strong bound A_n=1. In particular, the ordinary bound
delta_aff(C_n)<=g_a(n) remains valid; it simply supplies no uniform bound
when D_n is unbounded. The fixed sole finite semigroup <2,3> really does
determine affine delta 1. Therefore the proposal capsule's broad phrase
“refute any alleged finite-conductor bound based only on plane degree or
invariant branch semigroups” requires this qualification; the stated
control cannot logically refute every such bound.

The control is an actual polynomial Keller map, but its generic field degree
is mu=1 and its nonproper-value set is empty. Its initial cusp is not an
actual nonproper component. Hence it neither refutes nor proves any theorem
whose indispensable hypotheses are mu>1 and an actual nonproper source orbit.

For that open case, retain one original polynomial Keller map
F:A^2_C -> A^2_C with mu=[C(x,y):C(P,Q)]>1 and S_F nonempty. Let D be
an actual component of S_F whose normalization is A^1, and D_n the reduced
closed image F^n(D). Conditional on the separately reviewed normalization
lemma, write d_n=deg(D_n), a_n=delta_aff(D_n), and i_n for the COMPLETE
infinity delta of its projective closure. Then exactly

    a_n+i_n = (d_n-1)(d_n-2)/2.

This identity supplies no missing bound. A useful upper-bound producer would
be a theorem deriving, from this same F and its actual missing boundary,
a finite B(F,D) with a_n<=B(F,D) for all n. In the displayed identity that
is equivalent to the lower estimate
i_n >= (d_n-1)(d_n-2)/2-B(F,D); changing notation to infinity defects does
not construct it. A different mechanism that prevents infinity from
absorbing growing genus gives a lower estimate for a_n, and still needs
an independent upper bound before producing a contradiction.

Conditional on the separately reviewed conductor cocycle, write
c_n=a_(n+1)-a_n>=0 for the exact sum of newly identified branch contacts.
A finite upper bound implies only finitely many c_n>0, since each positive
c_n is an integer at least 1. To contradict it, source geometry must force
infinitely many positive increments (or directly force their partial sums
past the bound). Forcing only one collision is insufficient.

First unsupported bridge: the actual hypotheses mu>1 and D subset S_F do
not, in this packet, produce either a uniform bound on a_n or recurring
collisions. No new scalar balance is asserted to repair this bridge.

Next distinct test: require a proposed source-derived bound to specify the
actual valuation/divisor or conductor-algebra relation on ONE completion
of the original F that proves uniformity in n, retaining every infinity
branch and missing-prime marking. Its use of mu>1 and D subset S_F must
be explicit and unavailable in the Hénon control. Without such a relation,
additional finite iterates of this control add no information.

Nonclaims: no inverse theorem, no mu>1 Keller counterexample, no new source
collision producer, no proof of bounded affine delta on a nonproper orbit,
no literature novelty claim, and no promotion of the pending A/B lemmas.
This artifact is worker evidence only; the controller owns review and status.
