# q=3 full P,Q coupling — source-level face repair

19 September 2026. **AUTHOR-PROOF / CONDITIONAL; fresh Luna
review required.** Companion checker:
check_q3_full_coupling_face.py. This note is frozen at main
c6fe97d9bfccad4f99d0d52d00af15e44bb7f253. It does not edit PLAN.md or
docs/proof-graph.yaml.

## Frontier packet

The source/mate adapter blocker in notes 24/25 and 71/72 asks whether a legal
q=3 RNS/Keller source reaches the packet-13 face and retained-prefix image.
The P-only prefix control and the finite native shadows do not answer this.
Here the full coupling J(P,Q)=1 is used at the first weighted source row.

The exact implication proved below is:

    r=2, (u,v)=(2,3), gcd(2,s)=1, J(P,Q)=1,
    literal source/mate rectangles whose displayed faces are leading
    (wt_T(P)>=-8, wt_T(Q)>=-4s), q_s=beta!=0, and a finite nonzero
    root alpha in C* of the leading P-face
      => P-face = z^(-4)(z-alpha)^2 with alpha != 0,
         Q-face = beta*z^(-2s)(z-alpha)^s.

Thus, once the intended passport supplies the leading-face hypotheses and a
finite nonzero face root, the maximal-span square face and its Q coupling are
not independent assumptions. Literal rectangles alone do not supply the
leading-face inequalities; lower-weight monomials are a separate source
bridge obligation. The monomial alternative is the exact remaining degree-drop
stratum if that face-root premise is not supplied. This result does not prove
the direct m=1 residual, constant prefix, or retained lower-band coefficient
image.

## 1. Literal q=3 source faces

Use the primitive toric chart

    x=T*Z,  y=T^(-2)*Z^(-1).

Assume first that the displayed faces are leading, namely
`wt_T(P)>=-8` and `wt_T(Q)>=-4s`; this is an additional source/passport
hypothesis, not a consequence of the rectangles. For the smallest source
rectangle [0,4] x [0,6], the terms of P at T-weight -8 are exactly

    (i,j)=(0,4),(2,5),(4,6),

so, after scaling the northeast P corner to one,

    C_P(Z)=p0*Z^(-4)+p1*Z^(-3)+Z^(-2).              (1)

For a mate in [0,2s] x [0,3s], the terms at weight -4s are

    (i,j)=(2k,2s+k),  0<=k<=s,

and therefore

    C_Q(Z)=sum_(k=0)^s q_k Z^(-2s+k),  q_s=beta != 0. (2)

Under that leading-face hypothesis, all omitted source terms have strictly
larger T-weight. Consequently

    P=T^(-8)(C_P+O(T)),
    Q=T^(-4s)(C_Q+O(T)).                              (3)

This is a statement about the literal P and Q supports after the explicit
leading-face restriction, not a P-only finite shadow.

## 2. The leading full-Jacobian equation

The chart determinant is

    det(partial(x,y)/partial(T,Z))=T^(-2) Z^(-1).

Differentiating (3) gives

    J_(T,Z)(P,Q)
      =4*T^(-4s-9)*
        (s*C_P'(Z)*C_Q(Z)-2*C_P(Z)*C_Q'(Z))
        + higher T-weight,

and hence

    J_(x,y)(P,Q)
      =4*T^(-4s-7)*Z*
        (s*C_P' C_Q-2*C_P C_Q') + higher T-weight.  (4)

Since J_(x,y)(P,Q)=1 has no negative T powers and the displayed faces are
leading, the coefficient in
parentheses must vanish identically:

    s*C_P' C_Q - 2*C_P C_Q' = 0.                     (5)

This is the first exact source-level use of both P and Q. It is insensitive
to all higher-weight source bands, but it is forced by the full Keller
equation once no lower-weight terms are present.

In the Laurent UFD C[Z,Z^(-1)], (5) integrates to

    C_P^s = kappa*C_Q^2,  kappa in C*.               (6)

Because gcd(2,s)=1, unique factorization gives a Laurent polynomial C and
nonzero constants alpha_0,beta_0 such that

    C_P=alpha_0*C^2,  C_Q=beta_0*C^s.                (7)

