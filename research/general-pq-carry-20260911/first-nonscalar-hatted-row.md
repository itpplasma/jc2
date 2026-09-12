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

    K_0=w^beta+w^Delta,

and the first odd correction is `A_{u+1}=1`, `B_{u+1}=0`. Since `K_0` is
nonconstant, (5) gives

    E_{u+1}=q*K_0^(q-1)*K_0' != 0.                     (10)

This proves the stated first nonscalar obstruction before the scalar row and
identifies the exact syzygy that a genuine branch would need in this stratum.
It does not control odd corrections already present below `u+1`, non-even
leading cores, simultaneous lower rows, or the full four-identity descent.
