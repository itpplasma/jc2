# Terminating source-pole reduction and the full two-pole e=2 exclusion

26 September 2026. AUTHOR PROOF; independent mathematical review required.
Read base: 91b938751a052672cebf5c0bf1478ed816e536a6.
Universal target: U1, W16_GLOBAL/ramified/well-founded-source-reduction.
Consumer: W16_INTEGRALITY, with source-admission handoff to W16_SCOPE_ASSEMBLY.
Evidence continuation of the existing all-prime-adapter-coverage package; no
new worker, scheduling change, or parent-theorem promotion is asserted.

## Claim, scope, and exact gain

Fix ONE hypothetical nonautomorphic polynomial Keller map F=(P,Q), J(P,Q)=kappa
in C*, the original source S=C[x,y], R=C[P,Q], and its finite normalization
A in L=Frac(S). Select one actual ramified missing prime M using the reviewed
ramified-prime selector. Normalize its valuation nu to have value group Z.
Let e=e_M>=2 be its actual normal ramification index.

Using the existing per-prime chart admission, and the primitive quotient
reconstructed below, start with

    x=u^(-q), y=phi(u)+u^(q+e)c,                         (1)
    phi(u)=-sum_j beta_j u^(q+e-j), beta in w*C[w].

The finite polynomial beta and every source coefficient are unrestricted.
All intersections below use their stated embeddings of this SAME source.

THEOREM. A finite sequence of polynomial source automorphisms and explicit
changes of auxiliary Kummer chart, preserving nu, e, R, and the entire source
intersection, gives exactly one of the following two kinds of terminal record:

(R) nu(x)=-q<0 and nu(y)>0, with deg(beta)<=q+e-1 and beta_e=0;

(B) nu(x)=-q, nu(y)=-r, 2<=q<r, q does not divide r, and, with
    d=gcd(q,r), a=q/d, b=r/d,

        d*(a*b-a-b)<e.                                  (2)

In (B), q<2e, r<3e, and deg(beta)=q+e+r<6e. These are derived bounds,
not computational cutoffs. For each fixed e the pole pairs in (B) form a
finite explicitly defined set. Coefficients and source-output degrees are
not bounded or enumerated. The complete reduction covers composite q and
interacting beta residues, not only the earlier coprime-pole subfamily.

Moreover, when e=2, (B) is IMPOSSIBLE for a Keller pair. Thus every actual
ramification-two record reaches (R), with the same source and same e.

What this does NOT prove: (R) is impossible, e is bounded, higher-delay
systems terminate, or W16/JC2 is resolved. It also does not bound q in (R).
The obstruction remaining after the reduction is explicit, not suppressed.

## 1. Actual valuation, primitive chart, and residue identity

The chart field E=C(u,c)=L(u), u^q=1/x, is cyclic of degree q over L.
For zeta^q=1 its deck action is

    u -> zeta*u,
    c -> zeta^(-(q+e))*c
         +sum_j beta_j*(zeta^(-j)-zeta^(-(q+e)))*u^(-j).

Let g=gcd(q,{e-j:beta_j!=0}) and s=gcd(g,e). The subgroup preserving the
u-adic Gauss valuation is mu_g: a nonzero negative-power coefficient in the
displayed action changes the value of c. Its residue action is multiplication
by zeta^(-e), whose kernel has order s. Tame DVR theory therefore identifies
s as the ramification of this chart valuation over its restriction to L.
Here s=gcd(q,e,{j:beta_j!=0}); empty supports are treated by the same gcd rule.

All exponents in (1) are divisible by s. Replace u by v=u^s and divide q,e,j
by s. For every source polynomial its old pullback is a Laurent polynomial
in u^s,c, and is regular iff the same expression is regular in v,c. No
membership row is lost. The quotient has inertia one. The determinant chain
rule e_chart=s*e_M gives its exponent exactly e_M, not merely an upper bound.
Rename this primitive chart as (1). This is the same construction as the
existing primitive-residue-exact-contact packet, included to specify the
normalization used in (2).