The units Z^n are included in this factorization; no division by an
unproved coefficient or genericity assumption is used.

## 3. Exact r=2 face dichotomy and packet-13 branch

The top coefficient in (1) fixes the largest Laurent exponent of C_P to
-2. If p0 is nonzero, its smallest exponent is -4, so the span of C_P is
two. Equation (7) makes that span even and forces C to have span one.
After absorbing a scalar into C, its two terms give

    C_P(Z)=Z^(-4)(Z-alpha)^2,                         (8)

with

    p0=alpha^2,  p1=-2*alpha.                         (9)

The corresponding top-normalized Q face is forced by (7) and q_s=beta:

    C_Q(Z)=beta*Z^(-2s)(Z-alpha)^s.                   (10)

If p0=0 but p1 is nonzero, C_P has span one, impossible for a square in
(7). Thus p0=0 forces p1=0 and the only remaining branch is

    C_P=Z^(-2),  C_Q=beta*Z^(-s).                     (11)

The branch (11) has no finite nonzero face root. Therefore any legal source
whose q=3 passport genuinely includes a finite nonzero toric face root lies
on (8)-(10), and the maximal-span square face is derived from full P,Q
coupling rather than assumed independently.

For s=3 this classification is visible without invoking the UFD argument.
Write

    C_Q=q0*Z^(-6)+q1*Z^(-5)+q2*Z^(-4)+beta*Z^(-3).

The four coefficients of (5), from powers Z^(-7) through Z^(-10), are

    -3*beta*p1+2*q2,
    -6*beta*p0-p1*q2+4*q1,
    -4*p0*q2+p1*q1+6*q0,
    -2*p0*q1+3*p1*q0.                                (12)

The first three solve for q2,q1,q0, and the last reduces exactly to

    -3*beta*(p0-p1^2/4)^2=0.                          (13)

Putting alpha=-p1/2 gives (8)-(10), including the alpha=0 monomial branch.
The companion checker replays (4), (12), and (13) symbolically.

## 4. What this repairs, and what remains open

The legal diagonal/source-target normalization reviewed in note 20 now has
a conditional source-level trigger: if the intended RNS passport supplies the
leading-face hypotheses and a nonzero finite face root, (8) gives the required
maximal-span square face, and note 20 sends alpha to one while preserving
J=1 and the nonzero corners.

This does not establish that every phrase “q=3, ell=0, r=2” includes such a
face root. If it does not, (11) is an exact omitted branch that must be
excluded by a separate source argument. It also does not force the direct
m=1 residual scalar lambda to be nonzero, remove the common prefix
Z=h(T)+T^4 W, or prove membership in the full retained-prefix family of
notes 58-60. Those data enter lower weighted rows and the finite terminal
equations; (4) cannot see them.

Accordingly the source bridge is repaired only conditionally at its first face
component:

    finite nonzero face root + full J(P,Q)=1
      => packet-13 maximal-span coupled face.

The surviving conditional suffix remains the reviewed packet-13 polar budget,
subject to the direct-row, prefix, submersion, and global-properness
hypotheses. No Keller counterexample or JC2 conclusion follows.

## Replays and frozen inputs

Run:

    python3 research/r30-general-polar-rules/check_q3_full_coupling_face.py

The checker is a finite exact replay of the leading determinant, the s=3
coefficient elimination, the alpha=0 monomial stratum, and the general
power-family identity. It does not certify the universal UFD argument or the
passport's finite-root premise.

The existing source/mate blocker remains unchanged. At this base its cited
bytes include

    744971810fac3e6754f6165d9354b0248021f0ec947e58d460760d25140da55c  71-q3-source-mate-adapter-blocker.md
    1f37fe498ec5f1400f0158b5c02930849d085fcea6fbcffbbc2252a7694f60b1  72-q3-source-mate-adapter-blocker-luna-review.md
    1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4  ../r24-common-prefix/13-q3-smallest-source-polar-budget.md

**Candidate verdict:** exact leading-face coupling lemma with an explicit
monomial degree-drop branch; proving the leading-face hypotheses from the
literal RNS source, then the direct residual/prefix/native-image adapter,
remains OPEN.
Fresh independent Luna Max review is required before promotion.
