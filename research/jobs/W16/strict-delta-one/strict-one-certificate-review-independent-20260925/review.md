# Independent review: W16 strict-one certificate

**Disposition: PASS WITH SCOPE.** I found no invalid bridge in the stated control-family or tangent calculation. The first boundary is exactly the one declared: this gives neither an obstruction nor a construction for the same-pair system with nonzero constant Jacobian.

## Freeze and execution

- Base commit `5a1877d61a98c03c7fc9576e70feede489051bda` exists and is the checkout HEAD.
- Candidate result SHA-256: `e54d70021b11e748cf8d13aa0a6dc36b7c04b742b19308856a9b975df34be0fd` (match).
- Candidate patch SHA-256: `19c5144f3f2318e275cc6fbe72d6de150c510b606abd421b9a380b6f31c7abd8` (match).
- Verifier SHA-256: `ca8c3ae067222962b34fafe0d5590e91b924cacf742525c5be7ab10bb7364553` (match).
- All seven frozen input hashes match the bytes at the recorded base commit. The two documentation inputs differ in the current working tree, so their freeze was correctly checked against the base commit; the other five also match current bytes.
- Independently ran `python3 research/jobs/W16/strict-delta-one/strict-one-certificate/verify_controls.py`; it passed the five listed bounded rational-polynomial cases. This is corroboration only, not the uniform proof.

## Uniform family reconstruction

For integers `h>=2`, `m>=1`, let `k=mh+1`, `X=s^3 t^2`, `P0=X^h+1`, and `Q0=sum_{i=0}^m binom(k/h,i) X^(k-hi)`. Then `gcd(h,k)=1`. The leading terms are `X^h` and `X^k`, hence `d=2`, `r=s^3`, and the degree data are `p=2h`, `q=2k`.

Put `L=hk-h-k`. The formal Laurent expansion at infinity gives `P0^(k/h)=sum_{i>=0} binom(k/h,i)X^(k-hi)`. It is used only to compare the finite polynomial `Q0` with `P0^(k/h)`. The first omitted term is `c X^(1-h)`, where `c=binom(k/h,m+1)`. Since `k/h=m+1/h` is nonintegral and positive, none of the `m+1` numerator factors in this generalized binomial coefficient is zero. Thus `c!=0`.

Factoring the difference of hth powers, or expanding the leading correction, gives
`Q0^h-P0^k = -h c X^(k(h-1)+1-h) + lower X-powers`, with exponent `k(h-1)+1-h=L+1`. Terms from the next omitted Laurent term have lower exponent by `h`; terms quadratic in the first correction have exponent lower than `L+1` by `k+h-1>0`. Hence the exact X-degree is `L+1`, with nonzero leading coefficient `-h c`. Since `X=s^3t^2`, the exact t-degree is `w=2(L+1)=2L+2`, giving `D=2hk-w=2(h+k)-2` and `w-(2L+1)=1`. This is the stated δ=1 degree profile for the selected d=2 carrier, for an unbounded set of coprime `(h,k)`.

For each monomial `X^n=s^(3n)t^(2n)`, direct substitution in the full membership formula gives, for `0<=j<=2n`, `H_j=(-1)^(2n-j) binom(2n,j)u^(n+j)`; higher rows vanish. The constant contributes only its constant row. By linearity every row through the actual degree bounds for both `P0` and `Q0` is polynomial, so the literal stated membership test is satisfied. The exact finite definition of `G*` from `W0=t^w G*(s,t^-1)` gives (R) identically. Both outputs are polynomials in the common `X`, so their Jacobian is zero. This is explicitly only a zero-J control, and therefore does not meet the `kappa in C*` premise or the nonzero forcing in (J_m).

## Tangent identity and boundary

For `Pε=phi(X)+εU+O(ε²)`, `Qε=psi(X)+εV+O(ε²)`, bilinearity and the chain rule give the ε coefficient
`J(phi(X),V)+J(U,psi(X)) = J(X, phi'(X)V-psi'(X)U)`.
This is valid for arbitrary `U,V in C[s,t]`; no support, membership, or leading-term restriction is used. For `T0 in C[s,t]`,
`J(X,T0)=r'(s)t^d(T0)_t-d r(s)t^(d-1)(T0)_s`, which is divisible by `t^(d-1)` when `r(s)` is polynomial. In this packet's family `d=2`, so this coefficient is divisible by `t`, and cannot be a nonzero constant. This rules out exactly a first-order deformation whose Jacobian coefficient at ε is a nonzero constant (equivalently, a family with `J(Pε,Qε)=ε κ+O(ε²)`, `κ!=0`). It does not rule out Jacobian first appearing at order ε² or later, nor unrelated pairs. It also does not assert that arbitrary `U,V` satisfy the nonlinear power identity or membership constraints.

## Exact scope boundary

PASS is limited to the algebraic control and first-order no-go above, conditional on the selected carrier setup. The example demonstrates that (R) plus all literal membership rows alone cannot force nonzero Jacobian or exclude the displayed family. It supplies no κ!=0 example and no contradiction from the coupled `(R)`, every `(J_m)`, and every `(H_j)` for one same pair. No chart admission, carrier transfer, unrestricted JC2 conclusion, or status promotion follows.

No first invalid bridge found. The first unresolved bridge remains using nonzero κ in the full coefficient system simultaneously with exact power identity and membership, or constructing a full pair.
