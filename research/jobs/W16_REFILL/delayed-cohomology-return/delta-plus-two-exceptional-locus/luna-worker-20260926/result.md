# What the endpoint factors say about affine critical points

**Disposition:** precise remaining bridge; no source exclusion. With the
actual same-source pencil member and exact Jacobian, an off-endpoint zero of a
divided resultant is exactly an affine critical point over one exceptional
target node. The all-row degree and endpoint bounds do not force such a zero;
constant divided factors remain compatible with every consequence currently
derived from the membership rows.

Retain the frozen hypotheses: one finite pair `P,Q` in
`I=C[s,t] intersect C[u,c]`, `J(P,Q)=kappa!=0`, all power/Jacobian and
membership rows, and the unchanged endpoints. In particular keep the actual
polynomial

```text
H=Q^2-P^3-P in I,
deg_t(P,Q,H)=(2d,3d,d+1),
lc_t(H)=-kappa*s^(d+2)*(s-1)^d.
```

For `27h_±^2+4=0`, set `r_±=-3h_±/2` and
`D_±(s)=Res_t(Q,P-r_±)` with the fixed degrees `3d,2d`. The exact same-pair
identities give

```text
H-h_± = Q^2-(P-r_±)^2(P-3h_±),
(H_s,H_t)=(Q,3P^2+1),
3P^2+1=3(P-r_+)(P-r_-),
Res_t(Q,3P^2+1)=3^(3d) D_+ D_-.
```

Because `J(P-r_±,Q)=kappa` is a unit, each affine scheme
`V(Q,P-r_±)` is reduced and zero-dimensional. At any `s0` outside `{0,1}`
the leading coefficients `R^3,R^2` are nonzero, so the fixed-degree
resultant criterion is exact:

```text
D_±(s0)=0  iff  there is an affine t0 with
               Q(s0,t0)=0 and P(s0,t0)=r_±.
```

Neither `D_±` is identically zero: a common factor of `Q` and `P-r_±` would
give a curve on which their two gradients are dependent, contradicting the
constant nonzero Jacobian. Thus the residual factors `E_±` are nonzero
polynomials.

Thus an off-endpoint root is precisely a preimage of the corresponding
exceptional target node, and hence an affine critical point of `H`. Roots at
`s=0,1` remain ambiguous because the fixed-degree resultants also count the
common projective root at infinity caused by degree loss.

The complete literal membership rows give
`deg_s D_±<=24d^2`; the forced endpoint valuation sharpens the factorization
to

```text
D_± = s^(2d+2) (s-1)^(2d-2) E_±(s),
deg E_± <= 24d^2-4d.
```

These are upper bounds on `E_±`, with no positive lower degree. The exact
critical identity specifies only their product as the resultant of
`(H_s,H_t)`; it gives no further degree or root lower bound for either
factor. The actual `H` equations show that any critical point must lie over
one of the two nodes and be an ordinary node of its fibre. They do not show
that either node is attained. In particular `E_±` constant would put every
possible affine preimage over `s=0` or `s=1`; the endpoint factors alone do
not distinguish such a preimage from the projective degree-loss roots.

I found no additional consequence of the lower membership rows or the full
power/Jacobian identities that rules out this constant-factor case or forces
an off-endpoint zero. The residue equation and the source cut
`A1=(R/(s(s-1)))U`, `deg U<=3d`, leave a nonempty exceptional locus, so another
linear residue cut does not supply that bridge. The formal/rational mate has
a retained pole and is not an element of the required source ring; the
all-power zero-J control lacks the invertible differential. Neither is used
here as a witness that constant factors are realized.

The remaining implication is an all-row same-pair identity that either
excludes `E_±` constant (or roots only at the endpoints), or a proof that an
endpoint resultant zero comes from an affine common root rather than the
shared root at infinity. Conversely, an explicit terminating source pair
with all original rows would settle realizability. This result establishes
neither such a pair nor an affine critical point, and makes no q-transfer.
