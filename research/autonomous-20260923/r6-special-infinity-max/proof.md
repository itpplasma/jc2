# Special infinity of type (4,6): the entire I=1 multibranch cell is excluded

- CLAIM: an actual plane Keller source cannot have complete irreducible nonproper divisor C with birational polynomial normalization of degrees (4,6), special infinity, intrinsic finite multiplicity excess I=1, and a multibranch point.
- STATUS: AUTHOR-PROOF; fresh independent review required. No authoritative status is changed.
- BASE: `602882fdcca26424199ba4f2d0246aef7f6ff7c0`; exact input hashes and worktree patch digest are in `pin.json`.
- NEW STEP: a birational special-infinity (4,6) polynomial curve has no finite cusp of type (2,N) with odd N>=9. This is a universal algebraic bound, not a degree-bounded experiment.
- ORIGINAL CARRIER: F=(P,Q):X=A2_C -> T=A2_C, R=C[P,Q] inside S=C[x,y], Y the normalization of T in Frac(S), and the actual X subset Y. Lowercase p,q parametrize C; they are not P,Q.
- CONSUMER: the reviewed I=1 source entrance forces mu=2e and cusp (2,2e-1); the new bound gives e<=4, mu<=8, exactly inside the reviewed (4,6) end-cover exclusion.
- TWO-DIMENSIONAL INPUT: plane-branch multiplicity two, the original-plane source Euler identity, and the marked source S3. The C3 control has none of this plane-curve/3-manifold interface.
- FIRST FALSIFIER: a birational degree-(4,6) pair with 2*p4*q5=3*p3*q6 and a cusp (2,9). The proof excludes it; exact controls show that removing either the infinity relation or birationality admits the relevant high-contact behaviour.
- NON-CLAIMS: no full R6, no I>=2, no other degree type, no row 8c theorem, no unrestricted JC2. In particular the deepest two-bad-point cell is unaffected.

## 1. Exact algebraic lemma and infinity relation

Let p(t),q(t) in C[t] have degrees 4 and 6, and suppose C(p,q)=C(t).
Write p_i,q_i for their coefficients in the displayed parameter. Then special
infinity in the R6 sense is exactly

    2 p_4 q_5 = 3 p_3 q_6.                              (1)

Indeed choose u=q(t)^(-1/6) near infinity and put lambda=q_6^(-1/6).
Inverting the first two terms gives

    t=lambda/u-q_5/(6q_6)+O(u),
    u^4 p(t)=p_4 lambda^4
      +lambda^3(p_3-2p_4 q_5/(3q_6))u+O(u^2).

The generic first odd separating exponent is j=1; special infinity is
its vanishing. Birationality ensures that some odd exponent eventually
occurs. This is the literal end frame used by CAP-SI, not a different
curve obtained by deformation. Under t=alpha*s+beta, alpha!=0, the left
side of (1) minus its right side is multiplied by alpha^9. Thus moving
a finite cusp to t=0 preserves (1). Scaling outputs and adding a multiple
of p to q also preserve its vanishing. Appendix A checks all possible
special end levels directly, without importing positivity of a cable index.

**Lemma.** Under these hypotheses C has no finite branch of type (2,N)
with odd N>=9.

Move its normalization point to t=0 and subtract the target constants.
For a branch of type (2,N), any output x of order two is a formal square
coordinate after an invertible local reparametrization. Consequently the
other output y satisfies y=H(x)+O(t^N), H in C[[x]]. This follows by
separating the even and odd terms in the square parameter; the first odd
term has order N. Only this necessary condition, with N>=9, is used.

If ord_0(p)=2, rescale p and subtract a multiple of p from q to write

    p=t^2+A t^3+B t^4,  B!=0,
    q=c_3 t^3+c_4 t^4+c_5 t^5+c_6 t^6,  c_6!=0.

The relation q=H(p) mod t^9 has H=h_2 p^2+h_3 p^3+h_4 p^4
to the required order. The coefficients at t^3,t^4,t^5,t^6,t^7 give

    c_3=0,  c_4=h_2,  c_5=2A h_2,
    c_6=(A^2+2B)h_2+h_3,
    0=2AB h_2+3A h_3.                                  (2)

