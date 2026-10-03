# One radial derivation detects the entire missing boundary

3 October 2026. AUTHOR RECONSTRUCTION; INDEPENDENT REVIEW NOT RUN.
Read base: 45ba555acc93a96ae3c4d0882166f331f1e53a4f.
Consumer: B0_NEW_GLOBAL_INPUT, whole-source obstruction.
Suggested location: research/jobs/B0/source-global-sol-20261002/euler-family/all-source-audit-20261003/.

**Outcome: no universal boundary-vanishing theorem and no JC2 completion.**
This packet supplies an all-source filtration and audits the attempted closure.
It does not add another q,N profile exclusion. The finite-normalizer construction
and the conditional Euler inverse mechanism are inherited explicitly. The exact
filtration below does not justify promoting any canonical node.

## 1. The unchanged, unrestricted source

Let P,Q in S=C[x,y] satisfy J(P,Q)=kappa != 0. Set

    R=C[P,Q], K=Frac(R), L=Frac(S), mu=[L:K],
    A=the integral closure of R in L,
    X=Spec(S) open in Y=Spec(A), Z=Y minus X.

Use the actual Zariski-main open immersion. The existing complete-boundary
packet supplies: A is finite over R, A is contained in S, S=A[x,y], and Z
is the finite union of the pole divisors of x or y on normal Y. It has no
additional isolated component. No finite map X -> Spec(R) is assumed.

Write the missing height-one primes as E_1,...,E_b, with normalized
valuations v_i. Their images D_i under the finite map Y -> Spec(R) are
height-one target curves, possibly with repeated images. Let e_i,f_i be
the actual ramification and residue-field indices. Put

    alpha_i=max(0,-v_i(x),-v_i(y)) > 0.

Choose ONE target point c=(c1,c2) in an open over which the original map
is finite etale, disjoint from the image of Z. Such an open exists by
clearing denominators in the algebraic equations for x,y over K. All
mu points of that fibre are retained. No source coordinate is changed.
No claim is made that translating a canonical Laurent expansion preserves N.
There is no use of that expansion in this proof.

Define the actual polynomial derivations

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa,
    E=(P-c1)D_P+(Q-c2)D_Q.

They preserve S; E preserves R. Moreover E(P-c1)=P-c1,
E(Q-c2)=Q-c2, div(E)=2. These are identities on the entire source.

## 2. One centre is transverse to every missing target divisor

Let h be an irreducible polynomial defining any distinct D_i in target
coordinates u,v. Since h(c) != 0, the target radial derivation

    E_c=(u-c1)partial_u+(v-c2)partial_v

satisfies h not dividing E_c(h).

Indeed, if E_c(h)=a h, the degree bound makes a a constant. Evaluation
at c gives a=0. Expansion into homogeneous parts centred at c then
makes h constant, a contradiction. This proof also treats target lines
and uses no generic shape or degree restriction on D_i.

Consequently E(h) is a unit at the generic point of EVERY D_i at once.
The same E therefore has a nonzero transverse component at all missing
primes, including unramified ones. Repeated target images are not discarded.

## 3. Exact pole growth, not a local-finiteness producer

At E_i use a tame completed DVR after an unramified coefficient extension.
A target uniformizer h has h=t^(e_i). A separating target residue parameter
and its finite separable residue extension supply a coefficient field.
The leading normal part of E is

    E(t)=(c_i/e_i)t^(1-e_i)+higher terms, c_i != 0,

where c_i is the residue of E(h). Its action on the coefficient field is
regular. These statements follow from E(h) being a unit and characteristic
zero; regularity of E on A is NOT assumed.

For any nonzero f in L,

    v_i(E f) >= v_i(f)-e_i.

If v_i(f) != 0, equality holds. To check this, write
f=t^m(a_0+a_1t+...), a_0 != 0. The normal derivative of the first term
has order m-e_i and nonzero coefficient m*a_0*c_i/e_i. Derivatives of
coefficients and subsequent terms have strictly higher order. Completion
and the unramified extension do not change the valuation statement.

For a pole, m<0, every subsequent exponent remains negative. Hence

    v_i(E^n f)=v_i(f)-n e_i                    (PG)

