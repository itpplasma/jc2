# Full-support root-strata test: precise block

26 September 2026. Consumer `W16_INTEGRALITY`. This capsule's requested
same-array test reaches a precise block: endpoint and membership data do not
decide full-array feasibility, and the existing exact controls do not join to
an admissible nonzero-J pair. No all-strata exclusion or full-array solution
is established.

## System retained

Fix one pair `P,Q` in `I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, with
`W=Q^h-lambda*P^k`, `p=dh`, `q=dk`, `w=d(hk-h-k)+2`, coprime `h,k>=2`,
and the prescribed nonzero top coefficients. All coefficients belong to this
same finite pair. Retain exact support `deg_t W=w`, every coefficient row of
`Q^h-lambda*P^k=t^wG`, and every literal `H^P_j,H^Q_j` row.

For `P=sum a_j t^j`, `Q=sum b_j t^j`, full q=1 support plus the exact
constant-Jacobian condition is equivalent to

```text
C0 = a0'*b1-a1'*b0 = kappa in C*,
C1 = 2*a0'*b2+a1'*b1-a1*b1'-2*a2*b0 = 0.
```

The reversed endpoint is dependent by
`J(P,Q^h-lambda*P^k)=h Q^(h-1)J(P,Q)` and yields no new separator. At the
bottom, with `f=a0,g=b0,u=a1,v=b1,r=g^h-lambda*f^k` and the actual
coefficient `z=[t]W=G_(w-1)`, the exact rows include

```text
z = h*g^(h-1)*v-lambda*k*f^(k-1)*u,
f'*v-u*g' = kappa,
f'*z-u*r' = h*kappa*g^(h-1),
g'*z-v*r' = lambda*k*kappa*f^(k-1).
```

In particular `z` is not zero by support; membership gives `deg_s z<=w+2`.
The resulting divisibilities by `r'` retain their corrected numerators
`f'*z-h*kappa*g^(h-1)` and `g'*z-lambda*k*kappa*f^(k-1)`.

## Root strata and controls

On the saturated linear-C locus
`h*f*g'-k*g*f'=ell*(s-xi)`, `ell!=0`, the root classification separates:

* If `gcd(f,g)=s-xi`, both have a simple common root there, `ord_xi(r)=min(h,k)`,
  and all other roots of `f,g,r` are simple. The corrected divisibilities
  force `z=0 mod (s-xi)^(min(h,k)-1)`; this local condition gives no
  contradiction to `C0,C1` or the higher rows.
* If `f,g` are coprime, they and `r` are squarefree except possibly one
  double root at `xi`. For a double root of `r`, endpoint evaluation forces
  `f'(xi),g'(xi),z(xi)` nonzero. A double root of `f` or `g` instead forces
  `r'(xi)!=0`. The all-simple case retains divisibility by the full actual
  `r'`. None is excluded by these endpoint consequences.

The exact endpoint/member control in
`astra-xhigh-20260926T013522Z/verify_endpoint.py` has `C0=1`, linear bottom
Wronskian, prescribed top endpoints, and all literal membership rows, but
its same-pair power defect has degree 16 while the target is degree 5 in the
`(d,h,k)=(3,2,3)` profile. It disproves automatic lifting from endpoint jets
and membership to support. A separate control has full support and membership
but `C0=0`; joining those controls would change the pair. These controls
therefore leave the requested simultaneous system undecided.

The next decisive result must either provide one exact finite pair satisfying
all power, Jacobian, endpoint, and literal membership rows with `kappa!=0`,
or eliminate the complete arrays separately on the shared-simple-root and
coprime/possible-double-root strata. Prefixes, endpoint witnesses with the
wrong support degree, or separate control arrays cannot decide it. No q>1
transfer, source admission, literal-ring integrality, W16 closure, or JC2
conclusion follows.

Freeze provenance: base commit `cad573c12911ab688aa21afc9cea734e9539237a`.
The artifact-only patch digest is recorded with the worker handoff.
