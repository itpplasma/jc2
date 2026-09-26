# Independent review: bottom-pair exceptional gcd

26 September 2026. **PASS WITH SCOPE.** The endpoint/local-order analysis and
the `n=2` elimination are correct within the stated nonzero-`c2` branch. I
also checked both displayed output orientations: after the lead corrected
their common lower term to `L=chi*(1-y+y^2-y^3+y^4-y^5)`, both controls pass
the literal `H_0` check. The stated membership argument for all rows follows
because `L` is a polynomial in chart generators and the remaining pure terms
have coefficient degree at most twice their `t` exponent. These controls
remain finite low-row controls, not full arrays.

## Local-order audit

From `kappa=a_0'b_1-a_1b_0'` being a nonzero constant, any common polynomial
factor of `a_0'` and `b_0'` would divide a nonzero constant, so
`gcd(a_0',b_0')=1`. Thus at a common zero, orders `m=ord(a_0)` and
`n=ord(b_0)` cannot both be at least two. If both are positive, `hn=km`
would force `m=h*l,n=k*l` by coprimality, also making both at least two.
Hence the leading terms in `r=b_0^h-a_0^k` cannot cancel. They give
`ord(r)=min(hn,km)` and `ord(r')=min(hn,km)-1`. Direct expansion of
`c2=h*a_0*b_0'-k*b_0*a_0'` gives order `m+n-1`, with leading coefficient
proportional to `hn-km`, which is nonzero.

At a multiple zero of `a_0` alone (`m>=2,n=0`), the constant Jacobian row
forces `b_0'(c)` and `a_1(c)` nonzero; consequently `ord(r')=0` and
`ord(c2)=m-1`. The `b_0`-only case is symmetric. These statements use the
same bottom coefficients as the endpoint identities and do not assert
`gcd(a_0,b_0)=1`.

The current source result now explicitly says that order zero for the other
polynomial applies at a zero of exactly one bottom polynomial. This resolves
the earlier wording ambiguity around the `m>=2,n=0` and `n>=2,m=0` cases; the
common-zero argument is the separate `m,n>=1` case.

The coefficient elimination also checks: with
`R_2=g_2-ell_2`, `j_2=a_1'b_1-a_1b_1'`, the power and Jacobian rows yield
`r'a_2=a_0'R_2+(h/2)b_0^(h-1)j_2` and
`r'b_2=b_0'R_2+(k/2)a_0^(k-1)j_2`. Since `a_0=b_0=0` at a common root,
the `n=2` power row gives `R_2(c)=0`; this evaluation alone is not a
contradiction.

## Both controls and the remaining discriminator

In both orientations,

```text
chi=s+s^3*t, y=s^2*t,
L=chi*(1-y+y^2-y^3+y^4-y^5)=s-s^13*t^6,
rho=(s^3*(s-1))^2.
```

The common lower part `L` belongs to the chart ring by its displayed
expression in `chi,y`; `t` belongs to the ring. The pure terms
`rho^2*t^8` and `rho^3*t^12` belong as well: their coefficient degrees are
`16=2*8` and `24=2*12`, and the ring contains `t,st,s^2t`, which generate
all pure terms `s^i*t^N` with `0<=i<=2N` by multiplication.

Direct `H_0` expansion gives, for `P=L+rho^2*t^8` and
`Q=L+t+rho^3*t^12`,

```text
H_0^P=(1-u)^4,
H_0^Q=-u^2+(1-u)^6.
```

Both are polynomials. Swapping outputs gives the same two expressions in
the opposite order. The bottom data and `n=2` rows also check in both
orientations: `(kappa,c2,r,ell_2,g_2,j_2)` are respectively
`(1,-s,s^2-s^3,1,1,0)` and `(-1,s,s^3-s^2,-1,-1,0)`. Thus `R_2=0` and
`a_2=b_2=0` satisfy the first free row. The controls still fail higher
Jacobian/power requirements and are not full pairs.

The next discriminator remains a same-array test: impose the full local
multiplicity of `r'` in later `(B_n)` rows together with reversed power
support, every exact-J row, both endpoints, and all `H` rows. The controls
show only that the endpoint and first-free-row data alone do not exclude a
common bottom factor.

## Reproduction and provenance

Run `python3 verify_review.py` in this directory. It checks both orientations'
`H_0` expansions, endpoint identities, and `n=2` power/Jacobian data using
integer Laurent-polynomial arithmetic. The inherited SymPy checks could not
run in this environment: `python3` reports
`ModuleNotFoundError: No module named 'sympy'`. The input results were read
without modification; their SHA-256 values and this review's patch digest
are in `freeze.json`.