for ALL n>=0. Its leading coefficient is

    a_0*(c_i/e_i)^n*product_{j=0}^{n-1}(m-j e_i).

In particular the formula applies to whichever ORIGINAL coordinate x or y
has a pole at E_i. It includes e_i=1. It does not replace e_i by e_i-1.
The corresponding E iterates are linearly independent, also modulo R,
since R has no negative valuation there and the pole orders are distinct.

This is a conditional consequence of a missing prime, not its exclusion.
Polynomial iterates may have increasing polynomial degree and pole order.

## 4. A finite-module filtration with an exact complete boundary cycle

Let

    M_0=A+Ax+Ay,
    M_n=sum_{j=0}^n A E^j(M_0),
    F_n=M_n^{**},

where the double dual is over A, viewed in the common field L. Equivalently
it is the rank-one reflexive hull (A:(A:M_n)). The symbol F_n here denotes
a module, not the original polynomial map.

Each M_n really is finite. Choose finite R-generators b_1,...,b_k of M_0;
these exist because A is finite over R. The Leibniz rule and E(R) subset R
give

    M_n=sum_{ell=1}^k sum_{j=0}^n A E^j(b_ell).

Every generator belongs to S. A common nonzero denominator exists for
each finite list, so its reflexive hull is a finite fractional A-module.
Off Z, M_n and F_n are both O_X: x,y and all their derivatives are regular
there, and 1 belongs to M_0.

At every missing E_i, (PG) and the general derivative lower bound give

    (M_n)_{E_i}=(F_n)_{E_i}
               =t^(-alpha_i-n e_i) A_{E_i}.       (LOC)

The lower inclusion follows by choosing x or y with pole order alpha_i
and differentiating it n times. The opposite inclusion follows from the
valuation lower bound for every element of M_0. No root or factor is selected
as a substitute for the complete list of primes.

Normality now determines the entire reflexive module:

    F_n = Gamma(Y, O_Y(D_0+n D_1)),
    D_0=sum_i alpha_i E_i, D_1=sum_i e_i E_i.     (FIL)

These are Weil-divisor modules; Cartier or Q-factorial assumptions are not
needed. At every other height-one prime the allowed pole order is zero.
In particular F_n is contained in S, by normality on the original open X.

The following conclusions hold for ALL n>=0:

1. F_n subset F_(n+1) and E(F_n) subset F_(n+1).
2. At E_i the quotient F_(n+1)/F_n has A-DVR length EXACTLY e_i.
3. The support of that quotient is exactly Z.
4. At each height-one target prime p, its R-DVR length is

       sum_{E_i over p, missing} e_i f_i.       (CYCLE)

Thus EVERY layer records the same complete missing-sheet cycle, including
unramified missing cycles, rather than just the ramification defect e_i-1.
For (3), off-boundary vanishing and positive length at every missing generic
point suffice, since Z is a union of complete divisors. For (4), apply finite
pushforward and residue-degree multiplication to the finite torsion quotient.

Finally this filtration exhausts the ACTUAL polynomial source:

    S = union_{n>=0} F_n.                          (EXH)

One inclusion was proved above. Conversely every s in S has no poles on X
and only finitely many finite pole orders at the E_i. Since each e_i>0,
choose n with v_i(s)>=-alpha_i-n e_i simultaneously. The height-one
intersection characterization on normal Y then puts s in F_n.

The reflexive hull cannot be omitted from this exhaustion proof. A finite
fractional module may have codimension-two deficiencies invisible to its
DVR localizations; for instance (t,z) subset C[t,z] has reflexive hull C[t,z]
but does not contain 1. No claim that union M_n=S without an additional
argument is made here.

## 5. Exact identification of the finite part of E

For the SAME centre c, the E-locally-finite part of S is precisely R:

    {s in S : dim_C span(E^j s : j>=0)<infinity}=R.  (LF)

This strengthens the formulation, not the force, of the previously reviewed
conditional Euler consumer. Fix any retained preimage z of c. The invertible
Jacobian gives an isomorphism of completed local rings

    S_hat_z = C[[U,V]], U=P-c1, V=Q-c2,
    E=U partial_U+V partial_V.

