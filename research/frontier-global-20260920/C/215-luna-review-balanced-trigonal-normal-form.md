# Independent audit: balanced trigonal normal form

21 September 2026. Scratch review only; no repository or Git state changed.

## Verdict and frozen scope

**VERDICT: PASS, for the stated normal-form and real-corridor theorem.**

Frozen candidate:

    /home/ert/proj/jc2-scratch.WuqWEE/codex-balanced-trigonal-normal-form.md
    SHA-256 4ca6e5c25f3a243cb3bca9bfe6e9400cd346ccf208354a2817e75ebd8bf39fc8

I reviewed the normalization/birationality argument, the fixed-
`p` analytic (A_{2k}) implication, repeated polynomial division by
`p'`, target-coordinate legality, the integral-difference formula, and all
real sign assertions. The residual-node ODE and corridor source adapter are
outside scope.

## Normalization and the fixed first coordinate

For (A=\mathbb C[p_0,q_0]\subset\mathbb C[t]), the element (t) is
integral over (A) because it satisfies the monic equation obtained by
dividing `p_0(X)-p_0(t)` by the leading coefficient of `p_0`; its
coefficients lie in (C[p_0(t)]). Thus (\mathbb C[t]) is finite over (A).
The field degree
of (\mathbb C(t)/\operatorname{Frac}(A)) divides both

    [C(t):C(p_0)] = 3,       [C(t):C(q_0)] = 3k+1.

Their gcd is one, so the parametrization is birational and (\mathbb A^1)
is the normalization of the image. A unibranch singular point has zero
normalization differential, hence its unique parameter is a zero of `p_0'`.
The two distinct points therefore give the two distinct, simple roots of
the quadratic derivative. An affine parameter change sends them to `0,1`;
scaling/translating the first target coordinate then gives

    p=t^3/3-t^2/2,       p'=t(t-1).

All these operations are invertible affine changes, and preserve the stated
degrees. No injectivity stronger than birationality is being used.

## Local (A_{2k}) lemma and repeated division

At either `c=0,1`, `p-p(c)` has exact order two. Choose a local analytic
coordinate `w` with `p-p(c)=w^2`. For an (A_{2k}) unibranch plane branch,
the least odd valuation of any complementary local coordinate is
`2k+1`: after subtracting its even part, an earlier odd term `w^m` would
give the one-Puiseux-pair branch (A_{m-1}), not (A_{2k}). Equivalently,

    q(w)=E(w^2)+w^(2k+1)U(w^2),  U(0) != 0.

This is the precise fixed-`p` justification for the packet's “transverse
multiplicity-two projection” shorthand; it does not require `q` itself to
be a standard local coordinate before the even part is removed.

With `D=f'/p'=(1/(2w))d/dw`, parity is preserved and each application
lowers the first odd exponent by two. For `j<k`, `D^j q` has no linear
term in either local coordinate, so its derivative vanishes at `0` and
`1`. Inductively, once `D^j q` is polynomial, its derivative is divisible
by the squarefree polynomial `p'=t(t-1)`, and `D^(j+1)q` is polynomial.
This proves polynomiality through `j=k`; at `j=k` the first odd exponent is
one, and no further division is needed.

The degree sequence is exact:

    deg(D^j q)=3k+1-3j,

because the leading derivative is nonzero and division is by a quadratic.
Thus `D^kq=at+b` with `a != 0`. The recursively defined `F_j` obey
`D F_j=F_(j-1)`, and `F_k` has degree `3k+1` with nonzero leading
coefficient. Hence `D^k(q-aF_k)=b`. Integrating successively with respect
to `p` gives

    q=aF_k+A(p),       deg A <= k.

At each step this follows from `D H(p)=H'(p)` and the fact that a rational
function with zero derivative is constant; no unproved kernel assertion is
needed. The triangular map
`(u,v) -> (u,(v-A(u))/a)` is a polynomial automorphism with inverse
`(u,v) -> (u,av+A(u))`, so the canonical normal form is legal. Since
`deg A(p)<=3k`, it cannot cancel the degree `3k+1` term.

## Integral identity and signs

For `p(a)=p(b)=u`, repeated integration by parts using
`F_j'=p'F_(j-1)` and the vanishing endpoint factors `p-u` gives exactly

    F_k(b)-F_k(a)=(-1)^k/k! * integral_a^b (p(t)-u)^k dt.

For `-1/6<u<0`, the roots satisfy
`t_-<0<t_m<1<t_+`, and
`p-u` is positive on `(t_-,t_m)` and negative on `(t_m,t_+)`. Therefore

    sign(F_k(t_m)-F_k(t_-))=(-1)^k,
    sign(F_k(t_+)-F_k(t_m))=+1.

The middle value is never equal to either outer value. Every `t` in `(0,1)`
is the middle root for `u=p(t)`, so the claimed open real corridor follows.
For even `k` the three values are ordered left-to-right; for odd `k` the
middle value is below both outer values, with no unsupported outer/outer
claim.

At `u=0`, the distinct roots are `0` and `3/2`, and `p<0` on `(0,3/2)`;
the integral is nonzero. At `u=-1/6`, the distinct roots are `-1/2` and
`1`, and `p+1/6>0` on `(-1/2,1)`; again the integral is nonzero. The double
root at each endpoint introduces no additional normalization preimage.

## Scope boundary

No unsupported bridge remains in the reviewed scope. The result is only a
normal form for the balanced two-(A_{2k})-cusp family and its canonical
real corridor. It does not classify asymmetric cusp orders, nontrigonal or
reducible families, infinity behavior, residual singularities, or any actual
Keller-source realization. Reopen if the fixed first coordinate is allowed
to have order other than two, the branch type is weakened from analytic
`A_(2k)`, or the endpoint source adapter claims more than this canonical
normal form proves.
