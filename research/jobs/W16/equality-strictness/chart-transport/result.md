# W16 strict Wronskian under the selected reciprocal chart

25 September 2026. Exact coordinate-transport theorem in the selected
`q_chart=1,n=3,beta_chart=s` carrier. It identifies the Wronskian factor as a
coordinate polynomial with a specified rational transition, not an intrinsic
regular function or section on the chart overlap. It does not exclude the
strict branch.

## Hypotheses and notation

Assume the reviewed strict key-form setup over `C`:

```text
S=C[s,t], T=C[u,c], u=s^(-1), c=s^3*t+s,
I=S intersect T=C[t,st,s^2*t,c], P,Q in I,
J_(s,t)(P,Q)=kappa in C*,
p=d*h, q=d*k, h,k>=2, gcd(h,k)=1,
[t^p]P=alpha*r(s)^h, [t^q]Q=beta*r(s)^k,
W=Q^h-lambda*P^k, lambda=beta^h/alpha^k,
w=deg_t(W)>=d*(hk-h-k)+2.
```
Let `L=hk-h-k`, `N=p+q-1=d(h+k)-1`,
`D=dhk-w`, and `epsilon=N-D=w-dL-1>=1`. As in the reviewed result,
`1<=D<=N-1`, and `W` is nonzero. Set `z=t^(-1)` and

```text
P=t^p*A(s,z), Q=t^q*B(s,z), W=t^w*G(s,z),
Omega=k*A_z*B-h*A*B_z=z^(D-1)*Xi(s,z),
Xi in C[s,z], deg_z(Xi)<=epsilon, Xi(s,0)!=0.
```
The vertical-content result says the `C[s]`-content of `Xi` is squarefree;
its roots are precisely the fibres where exactly one of `P,Q` vanishes
identically. Those possible fibres are not excluded.

On the selected chart put

```text
v=uc-1,  s=u^(-1),  t=u^3*c-u^2=u^2*v,  z=(u^2*v)^(-1).
```
Then `t,st,s^2*t,c` become `u^2*v, u*v, v, c`, respectively. Thus every
member of `I`, in particular `P,Q`, is a polynomial in `C[u,c]`.
Define the chart Wronskian polynomial

```text
H(u,c)=k*P_c*Q-h*P*Q_c in C[u,c],
```
where `c`-derivatives hold `u` fixed.

## Exact transition law

At fixed `u` (equivalently fixed `s`), `dt/dc=u^3` and hence
`dz/dc=-u^3*z^2`. Since `A=P/t^p`, `B=Q/t^q`, the terms from
 differentiating the normalizing powers of `t` cancel because `kp=hq`:

```text
k*A_c*B-h*A*B_c = t^(-(p+q))*H.
```
The chain rule therefore gives the strict Wronskian transition

```text
Omega = -u^(-3)*z^(-2)*(k*A_c*B-h*A*B_c)
       = -u^(-3)*t^(2-p-q)*H
       = -u^(-3)*t^(1-N)*H.                                (13)
```
Using `Xi=t^(D-1)*Omega` and `epsilon=N-D`, this is equivalently

```text
Xi(u^(-1),(u^2*v)^(-1))
       = -u^(-3)*t^(-epsilon)*H
       = -u^(-3-2*epsilon)*v^(-epsilon)*H.                  (14)
```
These are equalities in `C(u,c)`, with no omitted lower coefficients or
specialization divisions. The chart Jacobian also transforms as

```text
J_(u,c)(P,Q)=det(d(s,t)/d(u,c))*J_(s,t)(P,Q)=-u*kappa,
```
since `det(d(s,t)/d(u,c))=-u`. This confirms that the nonconstant factor
in (13) is a coordinate effect, not a change to the source map.

The polynomial `H` is nonzero: otherwise (14) would make `Xi` zero, contrary
to its reviewed nonzero endpoint coefficient. Equation (14) is the full
transition factor. In particular, `Xi` is not a polynomial in `C[u,c]` in
general, and even where cancellations make it regular, its definition still
uses the chosen `s,z` normalization. The polynomial `H` is the chart
Wronskian numerator; the normalized `Xi` is not an intrinsic regular
function on the selected affine chart.

## Affine and infinity divisors

Writing `div(H)` for the principal divisor of the nonzero chart polynomial,
(14) gives the exact divisor identity on `Spec C[u,c]`:

```text
div(Xi|chart) = div(H) - (3+2*epsilon)*V(u) - epsilon*V(v),
                    v=uc-1.                                (15)
```
Thus the only possible affine chart poles are the base-boundary divisor
`u=0` (the `s=infinity` boundary) and the divisor `v=0` (equivalently
`t=0`, where `z=infinity`). Their actual pole orders are reduced precisely
by the multiplicities of `H` along those divisors:

```text
pole_u = max(0, 3+2*epsilon - ord_(u)(H)),
pole_v = max(0, epsilon - ord_(v)(H)).
```
The two divisors do not meet in this affine chart (`v=-1` on `u=0`). No
claim that either cancellation occurs is needed for (15).

For the fiber infinity `c=infinity` over a generic `u!=0`, let
`m=deg_c(H)`. The leading `c`-terms of `kP_cQ-hPQ_c` cancel because
`kp=hq`; hence `m<=p+q-2=N-1`. Since `t=u^3c-u^2` has a simple pole at
`c=infinity`, formula (14) has order `epsilon-m` there (positive means a
zero, negative a pole). In particular its pole order is at most

```text
max(0,m-epsilon) <= max(0,N-1-epsilon)=D-1.                 (16)
```
This is the `z=0` end of the original normalization, and is separate from
the affine `v=0` pole. Equations (15)--(16) account for the chart affine
boundary and fiber infinity; they show why the polynomiality of `Xi` in
`C[s,z]` does not transport as polynomiality or regular-section status in
`C[u,c]`.

## Content transport and scope

A polynomial factor `chi(s)` dividing every `z`-coefficient of `Xi` pulls
back to `chi(1/u)`. For each content root `s0!=0`, its one-output-zero fibre
appears at `u=1/s0`, disjoint from `u=0`, with multiplicity one. A possible
root `s0=0` is at `u=infinity` and lies outside this affine reciprocal chart;
it is not silently included in the finite-`u` divisor statement. Formula
(14) multiplies the pulled-back content by the explicit chart transition and
by `H`; it does not turn it into a unit or remove the represented one-zero
fibres. More precisely, content is taken in the `z`-polynomial over `C[s]`,
whereas `H` is a `c`-polynomial over `C[u]`;
these coefficient gcds are not identified by a coordinate-free content
operation. Only the rational identity and divisor formula above are
asserted.

This proves a complete transition law and a coordinate-pole obstruction to
treating the proposed normalized factor as an intrinsic regular section on
the selected chart. It does not establish that any displayed possible pole
is present for every pair, nor that `H` is a section of a specified line
bundle on a compactification. It neither excludes nor constructs a strict
pair, does not close the full common-power/Jacobian/membership system, and
makes no chart-admission, `q_chart>1`, literal-integrality, W16, or JC2
claim. The unresolved one-output-zero fibres and the full coefficient system
remain exactly as in the reviewed vertical-content result.
