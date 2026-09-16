# All powers: one arbitrary unsaturated row cannot escape

Status: AUTHOR-PROOF, independent review pending. This is an arbitrary-m theorem, not an extrapolation from squares or a fixed-degree search. It still does not cover several mutually interacting unsaturated rows or arbitrary source weights.

## Theorem BP

Let m>j>=1, let L in C[z] be nonconstant with L(0)!=0, and put S=yL(xy). For arbitrary M,C_1,...,C_(m-1) in C[z] and R in C[x,z], the polynomial

    P=S^m+y^j M(xy)+sum_(i=1)^(m-1) S^i C_i(xy)+R(x,xy)       (1)

has NO polynomial mate of nonzero constant Jacobian.

Thus all other negative rows may vary arbitrarily subject to their explicit divisibility by the corresponding power of L; the designated j-th row is completely unrestricted. Both m and the mate degree are unbounded. For m=2 this includes the complete square-face theorem of note 03.

## 1. Divisible case

Put T=zL, B=z^j M. If T^j divides B, the whole P is the pullback of a polynomial in u,v,z on uv=T(z). Its restriction on each missing E_alpha is monic in v of degree m. All restrictions are nonconstant, so the produced extension and normalized global dual of note 01 exclude a mate.

## 2. A nondivisible row produces a constant-unit branch

Otherwise choose a nonzero root alpha of T with

    ell=ord_alpha T, h=ord_alpha B<j*ell.

Such a root is nonzero because T is simple at zero and z^j divides B. Write T=(z-alpha)^ell U and B=(z-alpha)^h V, with U(alpha)V(alpha)!=0. Define

    delta=m-j, e=m*ell-h, n=m*ell*delta.

The exact original equation is

    F=x^m(P-p)=T^m+x^(m-j)B
          +sum_(i=1)^(m-1) x^(m-i)T^i C_i(z)+x^m(R-p).      (2)

Set x=tau^e and z=alpha+tau^delta Z. Every term in F is divisible by tau^n. The first two rows have exactly this order. Each other saturated negative row has excess order at least

    (m-i)e+delta*i*ell-n=(m-i)(j*ell-h)>0.                   (3)

The parameter/R row has excess m(j*ell-h)>0. Hence the initial polynomial is exactly

    Z^h*(U(alpha)^m Z^(m*ell-h)+V(alpha)).                   (4)

Every nonzero root Z0 is simple, with derivative

    e U(alpha)^m Z0^(m*ell-1)!=0.

It is a complex constant independent of p. Consequently the selected implicit solution Z(tau,p) belongs to C[p][[tau]], and converges for each fixed p. This is the same explicit source construction as note 03, not a genericity claim about a multi-row Newton polynomial.

## 3. Exact original differential order

Differentiating x^m(P-p)=F gives

    P_y=x^(1-m) F_z.

On the selected branch ord_tau F_z=n-delta, so

    ord_tau(dx/P_y)
      =m*e+delta-n-1
      =m*(j*ell-h)+(m-j)-1 >=2.                            (5)

The leading coefficient is nonzero by the derivative of (4). Thus dQ=-kappa dx/P_y is regular. The actual polynomial Q has a finite Laurent principal part on the branch, so it has none after using (5). Its constant term is a polynomial q0(p), because the recursion coefficients and original monomials are polynomial in p.

Since alpha!=0, the original y=(alpha+tau^delta Z)/tau^e diverges. For every p, convergent original escaping arcs therefore produce the entire closed graph (p,q0(p)) in the nonproper set of (P,Q). The exact no-affine-line-component theorem of Chau identified in note 03 contradicts a constant nonzero Jacobian. This proves BP.

## 4. Why this is a complete family result rather than assumed coverage

All M are exhausted by the divisibility alternative. No missing branch is required to have a simple root by hypothesis: the explicit two-row structure produces the binomial (4), and its simple root is proved. All polynomial coefficients C_i and R, all zero intermediate rows, every multiplicity ell and arbitrary mate degree remain allowed.

A general m>=3 face can have two or more unsaturated rows tied in its first Newton polynomial. That polynomial need not be the binomial (4); note 04's repeated cubic is an exact control. Nor is there a construction taking an arbitrary Keller component into (1) by a legal degree-decreasing source automorphism. Those are not conclusions of BP.

## 5. Executed exact evidence

scripts/check_all_power_face.py passed 7564 exact assertions, Python 3.13.5 / SymPy 1.14.0. Its symbolic-index arithmetic covers 1200 tuples, and 21 literal polynomial blowups independently check the original P_y identity and the full initial polynomial. The additional saturated-row gaps are checked without dropping them. The all-index proof is (2)-(5), not the finite counts.

Executed script SHA256: f83de5cdb1cae3ae0dd7008a729675d476f25b05ccc8008a3722563fdeb11e0a.