The t^8 coefficient is absorbed by h_4 and imposes no restriction.
If A!=0, the last equation gives h_3=-2B h_2/3. Equation (1) and
c_5=2A h_2 give c_6=4B h_2/3. Comparing this with the middle equation
of (2) gives A^2 h_2=0, hence c_6=0, a contradiction.
If A=0, (2) gives c_3=c_5=0; both p and q lie in C[t^2], contradicting
C(p,q)=C(t).

If ord_0(p)=3, then ord_0(q)=2. The necessary relation p=H(q) mod t^9
cannot hold: its coefficient of q must vanish to remove t^2, after which
H(q) has order at least four, whereas p has order three.
If ord_0(p)=4, rescale p=t^4 and q=t^2+A t^3+B t^4+C t^5+D t^6.
Equation (1) gives C=0. In p=H(q) mod t^9 the coefficient of q is zero
and that of q^2 is one; the t^5 coefficient then gives A=0. Again both
outputs are even. These exhaust ord_0(p)>=2 because deg p=4. QED.

## 2. Actual-source entrance, with arbitrary finite contacts

The unchanged reviewed `01-source-extension.md` sections 1--3 and
`review-luna-full-8037da93/review.md` sections 1--2 supply the following
entrance for every complete irreducible A1-normalized C, with no infinity
or coprime-degree hypothesis. In the original source notation,

    c=e-J=sum f_j>=1,  mu-1=e+I J-L,  L>=0,
    n_y=mu-b_y e-Delta_y,  Delta_y>=0.                    (3)

For I=1, (3) gives mu<=2e. Three-branch points are impossible. The
unique multiplicity-two branch cannot meet another branch: equality
would force L=0 and J=e-1, while its local defect would be e-1>0.
Thus any multibranch point has two smooth branches. Its defect is zero,
so its nonnegative source count forces

    mu=2e,  J=e-1,  c=1,  L=0,  e>=2.                   (4)

The reviewed source extension identifies the same Y as smooth, the unique
missing prime M as A1, its residue degree as one, and the sole cusp as
(2,2e-1). This is SP1 and SP3. The proof and review explicitly allow
arbitrary contact between the other smooth branches; neither uses an
infinity knot. The review's rejection of the old *full cap composition*
does not reject these separately passed sections. The missing cap input
is supplied below by the later reviewed CAP-SI, at its own exact scope.

## 3. Matching the reviewed consumer

Apply the lemma to the actual normalization p,q of C and its cusp from
(4). It gives 2e-1<=7, hence

    (mu,e) is one of (4,2), (6,3), (8,4).                (5)

| Required input | Supplied here or by unchanged reviewed input |
|---|---|
| Actual finite normalization/open original plane, complete support, all retained markings | C/201--202, C/126; hypotheses of (3) |
| Smooth Y, sole missing M=A1, residue one, normal index e>=2 | (4) and the reviewed source extension |
| Literal marked corner, cap slope, source S3, labelled actual cable | CAP-SI sections 1--3 and its Opus scoped pass; m'=2, (r,s)=(2,3), gcd(2,j)=1 |
| Positive two-pair end in the census | Appendix A: cable C_(2,a)(T(2,3)), a in {3,5,7,9} |
| Actual transitive end action | End inclusion onto the full complement, as reconstructed in the cap source proof; connected original cover |
| Bounded range | (5), contained in mu<=6 with every 2<=e<mu, or mu=7,8 with e<=4 |

The scoped pass for `C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION`
excludes every source-consistent cover at every (4,6) level in this range.
Its review rejects Proposition 6.1's universal solid-torus argument but
explicitly preserves the bounded exclusions. Only that preserved theorem
is used. In fact the sole H1=0 (4,6) census survivor has (mu,e)=(7,4),
which is already incompatible with (4); no universal JSJ framing formula
or row 8c producer is required. This contradicts the actual source and
proves the claim.

## 4. Controls and scope

`check.py` derives an independent divided-difference resultant obstruction
and verifies exact rational controls, including a sharp special-infinity
cusp (2,7), a generic-infinity cusp (2,9), and a nonbirational even pair.
The reviewed nine-sheet end action has type (12,16), e=2, mu=9 and no
finite source ledger; it does not satisfy (4). The noncentral A8 cable
control has residue degree two and likewise fails this I=1 source entrance.
The C3 control fails at (3) and the source S3/cap interface; C*xC has
source Euler characteristic zero; Briancon has no Keller mate. No
dimension-free inversion conclusion is drawn. Exact dependency scope,
provenance and oracle interpretation are in `appendix.md` and `pin.json`.
