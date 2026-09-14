# First nonscalar hatted row in the pure even-core stratum

12 September 2026. PROVED HERE; scoped exact lemma. Original unrestricted
JC2 remains OPEN.

This isolates the first odd hatted bracket row for a restricted but reusable
normal form. It does not assert that an arbitrary Keller pair has a pure
even core or that its first odd correction is isolated.

## 1. Hatted bracket coefficient

Let `Delta>=1`, `1<=p<q`, and put

    u=p*Delta,  v=q*Delta,  M=u+v.

For hatted polynomials

    P=X^(-u)*A(X,w),  Q=X^(-v)*B(X,w),  w=XY,

the original Jacobian is

    [P,Q]=X^(-M)*E,

where

    E=(X A_X-u A)B_w-A_w(X B_X-v B).                 (1)

Writing `A=sum_i A_i(w)X^i` and `B=sum_j B_j(w)X^j`, the exact `X^n` row is

    E_n=sum_(i+j=n) ((i-u)A_i B_j'-(j-v)A_i'B_j).      (2)

Thus a Keller pair has `E_M=1` and `E_n=0` for every `n!=M`; all nonscalar
rows remain genuine conditions.

## 2. First odd row for an even core

Let `K(w)` be nonconstant and suppose the even core is

    A_even=K(X^2,w)^p,  B_even=K(X^2,w)^q.             (3)

Assume there are no odd coefficients below `n=u+1`, and write the first odd
coefficients as

    A_n=a(w),  B_n=b(w).                               (4)

The even core contributes zero to every row of (1), because the two entries
are powers of the same `K` and `u/p=v/q=Delta`. At the first odd row only
`A_0=K_0^p`, `B_0=K_0^q`, with `K_0=K(0,w)`, interact with (4). Therefore

    E_n = q*a*K_0^(q-1)*K_0'
          +v*a'*K_0^q
          -u*K_0^p*b'
          -(1-(q-p)*Delta)*p*K_0^(p-1)*K_0'*b.        (5)

Since `n=u+1<M`, Keller constancy requires `E_n=0`.

Put `c=q-p` and `h=b/K_0^c` in the fraction field. Equation (5) is exactly

    (q*a-p*h)*K_0' + Delta*K_0*(q*a'-p*h')=0.          (6)

For `f=q*a-p*h`, this is `f*K_0'+Delta*K_0*f'=0`, hence

    f^Delta*K_0 is constant.                               (7)

Consequently, if `K_0` is not a `Delta`-th power in `C(w)`, the polynomial
solutions are exactly

    **b=(q/p)*K_0^(q-p)*a.**                           (8)

If `K_0=L^Delta` in `C(w)`, (7) retains the separate exceptional stratum

    q*a-p*b/K_0^(q-p)=kappa/L,                       (9)

with `kappa` constant and polynomiality of `b` checked before any division.
The zero choice `a=b=0` is retained in both cases.

## 3. Hostile-family consequence and boundary

For the original-plane family in
`original-plane-nonprimitive-scalar-hostile-family.md`, the zero-row core is

    K_0=w^beta+w^Delta.

With the perturbations `P=T^p+lambda*X`, `Q=T^q+mu*Y`, the first odd rows are
at `m=u+1` and `n=v-1`. If `n>m`, the first row has `(a,b)=(lambda,0)`;
if `n=m`, equivalently `(q-p)*Delta=2`, it also has the collision term from
`b=mu*w`. In either case its highest-degree term for `lambda!=0` is

    lambda*q*K_0^(q-1)*K_0' != 0,                         (10)

and if `lambda=0,mu!=0` the first nonzero row is the `n`-row. Thus the
original family has a genuine first nonscalar obstruction before the scalar
row, with the collision stratum retained.

## 4. General first-defect operator

The same row has a useful form after all lower composition columns have been
matched. Let `u=a*Delta`, `v=b*Delta`, let `G` be nonconstant, and write

    A=S^a+X^r U+O(X^(r+1)),
    B=S^b+X^r V+O(X^(r+1)),  S(0,w)=G.

Put `Phi=a*V-b*G^(b-a)*U`. Bilinearity of (1), with the lower common series
absorbed, gives

    C_r=-G^(a-1)*(Delta*G*Phi'+(r-b*Delta)*G'*Phi).     (11)

For `r<u+v`, Keller constancy requires the parenthesis to vanish. If
`G=H^e` with `H` not a proper power and

    lambda=b-r/Delta,

then every nonzero rational solution is `Phi=c*H^(e*lambda)`; a polynomial
solution additionally requires `e*lambda>=0`. The zero solution and all
negative-index rational modes remain separate. If `G` is constant or an
endpoint coefficient vanishes, (11) is not the applicable reduction.

## 5. Parameter countercontrol

Keep the original family but write

    P=T^p+lambda*X,  Q=T^q+mu*Y.

With `K=w^beta+X^2*w^(beta-2)+w^Delta`, `H=K(0,w)`, `m=u+1`, and `n=v-1`,
direct bilinearity gives

    E=lambda*q*X^m*K^(q-1)*K_w
      +mu*p*alpha*X^n*K^(p-1)*(w^beta+X^2*w^(beta-2))
      +lambda*mu*X^M.                                  (12)

The scalar primitive is exactly `F=lambda*mu*w`. Hence the nonzero-scalar
slice `lambda*mu=1` contains pairs with identical endpoint/source/descent and
scalar data but different first nonscalar rows, e.g. `(lambda,mu)=(1,1)` and
`(2,1/2)`. Neither pair is Keller. This falsifies any bridge that tries to
determine the first nonscalar row from those data alone.

## 6. Positive Keller and rational-mode controls

For `h,k>=2`,

    P=Y^h+X,  Q=P^k+Y

is an actual polynomial Keller pair with inverse `Y=Q-P^k`, `X=P-Y^h`.
Its hatted forms are `A=w^h+X^(h+1)` and
`B=A^k+X^(hk-1)w`; a nonzero pre-scalar Magnus defect lies in the kernel of
(11), while the full hatted bracket is exactly `X^(h*(k+1))`. Thus a nonzero
formal defect need not produce a nonzero bracket row. Negative-index rational
modes also occur in degenerate polynomial zero-Jacobian controls and cannot be
discarded by saturation.

The theorem remains scoped: lower odd rows, non-even cores, unmatched global
Magnus constants, moving remainders, singular spectral components, and full
four-identity polynomial descent remain open.
