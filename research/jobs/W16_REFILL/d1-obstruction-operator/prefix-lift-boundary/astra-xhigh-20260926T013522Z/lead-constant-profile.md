# Constant-leading profile exclusion from the bounded Euler operator

AUTHOR-LEVEL corollary, pending independent review. Base
8d79d4c75b1371c08145689836c485408e20c8ab. Assumes the theorem in
lead-euler-residue.md: N!=0 and deg N<=deg a+1.

Under that packet's source hypotheses, r constant makes a a nonzero constant.
The full membership bounds give deg b<=3 and c=-b_3. Hence

    N=-a^2 b_3+a b(b'-H),       H=h+k.

The necessary degree bound is deg N<=1. If b_3!=0, the leading term of N
is 3a*b_3^2*s^5, impossible. Thus b_3=0 and c=0. If b_2!=0, the leading
term is 2a*b_2^2*s^3, also impossible. Therefore b=b_1*s+b_0 and

    E=(a*t+b_1*s+b_0)*d/ds+(H-b_1)*t*d/dt.              (1)

We prove (1) has no required pair of eigenpolynomials E(P)=hP,E(Q)=kQ
with J(P,Q)!=0 and t-degrees dh,dk for d>=1, coprime h,k>=2.

If b_1 is neither 0 nor H, (1) has the unique fixed point
(s,t)=(-b_0/b_1,0). Its spectrum must be {h,k}. In particular it is
linearizable by an invertible affine change to E=h*x*d/dx+k*y*d/dy.
Assume h<k for notation. A monomial x^i y^j has weight ih+jk. Weight h
allows only x. Weight k allows only y, since h does not divide k.
Therefore P,Q are scalar multiples of x,y, respectively (or swapped if
the eigen-coordinate names are swapped). Both have t-degree at most one,
contrary to dh,dk>=2. No nonlinear cancellation is omitted: distinct
monomials form the eigenbasis of this diagonal derivation.

If b_1=0, use x=s-a*t/H. Then E=b_0*d/dx+H*t*d/dt. Expand a supposed
weight-h polynomial as sum f_j(x)t^j. Each coefficient must satisfy

    b_0*f_j'+(jH-h)*f_j=0.

Since 0<h<H, jH-h is nonzero for every integer j>=0. Comparing highest
polynomial degrees forces f_j=0, whether or not b_0=0. Thus P cannot
exist. This argument covers the zero-curve case b_0=0 as well.

If b_1=H, put x=s+a*t/H+b_0/H. Then E=H*x*d/dx and t is invariant.
All nonzero polynomial eigenvalues are nonnegative integer multiples of H,
again excluding h. These cases exhaust b_1.

Consequently the constant-r delta-one profile has no full Keller pair in
the selected literal intersection. The conclusion uses the full chart
membership through the operator bounds and the full nonzero Jacobian
through the fixed-point residue theorem. It does not exclude every square
profile, any q_chart>1 case, or the unrestricted conjecture.
