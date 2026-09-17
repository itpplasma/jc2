# R12-14 — actual B16 source, nonzero m0

Base: `4e547206fa4cb54efb3dbe521851959da1bd8575` (main fetched through the GitHub connector).
Branch: `worker/r12-14-b16-m0-nonzero-20260916`.
Date: 16 September 2026.
Status: OPEN. Working packet, not a proof or evidence promotion.

## TERMINAL CLAIM

For every integer d >= 5 and each paired retained leading datum (lambda,xi), prove that the complete corrected scalar source algebra localized at m=q(0) is zero. Retain

    b=xi^2, c=-3b, psi=(-3)^(2d-1)*xi^2,
    q=m+sum(q_i*y^i,i=2..d-1)+y^d,
    A=-m^2/4+b*y-3*b*y^2+sum(a_i*y^i,i=3..2d-1)+lambda*y^(2d),

and EVERY coefficient of

    E=6*(A-q^2/4+m*q/4-b*y/6)^2-4*y*A*A'
      -6*(m*q/4-b*y/6)^2+b*y*q^2-3*m*b*y^2*q-6*b^2*y^3.

The pairing is theta^2=d/3,

    lambda_+=1/(4*(2*theta+1)), xi_+=(d+theta)/(2*(2*d-1)),
    lambda_-=-1/(4*(2*theta-1)), xi_-=(d-theta)/(2*(2*d-1)).

Both pairs are retained. No arbitrary-source or m=0 theorem substitutes for this target.

## ESTABLISHED / READ PROVENANCE

Read AGENTS.md and PLAN.md at the base, the R9-07 actual-source dictionary, R10-10 notes 00 and 02--07,09,11,13, the R9-06 repaired pure-boundary-axis lemma, and the R9-08 c=0 connection identity.

The R10-10 packet has an all-strata triangular elimination whose pivots are m^2(n-3), finiteness over K[m], a scheme-theoretic weighted source slice, and a quartic source allocation retaining nilpotents. Its norm identities and differential discriminant square are consequences, not exclusions. The full c=-3b forcing is indispensable.

R12 note 02 adds two exact conclusions:

1. the apparent mixed weighted/projective `b=c=0`, `chi=infinity` escape is not an actual source stratum.  On the literal source slice `b=xi^2!=0`, `M=m` is affine and finite, `chi=M^(2d-1)/b^d`, and finiteness over `K[M]` puts every added compactification point over `M=infinity`.  The boundary is therefore CLOSED as a source issue;
2. on the full finite algebra `Tq=K[y]/(q)`, including nonreduced q, the q-root Riccati congruence implies the collision-safe trace identity

       2 Tr(A'/y) - 3 Tr(A/y^2) + 3 b^2 Tr(y/A) = 0.

   The proof uses only `q'(0)=0`, `q(0)=m!=0`, and `gcd(A,q)=1`; no discriminant or `q'` is inverted.

## CURRENT GAP — SINGLE AFFINE THEOREM

Prove that the complete finite source algebra of R10-10 note 03, equation (8), is zero for every integer d>=5 on both paired source branches.

Equivalently prove a uniform incompatibility between the complete differential cofactor equation and the marked affine source normalization.  There is no longer a separate boundary obligation.

The strongest independent structures currently available are:

- the exact triangular tail presentation;
- the forced source connection with denominator degree `2d` or `2d-1`;
- the scheme-theoretic quartic factorization `R=H*K`, `deg H=deg K=2d`, with exact complementary norms;
- the fixed-point residue identity and pulled-back discriminant formula;
- the q-factor Riccati congruence and its trace consequence in R12 note 02.

## FALSIFIERS / FORBIDDEN INFERENCES

Never discard repeated A/q/source roots, the A/G cancellation locus, rank drops, zero coefficients, or nilpotent strata. Do not differentiate an arbitrary class in K[y]/(q): differentiation means the derivative of the specified polynomial/rational representative before reduction. Do not use generic irreducibility, componentwise squares, norm multiplicativity, or a finite degree table as universal emptiness. Do not import the unforced c=0 denominator divisibilities into c=-3b.

The discriminant-parity route and a second A-side norm are known negative controls: the former squares tautologically from the full equation and the latter is only the quartic coordinate in disguise.

## CHECK / NEXT ATTACK

The next attack must consume the q-factor trace/differential information together with one of the global A-factor structures rather than derive another consequence on only one side.  Preferred targets are:

- convert the q-trace identity into residues and transfer the non-q poles to the explicit quartic A-factor;
- derive a literal H/K logarithmic-derivative identity from the full cofactor row and split the fixed-point residue sum;
- or obtain a uniform coefficient recurrence whose terminal row contradicts the paired leading data.

Exact computations are discovery/regression controls only.  Any all-d conclusion requires an explicit proof.  New results remain AUTHOR PROOF pending independent review; no full repository gate pass is claimed.
