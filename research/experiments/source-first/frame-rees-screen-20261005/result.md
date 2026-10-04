# The proposed frame/Rees shortcut stops before a new lane

2026-10-05. AUTHOR ARGUMENT; independent mathematical review NOT RUN.
Read base: e910a70421ffdf5b0b92beb0a92b134647008c9d, itpplasma/jc2.
No JC2 solution or historical-priority claim. This packet screens the preceding
chat's proposed raw-frame direction and the actual reservoir idea UFC-G1-006.
It does not promote mathematical acceptance or refute all filtered approaches.

## 0. The first tested implication and disposition

The proposed mechanism was that retaining both commuting polynomial derivations,
their exact slice identities, and a source filtration should produce a nonzero
commutator symbol or impossible torsion at a boundary degeneration. The reservoir's
UFC-G1-006 explicitly asks for the first nonzero commutator symbol after cancellation
and lists identically vanishing symbols as its falsifier.

The exact Rees commutator is zero BEFORE specialization, so every coefficient of
that commutator is zero. Rank loss of the initial frame does not repair this:
Sections 3--4 give genuine polynomial automorphisms with arbitrary initial-frame
rank loss and arbitrarily thick torsion in the FRAME COKERNEL, on a torsion-free
Rees algebra. The two kinds of torsion must not be conflated.

Disposition: stop the automatic commutator/torsion inference now. The construction
of the associated graded objects alone supplies no new contradiction. A marked
missing-divisor argument using additional equations is NOT refuted. This packet
provides no theorem excluding all actual polynomial Keller sources of degree >1.

## 1. A commuting polynomial frame is exactly a Keller pair in dual notation

Let S=C[x,y] and

    D=a partial_x+b partial_y,     E=c partial_x+d partial_y,
    a,b,c,d in S,                 Delta=ad-bc in C*.

Assume [D,E]=0. Define the dual polynomial forms

    alpha=(d dx-c dy)/Delta,      beta=(-b dx+a dy)/Delta.       (1)

They satisfy alpha(D)=beta(E)=1 and alpha(E)=beta(D)=0.
For any one-form alpha,

    d alpha(D,E)=D(alpha(E))-E(alpha(D))-alpha([D,E]).

Hence d alpha(D,E)=d beta(D,E)=0. Since D,E are a basis of Der_C(S),
both forms are closed. This is already the integrability condition for their
coefficients; it is not an additional independent hypothesis to impose.

Polynomial closed forms on the literal affine plane are polynomial exact.
An explicit primitive for A(x,y) dx+B(x,y) dy, when A_y=B_x, is

    H(x,y)=integral_0^x A(u,y) du + integral_0^y B(0,v) dv.      (2)

Integration here means polynomial antiderivatives over C. Differentiation gives
H_x=A and H_y=B; no analytic or formal inverse is used. Apply (2) to (1) to
obtain P,Q in S with dP=alpha and dQ=beta. Then

    D(P)=1, D(Q)=0, E(P)=0, E(Q)=1,
    dP wedge dQ=(1/Delta) dx wedge dy.                         (3)

Thus J(P,Q)=1/Delta is a nonzero constant.

Conversely, a polynomial Keller pair with Jacobian kappa gives the polynomial
frame

    D=(Q_y partial_x-Q_x partial_y)/kappa,
    E=(-P_y partial_x+P_x partial_y)/kappa.                     (4)

Its determinant is 1/kappa. The commutator kills P and Q. An arbitrary source
derivation killing P,Q has zero coefficients, since their Jacobian matrix is
invertible over S. Therefore [D,E]=0, with no appeal to inverse coordinates.
Equations (1)--(4) prove the converse exactly; P,Q are determined up to constants.

As a second check, for a constant-determinant frame direct differentiation gives

    [D,E]=(div E)D-(div D)E.                                   (5)

Consequently commutation is equivalent to both divergences being zero at this
scope. The closedness of (1), the Hamiltonian description, and the slice identities
are linked by the same equations. They cannot be counted as new independent
source restrictions after the frame is already known.

### No common differential ideal is also automatic

Let I be a nonzero ideal of S stable under D and E. Inverting the coefficient
matrix over S expresses partial_x and partial_y as S-linear combinations of D,E,
so I is stable under both ordinary partial derivatives. Choose a nonzero element
of I of minimum total degree. Any nonzero derivative would lower that degree.
In characteristic zero both derivatives vanish only for a constant. Hence I=S.
In particular there is no nonconstant common Darboux polynomial. This conclusion
uses the unimodular frame alone and does not require commutation.

### What this does NOT prove

