# Bottom-root strata and the first free row

**Scoped narrowing only.** The endpoint identities and the constant bottom
Jacobian row permit nontrivial common factors of `a_0,b_0`, and they permit
multiple roots of either bottom polynomial. They impose exact local orders
and a useful first-free-row formula, but the `n=2` row and the current endpoint
data do not exclude the common-root stratum. No full pair or W16 conclusion
is obtained.

## Local classification from the endpoint and `n=1` identities

Keep one pair and the notation of the c2 capsule. Write

```text
r=b_0^h-a_0^k,
c2=h*a_0*b_0'-k*b_0*a_0',
kappa=a_0'*b_1-a_1*b_0' != 0.
```

The endpoint formulas in the parent packet follow by differentiating `r`;
they do not assert `gcd(a_0,b_0)=1`. The last display does give
`gcd(a_0',b_0')=1`. If `c` is a common zero and
`m=ord_c(a_0), n=ord_c(b_0)`, then `m,n>=1` and they cannot both be at
least two. At a zero of exactly one of `a_0,b_0`, use order zero for the
other polynomial.

The local orders are then exact:

* If `m>=2` and `n=0` (a multiple zero of `a_0` only), the Jacobian row
  forces `b_0'(c) != 0` and `a_1(c) != 0`. The leading term of `r'` is
  `h*b_0(c)^(h-1)*b_0'(c)`, so `ord_c(r')=0`; the leading term of `c2`
  is `-k*b_0(c)*a_0'`, so `ord_c(c2)=m-1`.
* If `n>=2` and `m=0`, the symmetric conclusions are `a_0'(c) != 0`,
  `b_1(c) != 0`, `ord_c(r')=0`, and `ord_c(c2)=n-1`.
* If `m,n>=1`, equality `h*n=k*m` would, by coprimality of `h,k`, imply
  `m=h*l,n=k*l` for a positive integer `l`; then both are at least two,
  contrary to the `n=1` Jacobian row. Thus the leading terms of `r` do not
  cancel: `ord_c(r)=min(h*n,k*m)` and
  `ord_c(r')=min(h*n,k*m)-1`. Also
  `ord_c(c2)=m+n-1`, since its leading coefficient is
  `a_m*b_n*(h*n-k*m) != 0`.

These alternatives keep the two output orientations explicit. Interchanging
`(P,h,a_i)` with `(Q,k,b_i)` swaps the first two cases and changes the sign
of `kappa`; it does not remove the common-root case.

## First free intermediate row

The first coefficients not fixed by the bottom endpoints and `n=1` row are
`a_2,b_2`. Put

```text
ell_2 = binom(h,2)*b_0^(h-2)*b_1^2
        -binom(k,2)*a_0^(k-2)*a_1^2,
j_2 = a_1'*b_1-a_1*b_1',
R_2 = g_2-ell_2,  tau_2=-j_2.
```

For the same arrays their exact ordinary power and Jacobian equations are

```text
R_2 = h*b_0^(h-1)*b_2-k*a_0^(k-1)*a_2,
2*(a_0'*b_2-a_2*b_0') = -j_2,
```

and elimination gives the shared-divisor conditions

```text
r'*a_2 = a_0'*R_2+(h/2)*b_0^(h-1)*j_2,
r'*b_2 = b_0'*R_2+(k/2)*a_0^(k-1)*j_2.
```

At a common root the first power row makes `R_2` vanish there, so these
identities add no contradiction just by evaluating at the root. Higher
multiplicity divisibility by the full local factor of `r'` remains a real
condition and cannot be replaced by testing only the radical.

There are finite same-array controls in both orientations that pass this
first free row and the literal source membership tests while retaining a
common bottom factor. Let `chi=s+s^3*t`, `y=s^2*t`,
`L=chi*(1-y+y^2-y^3+y^4-y^5)=s-s^13*t^6`, and
`rho=(s^3*(s-1))^2`. For `h=2,k=3,d=4`, take

```text
P=L+rho^2*t^8,       Q=L+t+rho^3*t^12.
```

These polynomials belong to the selected chart ring: `L` is a polynomial in
the generators `chi,y`, and the pure terms have coefficient degrees
`16=2*8` and `24=2*12`. At the bottom,
`a_0=b_0=s`, `a_1=0`, `b_1=1`, `kappa=1`, `c2=-s`, and
`r=s^2-s^3`; thus `gcd(a_0,b_0)=s` and `r'=s*(2-3s)`. The `n=2` power
coefficient is `g_2=ell_2=1`, while `a_2=b_2=0`, so both equations above
hold. Swapping output roles and exponents gives the other orientation:

```text
P=L+t+rho^3*t^12,    Q=L+rho^2*t^8,
```

for `h=3,k=2`; then `kappa=-1`, `c2=s`, `r=s^3-s^2`, and again
`a_2=b_2=0`, `g_2=ell_2=-1`. These are deliberately only low-row controls:
their Jacobians are not constant at higher rows and their `Q^h-P^k` has
degree greater than the required `w=6`. They disprove any inference of
coprimality from the endpoint plus first-free-row data; they are not source
witnesses or full arrays.

## Disposition and next falsifier

The local classification isolates what the endpoint/Jacobian data actually
say: common roots are necessarily simple on at least one side; a multiple
zero of one bottom coefficient forces a nonzero first coefficient of the
other output; and at a common root the multiplicity of `r'` is fixed by
`min(h*n,k*m)-1`. The `n=2` equations do not exclude these strata, including
in explicit literal-membership controls. The remaining test is to impose
the full multiplicity divisibility in later `B_n`, together with reversed
power support, all exact-J rows, both endpoints, and every H row on one same
array. The displayed controls fail before that full system and supply no
claim about its feasibility.

No independent review was run. No queue, graph, scheduler, or shared rule
state was changed.
