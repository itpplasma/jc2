# Independent proof audit: W16 strict-degree residual

**VERDICT: PASS WITH SCOPE.** The exact coefficient characterization and
the displayed first-order consequences pass. They do not exclude or construct
a full pair in the strict residual.

## Reviewer and freeze

This is a fresh independent reconstruction by the current GPT-6 agent. The
interface exposed no callable Luna Low route, so this record does not claim a
Luna Low run; obtain that model-specific review separately if it is required.

- Candidate result SHA-256:
  `22bc4a8f53e8527ce1f03e51f457ff024066246e6080b2a30bfb592742f4fd8f`.
- Candidate patch SHA-256:
  `09741307476412eeaf08f7e00aa45bfecbf12e6a57631432dcaadce0b93285c7`.
- The result's Git blob hash matches the new-file blob in the patch.
- Frozen base `8c323cc2c1ef730da32a274d1510796bc0b1d03d` exists.
- The terminal-keyform, exact-Jacobian-keyform, and two-chart source/review
  hashes checked against `freeze.json` match. `PLAN.md` and
  `docs/proof-graph.yaml` have since changed from their task-start hashes, as
  the freeze manifest records; those files are not used in the coefficient
  derivation audited here.

## Reviewed scope and evidence

Assume the packet's selected carrier and its hypotheses: `P,Q in I`,
`J(P,Q)=kappa != 0`, the specified reduced leading forms,
`p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`, and strict
`d(hk-h-k)+1 < w < dhk`. I checked the result and the cited terminal-keyform
review at their frozen hashes. No chart admission or transfer is supplied.

Write `P=t^p A(s,z)`, `Q=t^q B(s,z)`, `W=t^w G(s,z)`, `z=t^-1`.
Then `W=Q^h-lambda P^k` gives exactly

```text
B^h-lambda*A^k=z^D G,  D=dhk-w.
```

Using `F_t=t^(n-1)(nC-zC_z)` for `F=t^n C(s,z)`,
`J(P,W)=h*kappa*Q^(h-1)` becomes

```text
A_s*(wG-zG_z)-(pA-zA_z)*G_s
    = h*kappa*z^delta*B^(h-1),
delta=w-(d(hk-h-k)+1).
```

The exponent follows from `p+w-1-(h-1)q=delta`; hence
`D+delta=d(h+k)-1`. Since `B_0=beta*r^k` is nonzero, the left side has
order exactly `delta` in `z`. Expanding its coefficient at order `r` gives

```text
E_r=sum_(i+j=r)((w-j)A_i'G_j-(p-i)A_iG_j').
```

Thus `E_r=0` for `r<delta`, and `E_delta=h*kappa*B_0^(h-1)`.

At `r=0`, `w*A_0'*G_0-p*A_0*G_0'=0`, equivalent to
`(G_0^p/A_0^w)'=0`. With `g=gcd(p,w)`, coprimality of `p/g,w/g` and
unique factorization in `C[s]` give
`A_0=a*V^(p/g)`, `G_0=b*V^(w/g)`. Since
`A_0=alpha*r^h`, this yields `deg(V)=g*deg(r)/d` and
`deg(G_0)=w*deg(r)/d<=3w`; the divisibility and degree conclusions pass.
Also, `A_0` is a `p`th power exactly when `r` is a `d`th power up to a
nonzero scalar.

For `delta>=2`, the `r=1` equation is homogeneous. Setting
`X=G_1/G_0`, `Y=A_1/A_0`, and `Z=X-(w/p)Y` reduces it to
`pZ'+(A_0'/A_0)Z=0`. Every rational solution is
`Z=C*A_0^(-1/p)`; if `A_0` is not a `p`th power, rationality forces `C=0`.
If `delta=1`, the coefficient is instead
`E_1=h*kappa*B_0^(h-1)`, giving the stated inhomogeneous equation with the
negative right-hand sign. No homogeneous conclusion is available then.

For membership, `t=u^3c-u^2` gives the coefficient of `c^j` in
`F(1/u,u^3c-u^2)` as

```text
H_j(u)=sum_(i=j)^D (-1)^(i-j) binom(i,j) u^(2i+j) f_i(1/u).
```

Thus `F in I=S intersect T` iff every `H_j` is in `C[u]`. The cases `j=D`
and `j=D-1` give respectively `deg(f_D)<=3D` and
`deg(s^2*f_(D-1)-D*f_D)<=3D-1`. Applied to `P` and `W`, these produce the
stated `R_P`, `R_W` bounds and identity (4). The rational `Z` conclusion
and its distinction between `delta>=2` and `delta=1` are consistent with
these exact membership identities; they do not force a contradiction.

## First bad bridge and surviving suffix

**First bad bridge: none in the stated characterization.** Equations (1),
(2), and all membership equations are necessary and sufficient for the
strict-case pair within the fixed carrier and leading-form hypotheses. The
common-power factorization, next-coefficient equation, and first membership
conditions are valid consequences. The coefficient-only example is properly
marked as not satisfying the full system.

The result is a characterization, not an exclusion: no contradiction from
the full coupled system, and no exact pair, is provided. The terminal-keyform
source's actual-chart admission gap and other transfer gaps remain open.

## Nonclaims and reopening condition

- No strict-case exclusion or construction of a full `P,Q` pair.
- No actual normalizer-chart admission, literal `C[P,Q]`-integrality,
  target-only descent, `q>1` transfer, or unrestricted JC2 conclusion.
- Reopen the strict residual only with an audited consequence of the full
  all-degree system plus all `I`-membership equations, or a full exact pair.
  A Luna Low audit remains outstanding if the controller requires that
  specific review route.