Constructing P,Q does not show S=C[P,Q]. For a Keller pair, if D,E were both locally
nilpotent, one could successively apply the elementary slice decomposition
S=(ker D)[P] and ker D=C[Q], the latter by restricting E and using that the common
kernel of D,E is C. This would prove S=C[P,Q]. Conversely an inverse makes D,E
ordinary partial derivatives in polynomial coordinates, hence locally nilpotent.
Thus demanding local nilpotence of every such frame is an equivalent inverse
problem, not additional information. No local nilpotence producer is proved here.

For precision, the slice decomposition follows by subtracting the highest Taylor
term in P: if D^r f is the last nonzero derivative, subtract (D^r f)P^r/r! and
induct. For E on ker D the slice is Q and the same argument applies. Once S=R,
writing x=g1(P,Q), y=g2(P,Q) gives two inverse identities; injectivity of
C[u,v] -> S gives P(g1,g2)=u and Q(g1,g2)=v. This is conditional, not a constructed
unrestricted inverse. The explicit examples below do have all four identities.

## 2. Exact Rees commutation cannot create its own nonzero symbol

Let (F_i S)_(i in Z) be any increasing, exhaustive, multiplicative filtration,
with 1 in F_0 S. Suppose D and E have finite filtration shifts r and s:

    D(F_i S) subset F_(i+r) S,
    E(F_i S) subset F_(i+s) S.                                  (6)

These are assumptions about the chosen filtration, not automatic assertions of
finite generation for an arbitrary valuation algebra. Set

    Rcal = direct_sum_i (F_i S) h^i subset S[h,h^-1],
    Dtilde=h^r D,       Etilde=h^s E,       D(h)=E(h)=0.          (7)

By (6), both are derivations of Rcal; negative shifts cause no exception.
Because h is central and killed by both derivations,

    [Dtilde,Etilde]=h^(r+s)[D,E]=0.                             (8)

Since S[h,h^-1] is a domain, Rcal has no h-torsion. Every h-adic coefficient of
(8) and every induced commutator on Rcal/h Rcal is zero. A 'first nonzero symbol'
of this exact commutator cannot be produced merely by carrying the expansion to
higher order. Commutation can still impose equations on a proposed coefficient
ANSATZ, and those equations could be inconsistent with some further source
condition. This statement does not declare that type of contradiction impossible.

It also does not say that every module over Rcal is h-torsion-free. Even a frame
cokernel can have h-torsion, as the next exact source control shows. The ring,
its modules, and their special fibers must be kept separate.

## 3. Arbitrarily delayed frame recovery on genuine polynomial automorphisms

For every integer m>=2, take the ORIGINAL source pair

    P=x+y^m,            Q=y,
    g1(u,v)=u-v^m,      g2(u,v)=v.                             (9)

Substitution gives g1(P,Q)=x, g2(P,Q)=y and P(g1,g2)=u, Q(g1,g2)=v.
The source Jacobian is exactly one. Its dual frame is

    D=partial_x,
    E=partial_y-m y^(m-1) partial_x.                           (10)

The frame is polynomial, commuting, complete and locally nilpotent. Both
coordinates P,Q are polynomial slices, and the original source has constant
units and no common proper nonzero differential ideal.

Use the ordinary total-degree filtration F_i S={f:deg f<=i}, F_i=0 for i<0.
Its Rees ring is the polynomial ring

    Rcal=C[h,X,Y],       X=h x, Y=h y.

This identification follows by writing h^i x^a y^b as
h^(i-a-b) X^a Y^b. The shifts in (6) can be taken as r=-1 and s=m-2.
The exact Rees fields are

    Dtilde=partial_X,
    Etilde=-m Y^(m-1) partial_X+h^(m-1) partial_Y.                (11)

In particular they commute on the WHOLE Rees ring and

    Dtilde wedge Etilde=h^(m-1) partial_X wedge partial_Y.       (12)

At h=0 both fields lie in the same rank-one direction. At every h!=0 they are
a basis. The matrix of (11) relative to partial_X,partial_Y is

    M=[[1,-m Y^(m-1)],[0,h^(m-1)]].                             (13)

A determinant-one polynomial column operation turns it into diag(1,h^(m-1)),
so its cokernel is exactly

    coker(M:Rcal^2 -> Rcal^2) = Rcal/(h^(m-1)).                                 (14)

There is arbitrarily thick parameter torsion in this cokernel, while the Rees
ring itself is a polynomial domain. None of this is incompatible with a genuine
polynomial Keller automorphism or exact source integrability.

