# Complete first bilinear support: empty for every n>=2

Status: AUTHOR-PROOF with exact characteristic-zero checks at n=2,4,6; independent review pending. Scope is the displayed support, not arbitrary B_n.

## Support and exact system

Both F and G range independently over

    span_C(1,q,r,qr,w,qw,rw,qrw).

This reconstructs the requested 16-variable / 19-coefficient-equation system for n=2,4,6. Both normal-form components of {F,G}-1 are retained. The two constant coefficients are free and do not affect brackets.

Let m=(q,r,qr,w,qw,rw,qrw), with indices 0,...,6. Write c_ij=a_i b_j-a_j b_i. The coefficient equations for sum c_ij {m_i,m_j}=1 are linear in the 21 c_ij. A single bracket additionally requires every Plucker relation

    P_ijkl=c_ij c_kl-c_ik c_jl+c_il c_jk=0.

No sum-of-brackets solution is accepted as a decomposable solution.

## Exact affine solution of the coefficient equations

For n>=3, every solution is the following two-parameter family; all unlisted c_ij vanish:

    c01=-1,
    c05=-a-(n+1)b/(n-1)+2(n+2)/(n-1),
    c14=-a-2b/(n-1)+6/(n-1),
    c23=a,
    c36=-(n+3)b/(n-1),
    c45=b.

For n=2 the same formula holds, with one additional parameter s and

    c06=c24=s.

For n>=3 the rows split into distinct q-exponent groups 0,1,n-1,n,n+1; their symbolic elimination has precisely the displayed solution. The n=2 overlap produces exactly the extra parameter s. Direct substitution verifies all rows. The executable certificate also reconstructs the whole matrix and its affine solution at n=2,4,6, not merely this forward substitution.

## Three Plucker equations already contradict the system

In both cases,

    P0123=-a,
    P0136=(n+3)b/(n-1),
    P0145=-b+c05*c14.

Consequently decomposability forces a=b=0, but then

    P0145=12(n+2)/(n-1)^2 != 0.

The extra n=2 parameter does not enter these three equations. Thus every complex coefficient tuple in the full displayed support is excluded, including zero/rank-drop strata. This is not a modular argument.

For an explicit polynomial unit certificate in the reduced affine parameters set

    A=P0123, B=P0136, C=P0145,
    L=a+(n+3)b/(n-1)-2(n+5)/(n-1),
    M=2(n+1)b/((n-1)(n+3))-(n+5)/(n-1).

Then the literal identity is

    C+L*A-M*B = 12(n+2)/(n-1)^2.

Dividing by the displayed nonzero rational constant gives 1. Denominators n-1 and n+3 are never zero for the admitted integers. The affine parametrization is obtained solely by rational linear elimination of the original coefficient equations, so no nonzero coefficient assumption on F or G is introduced.

## Executed discovery evidence

SymPy 1.14.0 over QQ, fresh process:

    n=2: 19x21 bracket matrix, rank 18, augmented rank 18;
         3 affine parameters; Plucker Groebner basis [1].
    n=4: 19x21 matrix, rank 19, augmented rank 19;
         2 parameters; Plucker Groebner basis [1].
    n=6: 19x21 matrix, rank 19, augmented rank 19;
         2 parameters; Plucker Groebner basis [1].

The short identity above, rather than trust in a Groebner-basis output alone, is the final certificate. Higher q/r supports remain a separate problem. See scripts and results for exact replay.
