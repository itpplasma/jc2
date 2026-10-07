# Equal opposite source valuations cannot mark a Keller missing prime

2026-10-07. AUTHOR CANDIDATE; independent reconstruction required.
This removes one mixed-sign profile, with no inverse or priority claim.

## Source, first gap and before/after

Keep the literal source S=C[X,Y], polynomial outputs P,Q, the SAME
J(P,Q)=kappa!=0, R=C[P,Q], and the full normalization A of R in C(X,Y).
Let E be an actual missing affine height-one prime of Spec A, with normalized
valuation and ramification e>=1. The source volume has order e-1>=0.

The candidate conclusion in EVERY genuine polynomial source frame is

    v_E(X)=-M<0  implies v_E(Y)!=M.                     (T)

BEFORE: the reviewed source descent ends in v(X)<0<v(Y), with no general
classification of the zero-cost tower. AFTER: the exact opposite-value case
v(X)+v(Y)=0 is excluded. The strict unequal-value cases remain open.
No optimized frames at different primes are combined.

FIRST UNPROVED IMPLICATION: the rational forced cofactor row is valid at
weight sum ZERO, and its pole removal survives without dividing by that sum.
The row's right side now has one fewer zero at a binomial factor. Section 3
checks that comparison explicitly and produces a polynomial identity with
an impossible simple pole. No positive-weight classification is imported.

Only regularity of both outputs at E and the same polynomial Jacobian are
used. Neither residue is assumed nonconstant. Chau's parameter theorem,
nonproper-component degrees, source-degree minimality and e>1 are unnecessary.

Nearest failures: the mixed cofactor space in weighted-pole-descent section 7;
the recent positive-sum extension does not cover a zero sum. Here a separate
pole-order test replaces its scalar cofactor correction. A singular-boundary
rational differential equation is not subjected to a regular finite-jet bound.

Cheapest hostile host: an explicit non-Keller degree-four field extension
below has a genuine unramified balanced missing prime on the full normalizer,
with both outputs varying on a nonlinear cubic image. It fails exactly the
constant global Jacobian. A balanced valuation alone is also compatible with
a genuine automorphism when an output is polar rather than regular.

## 1. Leading residue and all output-weight cases

Suppose v(X)=-M, v(Y)=M, M>=1. Locally write X=a t^-M+..., Y=b t^M+...
with a,b nonzero residue functions. The first possible volume term has order
-1 and coefficient a b times a nonzero constant multiple of d log(ab).
Since the actual source-volume order is e-1>=0, this coefficient vanishes.
Thus ab=c0 in C*, or equivalently the residue of Z=XY is a nonzero constant.

Use primitive weights (1,-1), and subtract the global constant monomial from
each output. This target translation preserves the source, R, A, E and J.
An output of top weight zero then has a nonconstant top polynomial in Z.
Write r=wt(P), t0=wt(Q), integers which can initially have either sign.

Their polynomial bracket has weight at most r+t0, so r+t0<0 is impossible.
If r=t0=0, the tops are polynomials in Z and their bracket vanishes. Every
remaining bracket has negative weight, so it cannot give kappa.

