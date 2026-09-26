# Uniform first-face restriction and the next common-root obstruction

**AUTHOR-LEVEL; independent review pending.** Worker 7.6, consumer
`W16_INTEGRALITY`. This is a genuine narrowing, not a profile exclusion or
a prefix-to-polynomial theorem. Frozen base:
`8d79d4c75b1371c08145689836c485408e20c8ab`.

## Scope and mathematical delta

Use the unchanged selected carrier
`I=C[t,st,s^2*t,c]`, `c=s^3*t+s`, `u=1/s`.
Assume one finite pair `P,Q in I`, `J_(s,t)(P,Q)=kappa != 0`,
`p=dh,q=dk`, `d>=3`, `h,k>=2`, `gcd(h,k)=1`, and

```
P=sum A_i(s)t^(p-i), Q=sum B_i(s)t^(q-i),
A0=alpha*r^h, B0=beta*r^k, alpha*beta!=0, 0!=r in C[s], deg r<=3d.
Q^h-(beta^h/alpha^k)P^k has degree w=d(hk-h-k)+2.
```

All original R/J/H rows and both actual endpoints remain hypotheses. Set
`D=p+q-2`, so R1 and R2 precede the delayed residual. The new conclusions are:

1. At every finite root `a` of `r`, with multiplicity `m`,
   `ord_a A_i >= (h-i)m` for `0<=i<=h`, and
   `ord_a B_j >= (k-j)m` for `0<=j<=k`.
   There is an exact common binomial face, including its zero-parameter case.
2. The same result holds for the polynomial chart pair in `(u,c)`, with
   `r_inf(u)=u^(3d)r(1/u)`. In particular it covers the boundary root
   `u=0` of multiplicity `m_inf=3d-deg r` when this is positive.
3. There exists `H in I`, of degree `d` in t, such that
   `deg_t(P-alpha H^h)<=p-2` and `deg_t(Q-beta H^k)<=q-2`.
   Thus the first formal common-root correction really is polynomial in I.
4. Extending this common root by one more coefficient has an exact
   principal-part obstruction supported on the **nonreduced** leading
   divisor, with total ambient dimension `3d-#supp(R)` on `P^1_s`.
   Its vanishing is not proved from the full source equations.

No change of source coordinates or target generators is made. H is an
auxiliary polynomial, not an asserted element of `C[P,Q]`.

## Uniform first-face proof, including equality and boundary strata

Here is the local lemma used in both charts. Work in a polynomial pair in
variables `(x,t)` with top coefficients `a*x^(hm)+higher x terms` and
`b*x^(km)+higher x terms`, and with Jacobian a polynomial in x alone.
Its x-order is nonnegative (zero Jacobian also causes no difficulty).
Assume `d>=2,m>=1` and t-degrees `dh,dk`.

Let tau be the maximum of `(hm-ord A_i)/i` and `(km-ord B_j)/j`
over nonzero tail coefficients. If there are no tails there is nothing to
prove. Suppose `tau>m`, and use weights `wt(x)=1,wt(t)=-tau`.
The initial forms F,G have respective weights
`h(m-d*tau), k(m-d*tau)` and retain the two top monomials.
The weight of their Jacobian is

```
(h+k)(m-d*tau)+tau-1 < 0.
```

Thus `J(F,G)=0`: no term of this negative weight occurs in the stipulated
Jacobian. The weighted Euler identity gives
`h F G_t-k G F_t=0` and `h F G_x-k G F_x=0`, since `m-d*tau!=0`.
Consequently `G^h/F^k` is constant. Unique factorization and coprimality of
h,k give `F=a K^h, G=b K^k`, with K normalized to top monomial `x^m t^d`.
Any other monomial of K has shape `x^(m-j*tau)t^(d-j)` with integer
`j>=1`; its x-exponent would be negative. Hence K is a monomial,
contradicting the defining maximum tau. This proves all the order bounds.

Now take weight tau=m, whether or not it is the first actual edge. The
same negative-weight and Euler arguments apply. The only allowed monomials
of K are `x^m t^d` and `t^(d-1)`. Thus exactly

```
F=a*(x^m*t^d+e*t^(d-1))^h,
G=b*(x^m*t^d+e*t^(d-1))^k,             e in C.
```

This includes e=0, missing coefficients, and strict inequalities; nothing
is divided by e or by a lower coefficient. Local x denotes only a
uniformizer for valuation, not a replacement of the marked source frame.
For the actual chart, direct transport gives
`J_(u,c)(P~,Q~)=-kappa*u`; it is independent of c and has nonnegative
order at every finite u. Its top coefficients are
`alpha*r_inf^h,beta*r_inf^k`, so the lemma applies there verbatim.
If r or r_inf is constant, its finite-root statement is simply empty;
the other chart still accounts for the complete divisor of degree 3d.

## One polynomial first correction in the literal intersection

The source bounds and R1 give the single polynomial

```
U=A1/(h*alpha*r^(h-1)),
A1=h*alpha*r^(h-1)*U, B1=k*beta*r^(k-1)*U.
```

The exact equality faces strengthen the order bounds to, for `i<=h,j<=k`,

```
A_i/r^(h-i) = alpha*binom(h,i)*U^i       mod rad(r),
B_j/r^(k-j) = beta *binom(k,j)*U^j      mod rad(r).
```

