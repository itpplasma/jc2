# W16 equality lower equations and exact membership fragment

24 September 2026. Conditional coefficient characterization in the selected
`q=1,n=3,beta=s` chart. This packet closes no source-pair branch; it identifies
the exact remaining identity after coupling the first two lower Jacobian
orders to the first three chart-membership rows.

## Scope and frozen inputs

Use

```text
S=C[s,t], T=C[u,c], u=1/s, c=s^3*t+s,
I=S intersect T=C[t,st,s^2*t,c].
```

Assume the reviewed terminal-keyform hypotheses `P,Q in I`,
`J_(s,t)(P,Q)=kappa in C*`, `p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`,
`in_t(P)=alpha*(r*t^d)^h`, `in_t(Q)=beta*(r*t^d)^k`, and
`deg_s(r)<=3d`. Put `lambda=beta^h/alpha^k`,
`W=Q^h-lambda*P^k`, and `L=hk-h-k`. Restrict to lower-bound equality
`w=deg_t(W)=dL+1`.

The reviewed equality-residual dispute audit confirms the one-root form for
`0<M=deg_s(r)<d`; it corrects the earlier Luna Low objection by using
`deg(r^(L+1))=M(L+1)`. The two cases used below are therefore:

```text
M=0: r=a in C*, gamma=[t^w]W has gamma'=-(C/d)*a^L, C=kappa*beta^(h-1)/alpha;
0<M<d: r=a*(s-s0)^M, gamma=b*(s-s0)^(ML+1), b=C*a^L/(M-d).
```

No actual-chart admission or transfer beyond this conditional q=1 coefficient
carrier is used.

- **Source:** `research/coord-20260924/queue/w16/terminal-keyform/result.md`
  and its independent review.
- **Equality premise:** `research/coord-20260924/queue/w16/equality-residual/result.md`,
  reconciled with the later independent audit in
  `research/coord-20260924/queue/w16/equality-dispute/review.md`.
- **Neighboring strict case:** the reviewed coefficient system in
  `research/coord-20260924/queue/w16/strict-residual/result.md` was inspected
  for scope; this packet treats equality only.
- **Consumer:** `W16_INTEGRALITY`, downstream conditional coefficient
  algebra. The owned output is this additive packet directory.

## Exact lower Jacobian equations

Write descending coefficient series

```text
P=t^p A(z), Q=t^q B(z), W=t^w G(z), z=t^(-1),
A(z)=sum_(i>=0) a_i(s)z^i,
B(z)=sum_(i>=0) b_i(s)z^i,
G(z)=sum_(i>=0) g_i(s)z^i.
```

Here `a_0=[t^p]P`, `a_1=[t^(p-1)]P`, and similarly for `b_i,g_i`.
Since `p+w-1=q(h-1)` and `q+w-1=p(k-1)`, the identities
`J(P,W)=h*kappa*Q^(h-1)` and
`J(Q,W)=lambda*k*kappa*P^(k-1)` give, for every `n>=0`,

```text
sum_(i+j=n) ((w-j)*a_i'*g_j-(p-i)*a_i*g_j')
    = h*kappa*[z^n]B(z)^(h-1),
sum_(i+j=n) ((w-j)*b_i'*g_j-(q-i)*b_i*g_j')
    = lambda*k*kappa*[z^n]A(z)^(k-1).
```

In particular, the first two lower orders are the exact coupled equations

```text
(w-1)*a_0'*g_1-p*a_0*g_1' + w*a_1'*g_0-(p-1)*a_1*g_0'
    = h*kappa*(h-1)*b_0^(h-2)*b_1,

(w-2)*a_0'*g_2-p*a_0*g_2'
 +(w-1)*a_1'*g_1-(p-1)*a_1*g_1'
 +w*a_2'*g_0-(p-2)*a_2*g_0'
    = h*kappa*[z^2]B(z)^(h-1),
```

For `h>=3`, the second right side expands to
`h*kappa*((h-1)*b_0^(h-2)*b_2+binom(h-1,2)*b_0^(h-3)*b_1^2)`; for `h=2` it
is `2*kappa*b_2`. The symmetric equations follow from the second displayed
all-order formula; thus these are not equations for free coefficients of
`W` alone.

## Exact first membership rows

For `F=sum_(i=0)^D f_i(s)t^i`, exact common-chart membership is equivalent to
polynomiality in `u` of every

```text
H_j(u)=sum_(i=j)^D (-1)^(i-j)*binom(i,j)*u^(2*i+j)*f_i(1/u).
```