If r+t0=0 with r=N>0 and t0=-N (swap outputs if needed), their tops have
forms X^N f(Z), Y^N g(Z), f,g nonzero polynomials. Their weight-zero bracket
would have to be the entire constant Jacobian and equals

    N Z^(N-1) [N f g+Z(fg)'].                           (1)

For N>=2 this vanishes at the source origin, a contradiction. For N=1,
(1)=kappa implies (Z f g)'=kappa, hence fg=kappa and f,g constants.
Then P_top is a nonzero multiple of X, whose leading evaluation cannot
cancel; it forces v(P)=-M<0, contrary to P in A. Thus r+t0=0 is impossible.

If r+t0>0, the leading bracket vanishes. Weighted Euler gives

    r P_top dQ_top=t0 Q_top dP_top.

A zero weight would force that top constant, contrary to the translation.
Opposite weights are impossible by irreducible-factor valuations: a positive
multiple of a nonnegative factor multiplicity cannot equal a negative one.
Thus BOTH r,t0 are positive. Their primitive common top is

    P_top=c1 h^b0, Q_top=c2 h^d0, b0,d0>=1, D=wt(h)>0.

Regularity of both outputs at E forces cancellation of their positive-weight
tops. Homogeneous evaluation has kernel Z-c0, so this binomial divides h.
Write h=X^uY^v phi(Z), phi(0)!=0, phi nonconstant. Now D=u-v>0.

## 2. Actual polynomial Euler field and the zero-sum forced row

On the actual polynomial source construct the Euler field with
alpha=b0, beta=2d0, lambda=alpha+beta:

    E_X=(alpha P Q_Y-beta Q P_Y)/kappa,
    E_Y=(-alpha P Q_X+beta Q P_X)/kappa.

It has div E=lambda, E(P)=alpha P, E(Q)=beta Q. Polynomial integration gives
E=H_K+lambda X partial_X. Its weighted top is a nonzero scalar times
h^s, s=b0+d0, since alpha d0-beta b0!=0. Absorb that scalar into h.

Use C(X,Y)=C(Z,X) and degree completion C(Z)((X^-1)). For a rational
homogeneous kernel term F of weight N, weighted Euler gives
dF/F=(N/D) dh/h. Primitive gcd-one factor multiplicities force D|N and
F=constant*h^(N/D). Expand the exact formal root K^(1/s). Subtract its
kernel powers from P down to the first forced weight b0 D-sD. There are
only finitely many integer rows above it because sD>0. Its forcing equation
is H_K P=(alpha-lambda X partial_X)P; the root powers are exact H_K first
integrals. The forced row gives a rational weight-zero U, with poles only
on h, satisfying

    s H_h(U)=alpha h-lambda b0 Xh_X.                    (2)

Unlike the positive-sum argument, no division by the sum of coordinate
weights or scalar correction by XY occurs. The completion derives a rational
identity; it does not replace the actual polynomial source.

## 3. Pole removal and the impossible residue

For an irreducible homogeneous factor f of h, H_f on its generic smooth
locus is a nonzero multiple gamma of X partial_X-Y partial_Y. This applies
to X,Y, and the weight-zero binomials Z-c, c!=0.
If h=f^l h1 and U=f^-m U1 has a pole m>0, the first bracket has f-order
l-m-1 and coefficient

    gamma h1 U1*(l*0+mD),

nonzero because m,D>0. The right side of (2) has f-order at least l-1:
Xh_X can lower a binomial factor's multiplicity only once, and does not lower
an axis factor. Since l-m-1<=l-2, a pole is impossible. There were no poles
outside h; therefore U is a polynomial of weight zero, U in C[Z].

Direct differentiation now gives

    H_h(U)/h=-D U'(Z), Xh_X/h=u+Z phi'(Z)/phi(Z).

Dividing (2) by h yields

    -sD U'=alpha-lambda b0 u-lambda b0 Z phi'/phi.        (3)

The left is a polynomial in Z. At any nonzero root c of phi of multiplicity
l, the right has a simple pole with nonzero residue -lambda b0 c l.
This contradiction proves (T), including unramified e=1.

## 4. Exact complete-normalizer non-Keller control

Set G=X+X^2Y, P=G^2, Q=G^3+Y. The intermediate full normalizer is

    A=C[G,Y,w]/(w^2+w-GY), w=XY.

It is smooth: its gradient is (-Y,-G,2w+1); simultaneous vanishing would
force G=Y=0,w=-1/2, which does not satisfy the equation. Hence A is normal.
It is finite over C[P,Q]: G satisfies G^2=P, Y=Q-G^3, and w is integral.
Its fraction field is C(X,Y), X=w/Y. Thus it is the FULL normalization
of C[P,Q], not merely an intermediate selected surface.

The field degree is four: C(G,Y) over C(P,Q) has degree two, and the
quadratic w^2+w-GY is irreducible over C(G,Y), with nonsquare discriminant
1+4GY. The image of the literal source is A minus {Y=0,w=-1}; over Y!=0
X=w/Y is its inverse, while the retained line Y=0,w=0 has G=X.

At the actual missing E={Y=0,w=-1}, v(Y)=1, v(X)=-1. Both outputs vary,
with residues (G^2,G^3); their image is the cubic Q^2=P^3. Its generic
field degree is one since G=Q/P there. The transverse target equation is

    Q^2-P^3=Y(2G^3+Y),

so the normal ramification is e=1. All primes are present in A; the other
line is retained. The source-Jacobian identity is instead

    J(P,Q)=2G(1+2XY),

a nonconstant polynomial, although it is a generic residue unit on E.
The weighted primitive top is h=X(1+Z), with output exponents two and three;
(3) would demand a pole-free derivative equal to a rational function with a
nonzero simple pole at Z=-1. The full SAME constant Jacobian is the exact
missing hypothesis. A local unit cannot replace it.

Genuine automorphism controls keep J=1 and both inverse compositions; at the
raw balanced valuation X=t^-1,Y=z t, at least one output remains polar.
Consequently that valuation cannot be an affine prime of their target full
normalization. The actual-prime adapter, not the numerical values alone,
is essential.

The algebraic row comes from the project's reviewed Euler/cofactor mechanism,
with a new zero-sum completion and pole comparison. Rational derivative
residues are used at their elementary exact scope. The OpenAI rational-system
ingredient's regular finite-jet hypothesis is deliberately not assumed at
this singular boundary. Equal opposite values are removed; unequal mixed
values, global polynomiality and the complete JC2 proof remain unresolved.
