# W16 delayed prefix: nonpower resonance and the forced-row gap

## Disposition

**Scoped result / exact first gap.** In the selected `q_chart=1,n=3,beta=s`
carrier, the exact delayed Jacobian equation gives a triangular recurrence for
every lower coefficient, including the terms involving nonzero earlier
coefficients. If `A_0` is not a `p`th power, the first possible nonzero
coefficient is a precise rational-resonance index. The recurrence proves
prefix rigidity only when that index is not below the delay. In the other
cases it leaves a genuine homogeneous direction. The full forced row at
`delta` then gives a necessary exactness condition in the Kummer function
field. That condition excludes the squarefree two-root leading profile
`R=s(s-1)`, regardless of all lower coefficients, but it is not universal:
some one-root and multiple-root profiles pass it. The remaining classes must
still satisfy the power identity, the exact Jacobian, and every literal
membership row.

I do not construct a pair with nonzero constant Jacobian. A polynomial
control below has the nonrigid prefix and every membership row, but has
Jacobian zero; it is not a Keller pair or a counterexample.

## Fixed-pair setup and exact equations

Fix one pair `P,Q in I=C[s,t] intersect C[u,c]`, with
`u=1/s`, `c=s^3*t+s`, and `J_(s,t)(P,Q)=kappa in C*`. Assume the reviewed
strict carrier hypotheses: `p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`,
`A_0=alpha*R^h`, `B_0=beta*R^k`, and
`W=Q^h-lambda*P^k=t^w G(s,z)`, where `z=t^(-1)`,
`lambda=beta^h/alpha^k`, and

```text
P=t^p A(s,z),  Q=t^q B(s,z),
D=dhk-w,  delta=w-(d(hk-h-k)+1) >= 2,
D+delta=N=d(h+k)-1=p+q-1.
```

The proof/reviewed source gives the following identities for this same pair:

```text
B^h-lambda*A^k = z^D G,                                      (1)
A_s*(wG-zG_z)-(pA-zA_z)*G_s = h*kappa*z^delta*B^(h-1),       (2)
A_s*(qB-zB_z)-(pA-zA_z)*B_s = kappa*z^N.                     (3)
```

Equation (3) is the full exact Jacobian, not just its leading coefficient.
For each `F=sum_(i=0)^m f_i(s)t^i` in the same pair, literal membership is
the complete set

```text
H_j(F;u)=sum_(i=j)^m (-1)^(i-j)*binom(i,j)*u^(2*i+j)*f_i(1/u) in C[u]
for every 0<=j<=m.                                               (4)
```

No finite subset of (4) is substituted for the whole condition: impose all
rows for `F=P` (`0<=j<=p`) and `F=Q` (`0<=j<=q`). Since `I` is a ring,
`W=Q^h-lambda*P^k` also belongs to `I`.

## Exact recurrence for the delayed prefix

The order-zero coefficient of (2) gives
`w*A_0'/A_0=p*G_0'/G_0`, so `G_0^p/A_0^w` is a nonzero constant. In
`C(s)[[z]]`, define

```text
a(z)=log(A/A_0)=sum_(i>=1) a_i(s) z^i,
ell(z)=log(G/G_0)-(w/p)*log(A/A_0)=sum_(i>=1) ell_i(s) z^i.
```

These are formal logarithms of units with constant term one; every
coefficient is rational in `s`. Dividing (2) by `A*G` and collecting the
coefficient of `z^r` gives, for every `1<=r<delta`,

```text
p*ell_r' + r*(A_0'/A_0)*ell_r
  = sum_(i=1)^(r-1) [ i*a_i*ell_(r-i)' - (r-i)*a_i'*ell_(r-i) ]. (5)
```

Thus (5) retains the full lower-coefficient convolution. It is not valid to
solve every row as a homogeneous ODE after a lower `ell_i` has become
nonzero. At the first forced order the same calculation gives

```text
p*ell_delta' + delta*(A_0'/A_0)*ell_delta
  = sum_(i=1)^(delta-1) [ i*a_i*ell_(delta-i)' - (delta-i)*a_i'*ell_(delta-i) ]
      - h*kappa*B_0^(h-1)/(A_0*G_0).                            (6)
```

The negative sign in (6) agrees with the reviewed `delta=1` equation.

There is also an exact normal form that sums all of the lower-coefficient
terms at once. In the algebraic formal extension containing `A_0^(1/p)`, set
`xi=z*A^(-1/p)` and

```text
V=(p-z*A_z/A)*partial_s + z*(A_s/A)*partial_z.
```

