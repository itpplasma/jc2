# All formal nodal corrections and the remaining polynomial gap

2026-10-05. Author argument; independent audit is recorded separately.
Read base: `5db784d8a6fe12232fb4f5dfb0a0d60d6f49de09`.
JC2 and unrestricted polynomial nodal completion remain OPEN. No theorem
status, shared queue, or strategy is changed by this packet.

## 1. The tested implication and nearest evidence

Keep the original source `S=C[s,t]` and Jacobian orientation `(s,t)`.
The proposed new obstruction was that the nodal slice

    P(0,t)=t^2,       Q(0,t)=t^3-t                    (1)

forces branching in every exact constant-Jacobian completion. The points
`t=1,-1` have the same image `(1,0)` and transverse image tangents.
The real polynomial problem permits arbitrary finite degrees and ALL
correction terms, not only the separated form `P=t^2+f(s), Q=t^3+g(s)t`.

The archive already contains precisely the separated square-root example:
`research/coord-20260922/bm1-r8c-b1-degree-two-line/proof.md`, sections 4--7.
That author packet identifies global polynomiality as the gap and expressly
allows higher t-degree terms. Its local node calculation excludes nothing.
Our preceding chat diagnostic reconstructed that known skeleton; it was not
a new source obstruction. The global collision primitive in
`docs/exact-chord-potential.md` likewise does not exclude escaping endpoints.

The first nonautomatic question is whether allowing every correction forces
an obstruction to polynomial completion. The cheapest screen below refutes
forced BRANCHING at the formal scope. It does not refute a theorem requiring
both outputs to be polynomials on the whole original plane.

## 2. An exact rational completion removes the square root

Let `h=1+3s/2` and set

    P=t^2/h^2-s,       Q=t^3/h^3-t.                  (2)

These are rational functions, regular on `D(h)` and along the ENTIRE line
`s=0`, including both node preimages. Direct differentiation gives

    J_(s,t)(P,Q)=1.                                  (3)

There is no algebraic branching in (2). The outputs have genuine poles of
orders two and three on the original finite coordinate line `h=0`. Thus (2)
does not define a polynomial-plane Keller pair. Source units on D(h) include
the nonconstant unit h; source units on the original plane are only C*.

This example comes from the formal source correction

    u=s+3s^2/4,       v=t/h,       J_(s,t)(u,v)=1,
    1+3u=h^2.                                       (4)

Compose (4) with the known formal pair

    F_*(u,v)=(v^2+2(1-sqrt(1+3u))/3,
              v^3-sqrt(1+3u)*v).                    (5)

The branch with constant term one becomes h, giving (2). The correction
fixes the whole central line pointwise. Its coefficients are polynomial in
t at every s-order. It transfers the square-root obstruction to finite
poles rather than repairing extension over the original plane.

The actual finite normalization for this control is explicit. Put
`A=h`, `w=t/h`; its source ring is `C[A,A^(-1),w]`. The polynomial target map
on the full plane `Y=Spec C[A,w]` is

    p=w^2+2(1-A)/3,       q=w^3-A*w,
    w^3-(3p-2)*w+2q=0,       A=1+3(w^2-p)/2.        (6)

Consequently `C[A,w]` is finite free of rank three over `C[p,q]`, with basis
`1,w,w^2`. Its field degree is three: the cubic is primitive and linear in q,
hence irreducible by Gauss's lemma. The smooth normal ring is the full
integral closure, not a selected local carrier. The original open removes
exactly `A=0`, whose image is the cusp `(p,q)=(w^2+2/3,w^3)`.
On Y the Jacobian is `2A/3`; the source change to `(s,t)` has the SAME volume
factor. Dividing these factors on D(h) gives (3). This is a localized source,
not the immutable polynomial source. It is the prior fold model in different
source coordinates; no new priority for that model is claimed.

## 3. A normal form accounting for every formal correction

Use the s-adic completion

    S_hat=C[t][[s]]=lim_N C[s,t]/(s^N).               (7)

This ring permits t-degrees to grow with s-order. It is not silently replaced
by the smaller ring of bounded-t-degree polynomials `C[[s]][t]`.

**Claim.** Every pair `P,Q in S_hat` satisfying (1) has a unique expression

    (P,Q)=F_*(u,v),       u=0 mod s,       v=t mod s,  (8)

with `u,v in S_hat`. Its Jacobian satisfies

    J_(s,t)(u,v)=J_(s,t)(P,Q).                       (9)

