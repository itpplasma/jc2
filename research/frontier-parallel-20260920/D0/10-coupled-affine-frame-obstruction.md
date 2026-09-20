# D0-10: construct both coordinates together, then the determinant obstructs them

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, D0 frontier continuation.
Novelty: NOVELTY-UNRESOLVED. No claim of historical priority.
No polynomial Keller counterexample or unrestricted JC2 proof.

Pre-write main: cd5f900c897b6cef6f141f30bc6d51fce6ee6e7f.
The preceding live head was 7c9784348d2e6022389932e4713b7ac8166f42dd.
The changed AGENTS.md and workflow/model-routing instructions were read;
no cheap-model consultation, referee request, or CAS certification is used.
The last comparison adds only B0/08 and C0/E-continuation/01, neither used
here. All writes remain in the assigned D0 directory.

## Contract and material change

Instead of fixing F and repairing its mate or its leading coefficient,
construct BOTH coordinates with arbitrary polynomial profiles along the
boundary line L={u=q=0}. Work in

    R_n=C[u,q,r]/(q^n-u-u^2r), n>=2,
    {u,q}=u^2, {u,r}=n q^(n-1), {q,r}=1+2ur.

Try the full transverse-affine family

    F=f(r)+u a(r)+q b(r),
    G=g(r)+u c(r)+q d(r),                              (1)

with SIX completely arbitrary polynomials f,g,a,b,c,d in C[r]. There is
NO bound on their degrees, coefficients or number of boundary monomials.
Both first coordinates may have nonconstant top r-coefficients and lie
outside the monic and moderate-multiplicity families of D0/07--08.

THEOREM AF. No pair (1) has {F,G}=kappa for any kappa in C*.

This is an all-profile theorem for the explicitly stated JOINT family. It
does not claim that F in (1) has no unrestricted mate outside (1). Terms
such as uq, u^2, or (when n>=3) q^2 are not in this transverse-affine
ansatz. No arbitrary-source reduction to (1) is assumed.

Input: only the literal R_n relation and bracket, and its original-plane
chain rule for the final interpretation. The algebraic obstruction is
independent of every prior no-rational-mate theorem.

## 1. Full coefficient identity, before any specialization

Scale G by 1/kappa, an invertible constant target change preserving (1),
so the desired bracket is one. Let prime denote d/dr and define

    K=a d-b c,
    A=a g'-c f',       B=a c'-c a',
    C=a d'-c b',       D=b g'-d f',
    E=b c'-d a',       H=b d'-d b'.                    (2)

These are polynomials in r, not independent variables. In particular

    K'=C-E.                                          (3)

Apply the ambient biderivation

    u^2 partial_u wedge partial_q
      +n q^(n-1) partial_u wedge partial_r
      +(1+2ur) partial_q wedge partial_r,

then reduce q^n=u+u^2r. The complete answer is

    {F,G} = D
      +u[nC+E+2rD]
      +u^2[K+nrC+2rE]
      +n q^(n-1)[A+uB]
      +q(1+2ur)H.                                    (4)

No term from (1) has been discarded. The normal form over C[u,r] in powers
1,q,...,q^(n-1) is unique. Hence its even part gives the necessary identities

    D=1,
    nC+E=-2r,
    K+r(nC+2E)=0.                                    (5)

For n>=3 the q and q^(n-1) terms are distinct, giving A=B=H=0. For n=2
they are the SAME q coefficient and instead give

    2A+H=0,  B+rH=0.                                 (6)

This n=2 collision of residue classes is retained, not treated as generic.

## 2. The determinant is forced exactly, at arbitrary profile degrees