Every source polynomial has a finite Laurent pullback. Therefore

    I=S intersect C[u,c] = {f in S:nu(f)>=0}.             (3)

Exact J gives d(x dy-kappa^(-1)P dQ)=0. A closed polynomial 1-form on the
plane is polynomially exact. Its Laurent pullback has zero du/u residue,
whereas P dQ is regular. Since Res(x dy)=-q*beta_e, we obtain beta_e=0.
This applies again in each new source frame; the nonzero constant Jacobian
may change sign or scale, but no residue assumption is introduced.

## 2. Pole pivot: rebuilding the WHOLE chart after exchanging coordinates

Assume nu(y)=-r<0 with leading coefficient a in C*, and put n=q+e.
Choose eta with eta^r=a. In the formal field C(c)((u)) set

    v=y^(-1/r)=u/eta+O(u^2), s0=y, t0=x.

This is a formal embedding of the NEW auxiliary field L(v), not a claim
that v belongs to the old rational cover E. It satisfies v^r=1/s0.
Since (s0,t0) are polynomial source coordinates, this new field has degree
r over L and equals C(v,t0).

At fixed s0, implicit differentiation of y=phi(u)+u^n*c gives

    (du/dc)|s0=-u^n/y_u,
    (dx/dc)|s0=q*u^(e-1)/y_u
                =-q/(r*a)*u^(e+r)+O(u^(e+r+1)).

Formal inversion u=eta*v+O(v^2) now shows that every Laurent coefficient
of t0=x, through exponent r+e-1 in v, is CONSTANT in c. Its coefficient
at exponent r+e is affine in c with nonzero slope

    -(q/r)*eta^e.                                      (4)

Let psi(v) be the finite Laurent part with exponents below r+e, and define

    C'=v^(-(r+e))*(t0-psi(v)).