Equation (2), divided by `A*G`, is exactly
`V(ell)=-h*kappa*z^delta*B^(h-1)/(A*G)`. Direct differentiation gives
`V(xi)=0`; in coordinates `(s,xi)`, `V=(p-z*A_z/A)*partial_s|_xi`, and
the displayed coefficient is a unit with constant term `p`. Therefore the
entire delayed prefix has the form

```text
ell(s,z(s,xi)) = sum_(r=1)^(delta-1) C_r*xi^r + O(xi^delta),  C_r in C.
```

This is equivalent to the triangular system (5), but makes explicit how every
nonzero lower coefficient of `A` changes the later `z`-coefficients. If `r`
is the first nonzero `C_r`, its leading `z`-coefficient is
`C_r*A_0^(-r/p)`, so rationality of `ell` requires the same root-multiplicity
resonance criterion below. Conversely, at a resonant `r`, all coefficients
of `xi^r` in `z` are rational functions of `s`; the homogeneous prefix
direction has rational coefficients at every `z`-order, although it need
not extend to a full polynomial pair.

If `r` is the first index with `ell_r != 0` and `r<delta`, all earlier terms
in (5) vanish, so

```text
ell_r = C*A_0^(-r/p),  C in C*.
```

This is rational exactly when every root multiplicity `nu` of `A_0` satisfies
`p | r*nu`. Write `R=const*product (s-a_j)^(m_j)` and `p=dh`; then the
smallest such index is

```text
r_* = d / gcd(d,m_1,...,m_v).
```

`A_0` is a `p`th power exactly when `r_*=1`. In the nonpower case `r_*>1`;
all `ell_r` with `r<r_*` vanish, but a first deviation at `r_*` is not ruled
out by (5).

The power identity makes this resonance relevant to the actual strict
parameters. From (1),
`G_0/A_0^k = const*A_0^(-D/p)` is rational. Hence `r_* | D`. Also
`r_* | d` and `D+delta=d(h+k)-1`, so `delta == -1 (mod r_*)`. Consequently,
when `delta<=r_*` (and `delta>=2`) necessarily `delta=r_*-1`, and induction
in (5) proves `ell_1=...=ell_(delta-1)=0`. When `delta>r_*`, the first
resonance occurs inside the delayed prefix. The recurrence alone does not
prove that its constant is compatible with (1), (3), and every row of (4).
More precisely, rationality of each `z`-coefficient gives the complete
homogeneous-prefix form

```text
ell = sum_(1<=r<delta, r_* divides r) C_r*(z*A^(-1/p))^r + O(z^delta),
       C_r in C.
```

Thus the nonpower hypothesis removes the nonresonant coefficients, but does
not remove the resonant constants when `delta>r_*`.

For completeness, taking the formal logarithm of (1) after dividing by
`lambda*A^k` gives

```text
h*log(B/B_0)-k*log(A/A_0)
  = log(1+z^D*G/(lambda*A^k)).                                  (7)
```

In particular, the normalized `B` and `A` coefficients obey their common
power relation through order `D-1`; the first forcing is at order `D`.
Equation (7) is imposed together with (3) and all of (4), for one pair.

## Exact control: why the forced row cannot be omitted

Take `d=2,h=2,k=3,p=4,q=6,w=6,D=6,delta=3`, let
`R=s(s-1)`, and choose any `eta in C*`:

```text
P=R^2*t^4+eta,
Q=R^3*t^6+(3/2)*eta*R*t^2+1/2.
```

Here `A_0=R^2` is not a fourth power and `r_*=2`. Direct expansion gives

```text
Q^2-P^3=t^6*G,
G=R^3-(3/4)*eta^2*R^2*z^2+(3/2)*eta*R*z^4+(1/4-eta^3)*z^6.
```

It has `ell_1=0` and `ell_2=-(3/4)*eta^2/R != 0`, while the exact
homogeneous rows of (2) at `r=0,1,2` vanish. All literal rows (4) hold:

```text
H_j(P;u)=(-1)^(4-j)*binom(4,j)*u^(4+j)*(1-u)^2 + [j=0]*eta,
H_j(Q;u)=(-1)^(6-j)*binom(6,j)*u^(6+j)*(1-u)^3
          + [j<=2]*(-1)^(2-j)*binom(2,j)*(3/2)*eta*u^(2+j)*(1-u)
          + (1/2)*[j=0].
```

Every displayed expression is a polynomial in `u` for its full range
`0<=j<=4` or `0<=j<=6`. But direct differentiation gives
`J_(s,t)(P,Q)=0`, not a nonzero constant. This is only a control: it proves
that the delayed homogeneous rows, the full power identity, and all
membership rows do not by themselves force the prefix to be rigid. It does
not satisfy the exact Keller premise (3).