Use (3) to eliminate E from (5). Then

    C=(K'-2r)/(n+1),
    n r K'-(n+1)K=-2(n+2)r^2.                         (7)

For a polynomial K=sum k_j r^j, the coefficient on the left is
(nj-n-1)k_j. None of nj-n-1 vanishes for an integer j>=0 when n>=2.
Consequently (7) has the UNIQUE polynomial solution

    K=-[2(n+2)/(n-1)]r^2,
    C=-[6/(n-1)]r,
    E=[2(2n+1)/(n-1)]r.                               (8)

The divisions in (7)--(8) are only by the nonzero integers n-1 and n+1.
There is no division by r, a coefficient function, or a proposed pivot.

## 3. The unimodular frame gives the contradiction

Set column vectors

    v=(b,d),  z=(f',g'),  w=(a,c).

By D=1, det(v,z)=1. They form a basis of C[r]^2, with no zero or rank-drop
stratum omitted. Equations (2) give the exact decomposition

    w=A v-K z.                                       (9)

Let T=det(z,v') in C[r]. Taking determinants with v' yields

    C=A H-K T.                                       (10)

### n>=3

Here A=0. Formula (8) makes -KT divisible by r^2, while the same formula
requires C=-6r/(n-1), which is not divisible by r^2. This contradicts (10).

### n=2

Now (6) gives A=-H/2; do not set A or H to zero prematurely. Using
K=-8r^2 and C=-6r in (10) gives

    H^2-16r^2 T=12r.                                 (11)

At r=0, H(0)=0. Thus H is divisible by r, and the left side of (11) is
divisible by r^2 while the right side is not. This is again impossible.

For an exact finite algebraic certificate, put h_0=H(0), h_1=H'(0).
The constant and linear coefficients of (11) are

    h_0^2=0,  2h_0 h_1-12=0.

Their unit-ideal identity is literally

    1=[4h_1^2 h_0^2
       -(2h_0h_1+12)(2h_0h_1-12)]/144.                (12)

Equation (12) is provided as a written exact certificate, not as a claimed
CAS output. Its source adapter is the entire chain (1)--(11), which must
be audited independently before a replay can certify the joint family.
This proves AF for every n>=2.

## 4. A simple negative control, and why finite jets remain compatible

The native generator pair F=q, G=r has

    {q,r}=1+2ur,

not one. The correction G=r-ur^2, still inside (1), gives

    {q,r-ur^2}=1-3u^2r^2.

Thus one can remove the first u-row without removing the full defect.
The determinant theorem is about the complete polynomial identity, not
only its restriction to L or a first Taylor coefficient.

More strongly, for EVERY N>=1 the actual polynomial

    G_N=sum_(j=0)^(N-1) (-1)^j u^j r^(j+1)             (13)

satisfies

    {q,G_N}=1+(-1)^(N-1)(N+1)(ur)^N.                 (14)

Proof. The exact termwise identity is

    {q,u^j r^(j+1)}=(j+1)(ur)^j+(j+2)(ur)^(j+1).

Alternating summation telescopes to (14). The result is valid for every
n because the two used generator brackets do not depend on n.

These are polynomial pairs, with arbitrarily accurate finite jets and
nonconstant full brackets. They are NOT Keller counterexamples. Under the
native decoder P=q(phi_n)/n, Q=G_N(phi_n), their full original Jacobian is
exactly (14) after substitution. At the fixed collision points with
(u,q,r)=(1,1,0), even the Jacobian value is one; it is nevertheless not
constant everywhere. This is an exact control against checking the
Jacobian only at collision points or accepting arbitrary finite depth.

The formal u-adic sum of (13) is

    G_infty=r/(1+ur)=1/u-1/q^n,
    {q,G_infty}=1.                                    (15)

This is a rational mate, not a polynomial one. At the divisor
q=0, 1+ur=0, the coordinate u is a unit and r=-1/u, so the numerator in
r/(1+ur) is nonzero. The genuine pole remains. In the original plane it is
r/D^n, with D=1+x^n y; it has a pole of order n along D=0. Arbitrarily
many polynomial jets do not remove that divisor.

## 5. The rational limit cannot be replaced by another regular mate of q

In K_n=C(q,u), X_q=-u^2 partial_u at fixed q. Every rational solution of
{q,G}=1 is

    G=1/u+h(q),  h in C(q).                            (16)

If h has a pole at a nonzero value q=c, it introduces a pole on that fiber,
where u is nonzero and 1/u is regular. If h has a pole at q=0, it has a
pole on the component 1+ur=0, where 1/u is again regular. Thus regularity
on X_n forces h to be a polynomial. It then cannot cancel the pole of
1/u along L={u=q=0}. There is no regular mate of q on R_n.

The same argument excludes arbitrary NATIVE polynomial mates of q(phi_n)/n,
not only R_n mates. The original field is C(q,x), with y=(q-x)/x^(n+1),
and its derivation at fixed q is

    J(q/n,-)=-(x^(n+1)/n) partial_x.

Every rational native mate is x^(-n)+h(q). A pole of h at zero appears
along D=0, where x is nonzero; a pole at q=c!=0 likewise cannot cancel
against x^(-n). Hence h must be polynomial, leaving the pole at x=0.
The formal approximation (13) cannot terminate in a different polynomial
choice of this fixed mate. This is a fixed-coordinate control, not a
universal no-mate theorem for every F in (1).

## 6. Resulting construction boundary

The joint transverse-affine frame (1) is impossible at all boundary-profile
degrees. Its exact defect is (10) versus (8), with the n=2 square congruence
(11). This is stronger than an empty bounded search over coefficients of
f,g,a,b,c,d, but narrower than excluding arbitrary R_n pairs.

A changed construction must introduce a genuinely nonlinear transverse
term in at least one coordinate, while avoiding the already excluded
monic/moderate-multiplicity and scalar-affine families. Merely giving f,g
or the first transverse coefficients larger degrees cannot repair (11).
Equation (14) shows why adding further transverse terms is a real change
and why its finite-order success alone proves nothing about termination.

No red universal A0/B0/C0/E parent is removed. The sufficient R_n
counterexample constructor is narrowed by a joint-family obstruction.
Its complete nonlinearly transverse, nonbirational bracket-one problem
remains OPEN. No source-to-this-ansatz normal form is asserted.

## 7. Finite Luna obligations and execution record

1. Differentiate (1) using the literal generator brackets; independently
   reduce q^n and recover every coefficient of (4). Do not use a prewritten
   projected system as the only oracle.
2. Check K'=C-E, solve the polynomial ODE including every integer degree,
   and reconstruct the unimodular basis (9) from D=1.
3. Keep n=2 separate from n>=3. Verify (11),(12) by exact arithmetic and
   trace their premises back to the full original bracket.
4. Replay F=q,G=r and G=r-ur^2, then the general symbolic telescoping rule
   underlying (14), including N=1,2. Confirm their native collisions do
   not make their nonconstant Jacobians acceptable.
5. Check the rational limit's actual polar divisor and classify the field
   constants used in (16), both in K_n and in the original field C(q,x).
6. Preserve the JOINT scope: the theorem does not constrain an arbitrary
   mate outside the transverse-affine ansatz.

Executed: live GitHub reads/comparisons, reading revised agent/workflow
instructions, and the written polynomial identities and proofs. No CAS,
gate, Lean, or independent review was executed; (12) is an explicit author
certificate, not a fabricated replay. New results remain AUTHOR-PROOF.