In particular, for `J(P,Q)=1` the correction `(u,v)` is a formal
area-preserving automorphism fixing the central line, and `u=s mod s^2`.
Conversely every such formal automorphism gives an exact formal completion.
This accounts for all correction freedom without a degree cutoff.

**Proof.** Seek the unique root `W=t mod s` of

    W^3-(3P-2)*W+2Q=0.                              (10)

At s=0 the polynomial vanishes at W=t and its W derivative is the CONSTANT
two. Recursively the coefficient W_n is determined by a polynomial in earlier
coefficients divided by two. Thus all W_n belong to C[t]; existence and
uniqueness hold in precisely (7), without a branch choice on the source plane.
Define

    A=1+3(W^2-P)/2,       v=W,       u=(A^2-1)/3.    (11)

Then A=1 mod s and (10) gives exactly `Q=W^3-A*W`. The square root in (5)
is the unique formal root with constant term one, namely A. Equations
(8) and uniqueness follow. By the chain rule and (6),

    J(P,Q)=(2A/3)*J(A,W)=J((A^2-1)/3,W),            (12)

which proves (9). For J=1, reduce the last expression modulo s: v_t=1,
u_t=0, so u_s=1. Hence `u=s+O(s^2), v=t+O(s)`. Solving successively for
s,t gives an inverse with polynomial-in-t coefficients in (7). Composition
is legitimate because u lies in (s). This proves the automorphism assertion
and the converse. No global source inverse is asserted.

At first order every possible correction is explicitly

    P=t^2+s*(-1+2t*b(t))+O(s^2),
    Q=t^3-t+s*(-3t/2+(3t^2-1)*b(t))+O(s^2),         (13)

with arbitrary `b(t) in C[t]`. Formula (11) gives `v=t+s*b(t)+O(s^2)`.
The higher freedom is exactly the formal source automorphism in (8), not
another independent condition on the nodal data.

## 4. One whole-source constraint and its precise limit

For ANY polynomial pair P,Q in S with `J(P,Q)=kappa in C*`, the cubic in
(10) is irreducible over `L=C(s,t)`. This does not require the nodal slice.

Indeed a reducible cubic has a root W in L. Its monic equation makes W
integral over the normal ring S, so W belongs to S. Then A from (11) belongs
to S and the polynomial chain rule from (6) gives

    A*J(A,W)=3*kappa/2.                              (14)

Units of S are C*, so A is a nonzero constant. Its Jacobian with W is zero,
contradicting (14). This proves irreducibility. It uses actual polynomiality
and the whole source's units; it cannot be transferred to the control D(h).

Irreducibility plus a global formal root along a line is not contradictory.
For a polynomial negative control take

    P=t^2-s,       Q=t^3-t-3s*t/2+s^2.

Its central slice is (1) and its Jacobian is `1+s*(3/2-4t)`, so it is not
Keller even though its Jacobian on the entire central line is one. Its cubic
is irreducible: as a quadratic in s its discriminant is

    (W-t)*(9*(W-t)-8*(W^2+t*W-2t^2+2)),

with a simple factor W-t. It is not a square over C(t,W); the primitive
quadratic is irreducible, and Gauss's lemma transfers this to C(s,t)[W].
Nevertheless (10) has its global formal root in (7). This control tests
only that weakened closing inference; it does not refute the Keller claim.

## 5. Disposition and surviving question

**REFUTED at formal scope:** every exact completion of the nodal slice must
retain square-root branching. Equation (2) is an exact rational falsifier.
**BANKED:** the all-correction normal form and polynomial-source cubic
irreducibility. They are elementary consequences, not new independent input
forcing an inverse. The known separated obstruction is credited, not repeated
as a breakthrough.

**OPEN:** exclude polynomial members of (8) with arbitrary finite degree.
If such a member existed, its selected W would be algebraic of degree three
over L, formal along the entire central line, and not rational. Normality
does not turn that algebraic formal root into a member of S.

The original attempted strategy still lacks a constraint on global polynomial
descent. Further finite jets or an assertion that the visible square root
must survive do not supply it. Reopening requires an actual source argument
controlling both outputs of (8) under all allowed corrections. No degree
census, new framework, or successor experiment is launched here.

Any noninjective source has a line joining a collision pair. This does not
put every collision curve into the cubic nodal form (1). No universal nodal
normalization, unrestricted JC2 proof, or polynomial counterexample follows.

`verify.py` retains exact identities, pole orders, generic first corrections,
finite Hensel reconstruction checks, genuine polynomial positive controls and
deliberate mutations. Finite reconstruction checks verify the implementation;
the recursive argument above, not a finite cutoff, proves the formal claim.
