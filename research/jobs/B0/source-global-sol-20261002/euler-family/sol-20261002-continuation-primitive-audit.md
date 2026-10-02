# Independent audit: invariant meromorphic germs and actual pencil primitivity

2 October 2026. ACCEPT the stated invariant-field and composition claims,
with the exact convergent meromorphic carrier. Stronger accepted suffix:
the global rational invariant field is C(I), and C(I) is relatively
algebraically closed in C(x,y). No inverse or global action is assumed.

## Frozen independent inputs

Observed HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full tracked `git diff --binary HEAD` SHA-256, including staged changes:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty). The argument below was independently reconstructed before
reading any other worker's candidate or review.

Input SHA-256 hashes, recorded before this candidate was written:

* `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
* Untracked own preceding `sol-20261002-whole-multiple-fibers.md`:
  `e56eaab133272ce3d52b139c4b4cd9f3998669159735e0ca08d8ac31764dbb39`.
* Untracked own preceding `sol-20261002-all-positive-falsifier.md`:
  `7cac8dabefec7742b7331cb5d8185a0c077ab3cd349545f90784737878bc2a35`.

The preceding notes supply the question and its old unresolved adapter,
not premises of the proof. The source-transfer contract was reread.

## 1. Exact source and local carrier

Let P,Q in S=C[x,y] satisfy J(P,Q)=kappa!=0. Choose a retained point
a over a regular target center and translate that target center to zero.
Let positive coprime integers 1<r<s and define

    E=rP D_P+sQ D_Q,
    I=Q^r/P^s.

The analytic inverse function theorem supplies actual convergent source
coordinates u=P,v=Q at a. In them, exactly, without linearization or an
asymptotic replacement,

    E=r u partial_u+s v partial_v,
    I=T=v^r/u^s.

The meromorphic germ carrier is M=Frac(C{u,v}). Rational functions in
L=C(x,y) inject into M. Their denominators may vanish at a; cancellation
and poles are allowed in M. A germ identity between rational functions
is a global field identity, since a nonzero polynomial cannot vanish
identically on the source neighborhood.

## 2. Independent invariant-germ proof

Claim: ker(E:M->M)=C(T).

Take a nonzero invariant h=f/g with f,g nonzero coprime convergent
germs. The regular local convergent ring C{u,v} is a UFD. From

    (E f)g=f(E g)

Euclid's lemma gives f dividing E f and g dividing E g in that ring.
Therefore there is ONE holomorphic common cofactor a(u,v) with

    E f=a f, E g=a g.

This includes unit numerators or denominators; no nonunit is divided out
inside the holomorphic ring without the stated divisibility.

Put a0=a(0,0). There is a convergent K with zero constant term satisfying

    E K=a-a0.

Indeed if a-a0=sum_(i+j>0) a_ij u^i v^j, set
K=sum a_ij u^i v^j/(ri+sj). The denominators satisfy
ri+sj>=min(r,s)(i+j)>0. The coefficients are bounded by a fixed
multiple of those of a; absolute convergence on any smaller polydisc
follows. This establishes convergence, not merely a formal solution.

Multiplying BOTH f and g by the same convergent unit exp(-K) gives

    f1=exp(-K)f, g1=exp(-K)g,
    E f1=a0 f1, E g1=a0 g1,
    h=f1/g1.

Coefficient comparison shows every nonzero monomial of f1 or g1 has
weight ri+sj=a0. Thus a0 is a nonnegative integer and both functions
are finite weighted-homogeneous polynomials: positivity bounds i+j.
For two monomials of this SAME weight,

    r(i-i')+s(j-j')=0

and coprimality gives i-i'=s k, j-j'=-r k for some integer k. Choose
one monomial from g1 as reference. Every monomial of either polynomial
divided by that reference is a power T^(-k). Consequently f1/g1 is a
rational function of T. This proves the difficult inclusion; the reverse
inclusion follows from E(T)=0.

No analytic essential singularity, multivalued germ, or iterated Laurent
completion is included in this field claim.

## 3. Global invariant field and connected-generic-field adapter

For any J in L with E(J)=0, Section 2 gives its germ as psi(T) with
psi in C(T). Since the LITERAL actual I has germ T, injectivity gives

    J=psi(I) in L.

Conversely all rational functions of I are invariant. Hence

    ker(E:L->L)=C(I).                                  (GI)

This is stronger than ruling out one supplied decomposition I=phi(J).
Let z in L be algebraic over C(I). Differentiate its separable minimal
polynomial using E. The coefficients are killed by E, and the polynomial
derivative is nonzero at z in characteristic zero, so E(z)=0. By (GI),
z belongs to C(I). Thus C(I) is relatively algebraically closed in L.

For this finitely generated characteristic-zero extension, this is the
regular-extension criterion: L is linearly disjoint from an algebraic
closure of C(I), so the geometric generic fiber is integral. Applied to
the actual rational pencil on C2 minus its finite base set, it gives
geometrically connected generic fibers. No completeness, properness,
polynomial inverse, or preselected Stein coordinate enters this adapter.
It gives no assertion that EVERY special member is irreducible or
connected after puncturing; special fibers keep their complete factors.

## 4. Supplied decomposition and exact target markings

If I=phi(J) with phi a nonconstant rational function and J a rational
primitive first integral, differentiation gives

    0=E(I)=phi'(J)E(J).

Characteristic zero and nonconstant J make phi'(J)!=0, so E(J)=0.
Locally J=psi(T), and I=T gives the rational-function identity

    T=phi(psi(T)).

Degrees of nonconstant rational maps P1->P1 multiply. Hence
deg(phi)=deg(psi)=1. Both are Möbius transformations. Equivalently this
also follows directly from (GI).

A Möbius map need not FIX 0 or infinity. The valid marked adapter is:
choose I itself as the primitive target coordinate. If another J is
retained, the original 0/infinity fibers correspond exactly to
J=phi^-1(0), J=phi^-1(infinity). Möbius changes have ramification index
one and preserve every component multiplicity under that correspondence.
This supplies the previously missing primitive replacement without
moving the original markings by an unrecorded target change.

## 5. Exact controls and deliberately mutated premises

Positive control: P=x,Q=y, r=2,s=3. The invariant tau=y^2/x^3 satisfies
the proof, and every meromorphic invariant germ is rational in tau.
The earlier composite H=tau^2(tau-1) is NOT the literal I; its apparent
nonprimitivity does not contradict the audited source claim.

Coprimality mutation: E=2u partial_u+4v partial_v has invariant
T=v^2/u^4=(v/u^2)^2. The germ v/u^2 is not rational in T. Thus the
lattice step and the composition conclusion fail exactly when gcd>1.

Positivity mutation: E=u partial_u-v partial_v has the holomorphic
invariant exp(uv), not rational in uv. Positive weights are essential
to finite eigenspaces and to the absence of nonconstant regular invariants.

Carrier mutation: the iterated formal series exp(v^r/u^s) is invariant
in C((u))[[v]] but is not a meromorphic germ at the origin. Its essential
singularity along u=0 places it outside Frac(C{u,v}). An argument using
that larger carrier would not certify this theorem.

## Verdict and surviving gap

ACCEPT (GI), actual I primitivity, and the connected-geometric-generic
field adapter with the displayed source quantifiers. The former
Stein-factorization adapter is closed for this exact actual centered
Keller pencil. No claim is made for arbitrary abstract H or uncontracted
positive-node fields.

Repeated INDIVIDUAL components still need not make whole multiple
members. The actual two aligned special members P^s and Q^r now retain
their original markings in a primitive pencil; extra special members,
all boundary places, and finite-parameter escape remain to be controlled.
This audit does not produce B0's full-support marked sign or an inverse.