For every prescribed finite jet order N, choose m>N+1. Modulo h^(N+1), the
h^(m-1) partial_Y term vanishes. Thus any fixed jet sees the same rank-one
collapse, although the full frame at h=1 is everywhere invertible. This is an
unbounded-degree control, NOT a refutation of a bound depending on the actual m.

### Where specialization loses the slice condition

Homogenized polynomial primitives are

    P_h=h^(m-1)X+Y^m,           Q_h=Y.

They satisfy

    Dtilde(P_h)=h^(m-1), Etilde(P_h)=0,
    Dtilde(Q_h)=0,       Etilde(Q_h)=h^(m-1).                    (15)

The right side is no longer a unit at h=0. On h!=0, the true dual forms of (11)
are d(P_h)/h^(m-1) and dY/h^(m-1), where differentials are RELATIVE to h, so
both have a parameter denominator. Specializing as though these were a regular
exact coframe silently inserts the missing unit condition.

Saturating the frame module by powers of h recovers partial_Y, because
Etilde+mY^(m-1)Dtilde=h^(m-1)partial_Y. Division by h^(m-1) is legal only after
localization (or in the explicitly saturated module), not in the original
unsaturated image. Normality or torsion-freeness of the algebra does not license
that division for a submodule.

## 4. Relevant controls and the exact source-transfer boundary

The triangular family (9) is sufficient to refute the proposed universal claim
'rank loss or frame-cokernel torsion in a Rees degeneration contradicts a Keller
source'. More complicated automorphisms are unnecessary for that falsifier; the
checker also tests two-shear automorphisms and both inverse compositions.

A constant-determinant matrix without commutation is not enough for Section 1.
For D=partial_x and E=x partial_x+partial_y, Delta=1 but [D,E]=partial_x. Its dual
alpha=dx-x dy is not closed. The checker includes this deliberate missing-input
control, rather than silently applying the reconstruction to every SL2 matrix.

On the punctured source C[z,z^-1,w], the pair

    p=z^e,          q=w/(e z^(e-1)),           e>=2

has Jacobian one and an exact commuting dual frame. It is generically e-to-one
onto p!=0. Its frame and q are not polynomial on the whole affine plane. Thus it
cannot refute a genuine C[x,y] theorem; it demonstrates why the carrier matters.
No higher-dimensional claim is used to close the two-dimensional problem.

The total-degree valuation/filtration of Section 3 is NOT a marked omitted prime
of the finite normalization. In fact (9) has no such prime, and P,Q have poles
at ordinary source infinity. Accordingly this packet does NOT refute the full
UFC-G1-006 hypothesis involving an actual positive-gap missing prime. It executes
and rejects that card's specific automatic commutator-symbol test and the broader
unmarked cokernel-torsion shortcut. A new coefficient contradiction retaining
finite target values and the original polynomial source could still be useful.

## 5. Provenance, review and remaining mathematical task

Original card: research/jobs/UFC/astra-idea-bank-20260926/worker-1/ideas.jsonl,
UFC-G1-006, at the read base. The two-frame/pole idea was already present there;
it was not a new direction discovered in the preceding chat. Nearby searches
also located W16_REFILL mixed-derivative symbols and the old joint-LND packet.
Those are leads, not premises used without review.

External duplicate screen: A. P. Petravchuk, arXiv:0911.2073 (2009), published as
'On pairs of commuting derivations of the polynomial ring in one or two
variables', Linear Algebra and its Applications 433 (2010), 574--579,
DOI 10.1016/j.laa.2010.03.030. The primary arXiv and publisher ABSTRACTS were read;
the full paper was not used as a premise. Their stated classification already
reaches the Keller-pair alternative rather than proving coordinate generation.
Section 1 supplies its own elementary proof at the more restrictive frame scope.
The Rees construction and polynomial Poincare lemma are elementary background,
not claimed discoveries. No global novelty claim is made for (11)--(14).

The new repository delta is the executed falsifier at its precise scope, the
explicit frame-cokernel calculation, and the correction of a proposed new
mandatory direction. The checkpoint is a completed screen, not a new proof lane.
Exact code checks polynomial identities; it does not independently certify the
universal statements. No independent reviewer, formal kernel or repository-wide
CI ran for this packet, and no mathematical acceptance status is changed.

First unsupported bridge: obtain a NEW constraint imposed by an actual marked
missing prime together with the literal source that is not already a consequence
or a repackaging of (3), (6), or exact commutation. Neither a torsion-free Rees
algebra nor local nilpotence assumed as an extra hypothesis provides it. This
packet does not produce that constraint, S=R, or either unrestricted inverse.
The current automatic continuation stops here rather than acquiring another
layer of scaffolding. Reopening requires a specific new relation with a genuine
source adapter, not simply the words 'retain the full frame'.
