# Unbounded separated-potential obstruction

Status: AUTHOR-PROOF; independent review pending. This is another infinite family, not the full mixed problem.

## Theorem S

For n>=2, s>=0, a in C^*, and arbitrary g in C[q], h in C[w], the element

    F=a q^s r+g(q)+h(w)

has no polynomial Poisson mate in B_n. No degree bound is imposed on g,h or G. Together with M, this handles two different nonhomogeneous mixed families; neither contains the other in full.

## Proof

Scale a to one. If s>=n, Theorem W applies to the nonnegative weights. Suppose s<n and set k=n-s>0. If g is constant, F has only nonpositive weights and W applies. If deg h<=1, Theorem M applies. We may therefore assume that g is nonconstant and deg h>=2.

On q!=0, use F=q^{-k} w(w-1)+g(q)+h(w). Its critical-point equations, with Z=2w-1, are

    Z^2=A(q),
    Z+q^k H(Z)=0,                                (S1)

where

    A(q)=1+(4/k)q^(k+1)g'(q),
    H(Z)=h'((Z+1)/2).

Write H(Z)=E(Z^2)+Z O(Z^2), with E,O polynomials. The exact quadratic norm of the second equation modulo the first is

    R(q)=q^(2k) E(A(q))^2-A(q)(1+q^k O(A(q)))^2.  (S2)

Put d=deg A=k+deg g>0 and m=deg H=deg h-1>=1. The polynomial E(A)^2-A O(A)^2 has degree m*d and leading coefficient (-1)^m times the square of the leading coefficient of H, times the leading coefficient of A to power m. Thus the first term in the expanded norm,

    q^(2k)[E(A)^2-A O(A)^2],

has degree 2k+m*d. The other terms, -2q^k A O(A) and -A, have strictly smaller degree: at most k+ceil(m/2)*d and d, respectively. Therefore R is nonconstant. Moreover R(0)=-1.

Choose any complex root q0 of R. It is nonzero. The norm vanishes exactly when Z+q0^k H(Z) has a common root with Z^2-A(q0); this follows either from the two linear factors over C or from the determinant of multiplication in the rank-two algebra, including A(q0)=0. Hence (S1) has a solution (q0,Z0). Take w0=(Z0+1)/2 and r0=w0(w0-1)/q0^n. This is an actual point of S_n where both q,w partial derivatives of F vanish. All Hamiltonian brackets {F,G} vanish there. A mate with bracket one is impossible. QED.

## Scope and safeguards

The assumptions g nonconstant and deg h>=2 are used ONLY in the critical-point branch. They must not be dropped from the norm degree argument. For example r+g(q)+linear h(w) can be a Poisson shear of r and have no critical points; such cases are excluded by W/M, not by asserting a critical point exists.

The polynomial R has nonzero constant term and a proved nonzero highest coefficient in its stated branch; no genericity assumption on intermediate coefficients is used. Repeated roots and the special stratum A(q0)=0 are included. The proof does not assume that the first coordinate is equivariant.

This family can have arbitrarily high r-degree after normal-form reduction of h(w). It nevertheless does not include arbitrary A(q,r)+wB(q,r), and supplies no original-counterexample coverage theorem.
