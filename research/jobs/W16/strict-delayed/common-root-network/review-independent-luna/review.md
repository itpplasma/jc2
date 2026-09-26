# Independent proof audit: W16 common-root network

**VERDICT: PASS WITH SCOPE.** The all-order recurrence, its global solvability
criterion, the first forced Kummer exactness condition, and the degree-at-most
`3d` profile classification are supported as stated. The global test couples
all roots and infinity through one rational differential. It excludes
additional profiles beyond residue checks, while exactness-passing profiles
remain open under the same-pair Jacobian and membership equations.

## Freeze and review identity

This is an independent GPT-6 proof audit, not a Luna model run. I reviewed the
existing packet without editing its `result.md`, `candidate.patch`, or
`freeze.json`.

- Frozen base `7c5a216578e7f41fe57226079e6d3c55d95c809a` exists and is an
  ancestor of current `HEAD` (`638e6689db33b17fec5a14e9947e5e32feec6b5d`).
- Result SHA-256 matches `ef71071760133d0ecb0517e8a8a8a91ffd6420959cdf7d718438dae540194a4a`.
- Candidate patch SHA-256 matches
  `f48bbf3789abccf1fed621f6a3c479b3f1a9f3a74eb417a32d3f3c5426df893e`.
- Fifteen of seventeen frozen input file hashes match the present files. The
  two exceptions are `docs/queue/w16.yaml` and `docs/proof-graph.yaml`, whose
  frozen working-tree hashes differ from their current versions after later
  commits. The freeze's base blob IDs for both files match the stated base
  commit. The other fifteen input hashes, including the strict-residual result
  and review and the independent Kummer-exactness result and review, match.
  The shared-doc patch bytes named by the freeze are not present for direct
  rehashing; those documents are contextual and not used in the derivation
  below.

## Reviewed scope and reconstruction

Assume the fixed selected `q_chart=1,n=3,beta=s` carrier, the strict-residual
hypotheses, `P,Q in I`, `J(P,Q)=kappa in C*`, the common leading forms, and
`deg_s(R)<=3d`. Write `P=t^p A(s,z)`, `Q=t^q B(s,z)`,
`W=Q^h-lambda*P^k=t^w G(s,z)`, and `z=t^-1`. The power identity is exactly
`B^h-lambda*A^k=z^D G`. From `J(P,W)=h*kappa*Q^(h-1)`, using
`F_t=t^(n-1)(nC-zC_z)`, I recover

```text
A_s*(wG-zG_z)-(pA-zA_z)*G_s = h*kappa*z^delta*B^(h-1).
```

Dividing by `A*G` and setting
`U=log(G/G_0)-(w/p)log(A/A_0)` gives the displayed first-order PDE. With
`a=log(A/A_0)`, `U=sum u_l z^l`, and `a=sum a_i z^i`, its coefficient at
`z^l` is

```text
p*u_l' + l*(A_0'/A_0)*u_l
 = sum_(i=1)^(l-1) (i*a_i*u_(l-i)'-(l-i)*a_i'*u_(l-i))
   - h*kappa*[z^l](z^delta*B^(h-1)/(A*G)).
```

The convolution and source term have the stated signs and indices. The
characteristic coordinate `theta=z*A^(-1/p)` is invariant under the
displayed vector field, whose `s` coefficient has constant term `p`; it
therefore gives constant coefficients below order `delta` and the stated
first forced coefficient. Field membership follows because the formal
inverse coefficients use only rational functions of `s` and `A_0^(1/p)`,
with `A_0^(1/p)` a constant multiple of `R^(1/d)`.

For each fixed lower array, `mu_l=V^(l/rho)` satisfies
`mu_l'/mu_l=(l/rho)V'/V`. Thus the rational coefficient equation is
equivalent to `d(mu_l*u_l)=mu_l*Theta_l/p ds` in
`K_l=C(s,mu_l)`. The extension is cyclic; projecting any primitive to the
character of `mu_l` gives a primitive of the form `mu_l` times a rational
function. Hence exactness in that one field is necessary and sufficient for
that coefficient equation. The residues must vanish at every place above
every root and infinity, for this same `Theta_l`. When `mu_l` is rational,
the base is `P^1` and vanishing residues at every pole, including infinity,
is sufficient. On positive-genus covers zero residues alone are only
necessary; the packet correctly retains the period/exactness condition.

At order `delta`, the moving-coordinate equation gives
`p*C_delta'=c*R^(-1/d)` with `c!=0`. Since `C_delta` belongs to
`C(s,R^(1/d))`, this forces `ds/R^(1/d)` to be exact there. Reducing to
`K=C(s,S^(1/e))` and projecting to the `S^(-1/e)` character yields
`S*g'+((e-1)/e)S'*g=1`. With `H=Sg`, a rational solution has no finite
poles, and at each root `a_i` it must satisfy
`H(a_i)=0` and `(1-nu_i/e)H'(a_i)=1`. The degree-at-most-`3e` classification
then follows from the degree of `H`: for at least two roots it must be 2 or
3, giving exactly the listed two-root and three-root cases. The one-root
formula and the no-root case also check directly. Strict leading divisibility
is separately retained.

## Global obstruction and controls

The squarefree quartic profile for `d=2` is a useful obstruction beyond
rootwise residues: all finite and infinite residues of `ds/sqrt(R)` vanish,
but the genus-one differential is nonzero holomorphic and cannot be exact;
the polynomial equation gives the same exclusion. This profile is compatible
with strict leading arithmetic, for example `h=2,k=3,w=6`, where `rho=2`.
The exactness-passing profile `d=2,R=s^3(s-1)` is correctly retained: its
equation has `g=2/s^2`, and the displayed power-identity control has every
membership row but Jacobian zero. It is not promoted to a Keller pair. The
positive-genus `d=4` example also satisfies its stated polynomial equation.

**FIRST BAD BRIDGE: none in the stated necessary-condition result.** No
per-root integration constants are chosen independently: the same
`Theta_l`, one global integrating factor, all places above the roots, and all
places above infinity govern each coefficient. The exactness classification
does not solve or exclude the remaining simultaneous polynomial system.

## Surviving suffix and scope limits

- The common-root residue/exactness filter and the listed profile exclusions
  survive under the selected-carrier hypotheses.
- Exactness-passing profiles still require one common array satisfying every
  coefficient of the power identity and Jacobian identities and every literal
  `I`-membership row.
- No full pair with nonzero constant Jacobian, chart admission, `q>1` transfer,
  literal `C[P,Q]` integrality, W16, or unrestricted JC2 conclusion follows.

No unnecessary dependency was found in the coefficient derivation: the
recurrence uses the exact selected-carrier Jacobian identity, while the
profile classification uses the forced Kummer exactness equation and the
degree bound. Reopen the remaining route only with a uniform incompatibility
for a surviving profile under the same full array, or a full pair satisfying
all identities and membership rows.