Using descending coefficients `f_0=[t^D]F`, `f_1=[t^(D-1)]F`,
`f_2=[t^(D-2)]F`, the first three rows are

```text
H_D   = u^(3D)*f_0(1/u),
H_(D-1) = u^(3D-3)*f_1(1/u)-D*u^(3D-1)*f_0(1/u),
H_(D-2) = u^(3D-6)*f_2(1/u)
          -(D-1)*u^(3D-4)*f_1(1/u)
          +binom(D,2)*u^(3D-2)*f_0(1/u).
```

When `D>=2` and `deg_s(f_0)<=2D`, `H_D` is polynomial and `H_(D-1)` is
polynomial exactly when `deg_s(f_1)<=3D-3`. Given that row, `H_(D-2)` is
polynomial exactly when

```text
deg_s(f_2)<=3D-5,
[s^(3D-5)]f_2=(D-1)*[s^(3D-3)]f_1.
```

The last equality cancels the only possible negative power `u^(-1)`; all
lower powers would otherwise have no partner. This explicitly couples two
successive lower membership rows. It applies to `P`, `Q`, and `W` with
`D=p,q,w`, respectively. It is stronger than retaining only the separate
`3D-1` bound on the first lower coefficient.

## Fragment control and its exact limit

For either equality case above, form the leading-term triple

```text
P0=alpha*r^h*t^p, Q0=beta*r^k*t^q, W0=gamma*t^w.
```

All three polynomials belong to the exact intersection `I`, not merely to
`S`: their coefficient degrees are at most twice their respective
`t`-degrees. Indeed, each monomial `s^e*t^D`, `0<=e<=2D`, is in `I`, using
`(st)^e*t^(D-e)` for `e<=D` and
`(s^2*t)^(e-D)*(st)^(2D-e)` for `D<e<=2D`. For `M=0`, the degrees are
`0,0,1`; for `0<M<d`, they are `hM<p`, `kM<q`, and `ML+1<w`.

The reviewed top differential equation gives exact identities for this
control triple:

```text
J(P0,W0)=h*kappa*Q0^(h-1),
J(Q0,W0)=lambda*k*kappa*P0^(k-1).
```

They hold as full polynomial identities, so all lower Jacobian coefficients
vanish consistently on both sides; in particular the `n=1,2` equations above
and every displayed `H_D,H_(D-1),H_(D-2)` row are satisfied. This includes
the `h,k>=3` branch. When `M>0` in a degree-two branch, the previously
reviewed conditions `b_1(s0)=0` (`h=2`) or `a_1(s0)=0` (`k=2`) are also
compatible; the control sets both to zero.

This is only a **fragment control**, not a source-compatible residual pair.
It fails the indispensable full relation

```text
W=Q^h-lambda*P^k,
equivalently B(z)^h-lambda*A(z)^k=z^(p+q-1)*G(z),
```

because `Q0^h-lambda*P0^k=0` while `W0` is nonzero. The exact gap is therefore
not another membership or Jacobian coefficient among the tested rows: it is
to couple the nonzero coefficient `G_0=gamma` at loss `p+q-1` to the deep
coefficients of `A` and `B` through the full power-cancellation identity.
The first two lower Jacobian orders and the first three exact membership rows
alone cannot exclude either `M=0` or `0<M<d, h,k>=3`.

## Disposition

- **Characterized:** the first two lower Jacobian orders and the first three
  exact membership rows, together with a concrete compatible fragment control
  in both the `M=0` and positive one-root cases.
- **No coefficient branch of full source candidates is closed.** The
  `M=0` residual and the `0<M<d, h,k>=3` residual remain open subject to the
  full `W` relation. Degree-two root vanishings remain necessary and
  compatible with membership.
- **Nonclaims:** no full `P,Q` pair, contradiction, normalizer admission,
  literal integrality, q>1 transfer, or unrestricted JC2 conclusion.
- **First falsifier:** evaluate `W0-(Q0^h-lambda*P0^k)`; it equals
  `gamma*t^w!=0`, exposing any attempt to promote this control to a pair.
- **Next test:** use the coefficient equations of
  `B^h-lambda*A^k=z^(p+q-1)G` at and beyond order `p+q-1` together with the
  remaining `H_j` rows; those equations first see the nonzero `gamma` and the
  deep coefficient tails absent from this fragment control.

No computational search or test was run; all statements are exact coefficient
identities. No `PLAN.md`, proof-graph, route-ledger, queue, commit, or push
change is included.