The fractions here are polynomials by the proved bounds. At a root the
leading unit of r cancels in these congruences; one U supplies both outputs.
The chart argument likewise makes

```
U_inf=u^(3d-3)*U(1/u)-d*u^(3d-1)*r(1/u)
```

polynomial. Equivalently `deg_s(s^2 U-d r)<=3d-1`.
Thus `deg U<=3d-3` if `deg r<3d`; if `deg r=3d`, then
`deg U=3d-2` and `lc(U)=d*lc(r)`. In the constant profile, for example,
this bounds `deg A1,deg B1` by `3d-3`, independently of h,k.

To prove actual I-membership of a common correction, lift r to an H0 in I
of t-degree d: every `s^j*t^d`, `0<=j<=3d`, is the leading term of a
degree-d product of `t,st,s^2*t,c`. If V0 is H0's coefficient of
`t^(d-1)`, its chart cap and the displayed cap for U give
`deg(U-V0)<=3d-3`. Lift U-V0 by the same generator construction at degree
d-1 and add it to H0. The resulting H is in I with top terms
`r*t^d+U*t^(d-1)`. Expanding H^h,H^k proves conclusion 3, with **every**
membership row of H satisfied. This is not an automorphic descent.

## Exact next obstruction and the first unresolved implication

R1,R2 identify a common second formal root coefficient

```
V = (A2-alpha*binom(h,2)*r^(h-2)*U^2)/(h*alpha*r^(h-1))
  = (B2-beta *binom(k,2)*r^(k-2)*U^2)/(k*beta *r^(k-1)).
```

The binomial faces prove that the numerator on the first line is divisible
by `r^(h-2)*rad(r)`. Consequently V has poles only at roots a of r, with
order at most `m_a-1`. The identical chart formula bounds the poles of
V_inf at u=0 by `max(m_inf-1,0)`. No simple root contributes a pole.
Choose any H from the preceding construction and subtract its coefficient
of `t^(d-2)` from V, obtaining v. In the other chart this difference
transforms homogeneously: `v_inf=u^(3d-6)*v(1/u)`.

Let R be the degree-3d divisor consisting of the finite roots of r and
the boundary point with multiplicity m_inf, omitting zero multiplicities.
The principal parts of v define an element in the direct sum of local
principal-part spaces with orders bounded by `R-R_red`. Its dimension is

```
sum_a(m_a-1)+max(m_inf-1,0) = 3d-#supp(R).
```

This class is independent of the chosen H. It vanishes **if and only if**
there is an H_new in I whose powers match P,Q through their third top
coefficients: vanishing says v is polynomial of degree at most `3d-6`,
which the generator construction lifts at degree d-2; the converse follows
by subtracting H_new. This is exact denominator saturation, not rootwise
residue testing. It does not assert that every possible principal part is
realized by a source. For the constant, quartic, sextic and two-cubic
profiles the respective ambient dimensions are `3d-1,3d-2,3d-1,3d-2`.

**First gap:** Does the full same-pair R/J/H system force this class to
vanish, or can a genuine full polynomial array have a nonzero class?
Even vanishing gives only a third-coefficient common root, not termination,
target-ring descent, or reciprocal integrality. The bounds themselves also
hold for suitable formal Laurent tails; they are not a finiteness theorem.
All later R/J/H rows and the low ordinary-t endpoint remain essential.

## Controls, novelty boundary, and next action

The independently reviewed two-cubic J2 primitive already handles arbitrary
A1,A2, and endpoint redundancy is already reviewed. Those mechanisms are
dominated and were not rerun as new discoveries. Here the two-cubic
consequence is `ord_a A1,ord_b A1>=3n`, stronger than J2's
`ceil((3n-3)/2)`. Its exclusion of the reviewed order-ceil(9n/4) family is
also visible in that family's R5 proof; that exclusion alone is not new.
The delta is the all-profile, both-chart bound, the actual common H in I,
and the exact remaining nonreduced-divisor obstruction.

`verify.py` uses exact rational arithmetic and independent Jacobian/chart
expansion oracles. It checks a constructed full I-lift, a zero-J full
membership control sharp in both charts, a steep-face failure and a mutated
binomial face, the reviewed R5 pole, and the nonconstant determinant of the
arbitrary-jet hostile control. The zero-J control passes the new conditions,
so they do not supply a common exclusion. A separate discriminator control
uses `H=(s^2*t)^3+t^2`, `E=s*t^4`, `P=H^2+E`, `Q=H^3+3*H*E/2`:
both are in I, R0..R3 pass, but V=`1/(2*s^5)` and R4 fails. It is explicitly
non-Keller and does not have the required full residual degree or endpoints.
This tests the principal-part criterion, not another claimed survivor.

**Why the next action changes:** first jets outside the proved divisibility
locus need no further J2 integration. On the surviving locus, test the full
system against this explicit common-root principal-part class, including its
boundary component; do not independently choose constants at different roots.
The surviving conditional suffix is: if the class vanishes, a lawful third-
coefficient common polynomial in I exists. Neither this suffix nor the
reviewed approximate-root descent no-go licenses replacing P,Q.

Reproduction: `timeout 120 python3 <this-directory>/verify.py` (PASS).
`freeze.json` records exact input/result hashes and the reproducible scoped
patch digest. No shared state, other worker files, commits, or pushes changed.
No source admission, q>1 transfer, full profile exclusion, W16, or JC2 claim.