This is a rational element of L(v), and its formal value is zero with a
nonconstant affine residue in c. The field is C(v,C'), and EXACTLY

    s0=v^(-r), t0=psi(v)+v^(r+e)*C'.                    (5)

Every F in S=C[s0,t0] has a finite Laurent expression sum v^k F_k(C') in
this new chart. At its least nonzero exponent, F_k evaluated on the affine
residue (4) is not identically zero. Therefore its old nu-value is exactly
that least exponent. This proves BOTH directions of

    S intersect C[u,c] = S intersect C[v,C'].           (6)

In particular (5) is an all-degree chart with new q=r and the SAME e.
Its finite psi defines beta_new in w*C[w]. The source change is just a
swap, not a fractional source automorphism; the r-th root lives only in the
auxiliary cover. No degree or delay of P,Q is asserted to remain unchanged.

Actual-normalizer check: P,Q lie in the new chart ring by (6). Each element
of A is integral over R and belongs to L. Since C[v,C'] is normal and its
fraction field contains L, it also contains A. Thus (5) supplies a morphism
to the SAME finite normalizer Y=Spec A. Its generic v=0 valuation restricts
to nu on L, so it is centered at the same M. Other primes remain the same
source data. The primitive valuation remains primitive, and hence e=e_M.

The previous simple-pole theorem is the r=1 specialization. The new statement
is a full arbitrary-r source/chart pivot, not a simple-pole normalization
silently extrapolated to higher poles.

## 3. A well-founded polynomial coordinate reduction

Maintain a chart as in (1), with its first source coordinate polar. Write
q=-nu(x)>0 and r=-nu(y), and use the integer-pair measure

    ( q+max(r,0), q )                                  (7)

in lexicographic order on positive integers.

If r<=0, stop. A value-zero coordinate has constant residue because the c
term of (1) has strictly positive exponent; subtract that constant once.
The remaining nonzero coordinate has positive value, producing (R).

If 0<r<q, apply the pivot of section 2. The first entry of (7) is unchanged
and the second decreases from q to r.

If r>=q and q divides r, let a be the leading coefficient of y and replace

    y by y-a*x^(r/q).

This is a polynomial source automorphism with determinant one. Its chart
expression is again of type (1), with the SAME q,e,c, and its pole order is
strictly smaller than r. Thus the first entry of (7) strictly decreases.
No source output is replaced; the same P,Q are re-expressed in new coordinates.

If r>=q and q does not divide r, stop in a two-pole record. Here necessarily
2<=q<r. These are all cases. There is no nonterminal step preserving (7),
so the algorithm terminates. Root-cover pivots do not reduce the measure
by assumption: their second-entry decrease has just been proved explicitly.

At every step (3) and (6) preserve full membership and every finite source
coefficient, and the same R and actual normalizer remain attached. This is
not an approximate-root replacement of Q, which would destroy constant J.

## 4. Whole-polynomial sign obstruction from the complete beta gcd tower

This section explicitly imports two published key-form facts, rather than
claiming that every Laurent key form is a source polynomial.

[M16] P. Mondal, Algebraicity of normal analytic compactifications of C^2
with one irreducible curve at infinity, Algebra & Number Theory 10 (2016),
1639-1682: Theorem 3.17(1),(3),(4), Definition 3.20, Proposition 3.21.
Primary PDF: https://msp.org/ant/2016/10-8/ant-v10-n8-p02-p.pdf
The relevant statements were read at printed pp.1650-1652 (PDF pp.12-14).

[M17] P. Mondal, How to Determine the Sign of a Valuation on C[x,y],
Michigan Math. J. 66 (2017), 227-244: Theorem 1.4, printed p.229.
Primary author PDF: https://pinakimondal.org/papers/mmj.pdf

For delta=-nu, the generic descending Puiseux expression is precisely
phi(x^(-1/q))+c*x^(-n/q), with delta(x)=q>0. Its key forms are finite.
List ALL nonzero exponents m_1<...<m_t<n in phi; exponents which do not
change a gcd may be retained. Define

    d_0=q, d_i=gcd(d_(i-1),m_i), g=d_t,
    K=sum_i (d_(i-1)-d_i)*m_i,
    Sigma=g*n+K.                                      (8)

Then the last key form has valuation

    nu(last key form)=n+K/g=Sigma/g.                   (9)

Adapter for (9): the fixed Puiseux prefix has polydromy q/g. By [M16],
the last key form is monic of y-degree q/g and has conjugate Puiseux roots
agreeing with this prefix through all exponents below n. The degree follows
also by multiplying the essential degree multipliers of Proposition 3.21;
the final generic Puiseux multiplier is g, and is not included in that
product. Among the q lifts of the fixed prefix, exactly d_(i-1)-d_i first
separate at exponent m_i. Each distinct conjugate is counted g times.
The matching root contributes n: its fixed coefficient at that exponent
cannot cancel the transcendental c. All other roots contribute the sum
K/g. Subsequent Puiseux terms have greater order and cannot change it.
This proves (9). It does NOT identify the last key form with the raw cyclic
norm or its polynomial part, and does not assert polynomiality of key forms.

If Sigma<0, then delta(last)>0. By [M17], delta is positive on every
nonconstant polynomial, so I=C.

If Sigma=0, [M17] gives delta(f)>=0 for every source polynomial. A nonzero
member of I therefore has nu=0. Reduction to the valuation residue field
is injective on I: a nonzero kernel element would have positive value,
which is impossible. That residue field has transcendence degree one.
Consequently trdeg_C(I)<=1. It cannot contain the algebraically independent
P,Q of a Keller pair.

We conclude, uniformly over arbitrary mixed beta and composite q:

    an actual Keller chart necessarily satisfies Sigma>0.     (10)

The sign theorem is doing genuine whole-polynomial work. A negative value
of a NONPOLYNOMIAL key form, taken alone, would not justify this conclusion.
No assumed algebraic contraction or bounded source support is used.

## 5. Finite positive-pole terminal set from ramification alone

At a two-pole terminal record, m_1=-r and d_1=d=gcd(q,r). Every later
fixed exponent is at most n-1, and g<=d. Hence

    K<=-(q-d)*r+(d-g)*(n-1),
    Sigma<=-q*r+d*r+d*n-d+g
          =d*(e-d*(a*b-a-b))-d+g
          <=d*(e-d*(a*b-a-b)).                         (11)

Since Sigma>0, equation (2) follows. Here a,b>=2 are coprime, b>a, so
L=a*b-a-b>=1. Moreover a<=L+1 and b<=L+2. Therefore

    d<e, q=d*a<=d*L+d<e+d<2e,
    r=d*b<=d*L+2d<e+2d<3e.                             (12)

The exact finite arithmetic terminal set is

    {(d*a,d*b): d>=1, 2<=a<b, gcd(a,b)=1,
                  d*(a*b-a*b)<e}.

This controls the COMPLEMENT of the old coprime-pole theorem: noncoprime
positive poles can no longer grow independently of e after the lawful
coordinate reduction. The bound does not eliminate e, source degree, or
delay. In the regular-coordinate alternative (R), q can remain unbounded.

## 6. Complete exclusion of terminal two-pole records at e=2

Equation (2) forces d=1 and a*b-a-b=1, hence (q,r)=(2,3). The remaining
case is excluded directly, without assuming the earlier all-residue author
theorem has already passed review.

Now n=4. Remove the u^(-2) and constant terms of phi by y->y-f(x).
The residue condition beta_2=0 removes the u^2 term. The FULL remaining
chart is therefore

    x=u^-2,
    y=A*u^-3+B*u^-1+C*u+D*u^3+u^4*z, A!=0,            (13)

with arbitrary A,B,C,D and chart residue variable z. Put

    H=y^2-[A^2*x^3+2*A*B*x^2+(B^2+2*A*C)*x
                         +2*A*D+2*B*C].              (14)

Direct expansion gives H=2*A*z*u+O(u^2). It is monic of y-degree two.
Every source polynomial has a unique finite expansion

    F=sum_(i,k>=0, j=0,1) a_ijk*x^i*y^j*H^k.

Its valuation is exactly min(-2i-3j+k). For fixed k, tied orders force
j=j' by parity and then i=i'. For different k, the tied leading coefficients
are different powers of the transcendental 2*A*z. No cancellation occurs.
Every nonconstant regular term consequently has k>=1. Thus

    I subset C+H*S.

Writing P=p0+HU and Q=q0+HV gives

    J(P,Q)=H*(U*J(H,V)+V*J(U,H)+H*J(U,V)),

which cannot be kappa in C*. This excludes (13) at every source degree
and for all lower parameters. It completes the e=2 TWO-POLE branch of
the terminating reduction, not the regular-coordinate branch.

## 7. The residual is real mathematics, not a hidden completion claim

The full remaining universal statement is to exclude (R) for all e>=2,
and the bounded-by-e terminal set (B) for e>=3, or derive another lawful
reduction on these records. No argument above provides that statement.

For example x=u^-1, y=-u^2+u^3*c is a regular-coordinate e=2 chart. The
source polynomials P0=x^3*y+x and Q0=y both belong to its intersection,
but J(P0,Q0)=1+3*x^2*y is nonconstant. This is a membership control, not
a Keller pair. It prevents identifying arrival in (R) with contradiction.
The existing selected delta=1 theorem needs its own source-degree/delay
hypotheses and does not exclude every pair in this intersection.

BGV, arXiv:2609.05746v1, Theorem 11.2(1)-(3), printed pp.52-53, supplies
an A1-fibration and auxiliary charts for the actual one-prime partial
normalizer. Its statement does not give the two pole bounds (12), does
not force the other source coordinate to have nonnegative valuation in
arbitrary frames, and does not settle (R). The source-chart entrance is
existing evidence, not novelty attributed to the present calculation.

Review obligations: independently reconstruct the general-r pivot and its
whole-intersection equality, check the last-key degree/value adapter in
(9) against [M16] including nonprimitive normalization, apply both zero and
negative cases of [M17] with the correct signs, and verify the e=2 end case.
A failure reopens only the dependent conclusion; no numerical checker can
certify the imported theorems or the complete source-to-chart entrance.

W16 and JC2 remain OPEN. The mathematical deliverable is a terminating
all-chart source-pole reduction with an exact terminal domain, and a full
closure of its ramification-two two-pole branch.