## Forced coefficient and Kummer exactness

The moving coordinate `xi=z*A^(-1/p)` keeps all the lower coefficients in the
calculation. Write the full formal expansion

```text
ell(s,z(s,xi)) = sum_(r>=1) C_r(s)*xi^r.
```

The coefficient of `V` in the `s` direction is a unit with constant term
`p`, and its `xi` direction is zero. At every order `r<delta`, the right side
of the exact equation vanishes, so `p*C_r'=0`; hence the prefix constants
`C_1,...,C_(delta-1)` are in `C`, as above. At order `delta`, those constants
have zero derivative and cannot contribute. Substituting
`z=xi*A_0^(1/p)+O(xi^2)` into the right side of (2) gives the exact forced
coefficient

```text
p*C_delta'(s) = -h*kappa*A_0^(delta/p-1)*B_0^(h-1)/G_0.       (8)
```

The order-zero equation gives `G_0^p/A_0^w` constant. With
`A_0=alpha*R^h`, `B_0=beta*R^k`, and
`delta-w=-d*(hk-h-k)-1`, the power of `R` on the right of (8) is

```text
h*(delta/p-1) + k*(h-1) - w/d = -1/d.
```

All omitted scalar factors are nonzero. Thus any full exact pair necessarily
has

```text
C_delta'(s) = c/R(s)^(1/d),  c in C*.
```

The coefficient `C_delta` belongs to `K=C(s,R^(1/d))`: it is obtained by
formal inversion of `xi=z*A^(-1/p)` from rational `z`-coefficients, whose
leading coefficient uses only `A_0^(1/p)=alpha^(1/p)R^(1/d)`. Therefore
`ds/R^(1/d)` must be an exact differential in this function field. This
necessary condition does not set any `A_i` or `ell_i` to zero; their full
contribution is absorbed by the moving coordinate.

There is a useful exact algebraic test for this condition. Write
`R=constant*product_j (s-a_j)^(m_j)`, let
`g0=gcd(d,m_1,...,m_v)`, `e=d/g0`, and choose the polynomial
`S=R^(1/g0)` up to a nonzero scalar. Then `T=R^(1/d)` satisfies `T^e=S` and
`K=C(s,T)`. The cyclic eigenspace decomposition shows that an antiderivative
of `ds/T` exists in `K` exactly when there is a rational function `g(s)` with

```text
S*g' + ((e-1)/e)*S'*g = 1.                                  (9)
```

Indeed, project any antiderivative to the character `T -> zeta*T` of `1/T`;
that component is `g(s)*T^(e-1)`, and differentiating it gives (9). This
turns the global exactness check into a one-variable rational differential
equation, while preserving all root multiplicities.

For `d=2`, `R=s(s-1)`, the condition fails. Here `T=sqrt(R)` and the curve is
rationally parametrized by

```text
v=2*s-1+2*T,       v^(-1)=2*s-1-2*T,
s=(v+v^(-1)+2)/4,  T=(v-v^(-1))/4.
```

Consequently `ds/T=dv/v`, which has nonzero residue at `v=0`; a derivative of
a rational function has zero residue at every place. Hence no hypothetical
full pair with this leading `R` profile can satisfy the nonzero-Jacobian
forced row, for **any** values of its lower coefficients. This strengthens
the former `A_1=A_2=0` slice exclusion to the complete strict leading profile.

The obstruction is not universal in `R`. For example, with `d=2` and
`R=s`, `ds/sqrt(s)=2 d(sqrt(s))` is exact. It can also pass for multiple
roots: with `d=2` and `R=s^3(s-1)`, we have `e=2`, `S=R`, and `g=2/s^2`
solves (9). Passing (9) is only a necessary condition, not a construction of
a full pair; equations (1), (3), and every membership row (4) remain imposed
simultaneously. Thus the next test must combine this exactness filter with the
same-pair power/Jacobian/membership system rather than assert that root count
alone decides the forced row.

**First unresolved implication:** for the remaining resonant profiles, use
(9) to identify possible exact cases, then prove their `C_delta` cannot also
satisfy the delayed power identity (1), the full exact Jacobian (3), and all
literal membership rows (4), or exhibit a full pair meeting every condition.
The separate common-root-network packet studies the global root compatibility.

This result is conditional on the reviewed selected chart and does not prove
chart admission, `q>1` transfer, literal `C[P,Q]` integrality, or unrestricted
JC2. It is an author derivation awaiting a fresh independent Luna review.