If a nonzero polynomial a(T) in C[T] annihilates s under E, a Taylor
coefficient s_ij can be nonzero only if a(i+j)=0. There are finitely many
such nonnegative integers, and finitely many monomials of each total degree.
Thus the completed series is a polynomial H(U,V). Injectivity into the
completion yields s=H(P-c1,Q-c2) in S. The converse is immediate from target
polynomial degree. No infinite spectral projection or algebraic flow is used.

In particular finite E-orbits of BOTH x and y would give polynomial g1,g2
with g1(P,Q)=x, g2(P,Q)=y. The other two inverse identities follow separately:
substituting these equalities into P,Q gives the desired target identities
after composition with (P,Q), and C[r,s] -> S is injective by algebraic
independence of P,Q. No separate descent step is then required.

But neither (FIL), (EXH), nor (LF) proves that those two orbits are finite.
They are compatible with (PG) at every hypothetical missing prime.

## 6. Audit of the attempted universal closure

The attempted global argument was:

    finite source-normalizer modules + polynomial lifted symmetries
    -> a stable finite stage
    -> no missing boundary
    -> inverse.

The first arrow is NOT proved. In fact (LOC) says that every finite stage
is strictly enlarged at each missing prime. Noetherianity of A does not
force this chain to stabilize: the ambient S has not been proved a finite
A-module. Even A[t^(-1)] has the strictly increasing finite fractional
lattices t^(-n)A. Applying the ascending-chain condition here would assume
the required conclusion.

Nor does a finite-dimensional semisimple Lie algebra of polynomial,
divergence-free fields automatically act locally finitely. An explicit
whole-plane control is

    e=partial_x,
    h=-2x partial_x+2y partial_y,
    f=-x^2 partial_x+2xy partial_y.

They satisfy [h,e]=2e, [h,f]=-2f, [e,f]=h and all have divergence zero,
yet f^n(x)=(-1)^n n! x^(n+1). This refutes that weaker integration
argument, NOT the stronger actual-Keller-source hypothesis. Its Hamiltonians
are y,-2xy,-x^2y; this is not the quadratic moment map of two polynomial
Keller coordinates. No inverse statement is drawn from this control.

The exact missing input is an INDEPENDENT whole-source reason for bounded
E-orbits (or finite-stage stabilization), not another finite module, local
normal form, or polynomiality of the lifted fields. An all-q,N statement
with that premise assumed would still be only a conditional theorem.

## 7. The B0 terminal argument does not need another descent tree

A separate logical correction to the earlier conversational summary is useful.
Accept, at their actual reviewed scopes, the minimum-counterexample literal
RNS entrance and the same-centre complete lower bound

    R_fin >= (s-1)(mu-1)>0.

Suppose one proved R_fin<=0 for EVERY such minimum RNS source, with all
factors, finite marks, residue degrees and singular corrections retained at
that same centre. Any counterexample has a minimum total degree; apply the
entrance and the two inequalities to that minimum and obtain a contradiction.
There is no subsequent need to construct a degree-lowering transformation or
prove its termination. Those are alternative ways of obtaining a contradiction,
not extra requirements after this complete universal contradiction exists.

This does NOT promote RNS_SCOPE_ASSEMBLY. The required universal upper
inequality is missing. The statement is conditional on the genuine complete
source scope, not on an upper inequality proved only for a selected profile.
It does not re-review or strengthen the upstream RNS entrance theorem.

## 8. Result and remaining mathematical work

The all-source output is the explicit single-centre pole-growth law and the
reflexive filtration with exact repeated missing-sheet cycle and exhaustion.
It covers every q,N and every missing prime because it does not invoke that
classification. It neither bounds the number of stages nor contradicts their
existence. The conditional finite-part/inverse mechanism was already present
in the repository; it is NOT announced as a new solution.

**No new global vanishing or sign obstruction was obtained in this pass.**
The remaining proof must supply that independent upper constraint, or a
substantively different all-source contradiction. No graph status, queue state,
review verdict, counterexample probability, or proof-completion claim is changed.
