# Expanded bilinear support: exact exclusions, not a degree bound

Status: AUTHOR-PROOF / EXACT-CHECKED over QQ; independent review pending. This is a separate enlarged support, not merely rerunning the 16-variable system.

For n=2,4,6 independently, both F and G range over

    span_C(1,q,r,qr,w,qw,rw,qrw,q^2).

There are 18 coefficient variables. Index the nonconstant monomials as m=(q,r,qr,w,qw,rw,qrw,q^2), and put c_ij=a_i b_j-a_j b_i. The exact complete normal-form bracket matrix has 28 wedge columns. Its shapes and affine dimensions are:

    n=2: 21 rows, 8 affine parameters;
    n=4: 23 rows, 6 affine parameters;
    n=6: 23 rows, 6 affine parameters.

All rows of both normal-form parts are retained. Linear solving followed by all Plucker equations gives the unit Groebner basis [1] in each case. A short certificate avoids reliance on that output alone.

The affine bracket-one equations still force, writing a=c23 and b=c45,

    c01=-1, c12=c13=c15=c16=0,
    c05=-a-(n+1)b/(n-1)+2(n+2)/(n-1),
    c14=-a-2b/(n-1)+6/(n-1),
    c36=-(n+3)b/(n-1).

Other coefficients and the extra q^2 modes may remain free. Nevertheless the same three Plucker equations as in 03 satisfy

    A=P0123=-a,
    B=P0136=(n+3)b/(n-1),
    C=P0145=-b+c05*c14.

With L=a+(n+3)b/(n-1)-2(n+5)/(n-1) and
M=2(n+1)b/((n-1)(n+3))-(n+5)/(n-1), the literal certificate is

    C+L*A-M*B=12(n+2)/(n-1)^2 != 0.

Thus there is no decomposable wedge solving the complete coefficient equations, over C as well as QQ. The new q^2 coefficients have not been set to zero. The exact affine solutions and Plucker systems are retained in results/expanded-n{2,4,6}-e1.json and reconstructed by scripts/expanded_bilinear.py.

This note claims only these three enlarged systems. The all-n theorem in 03 concerns its own smaller support. No result here excludes unrestricted mixed supports.
