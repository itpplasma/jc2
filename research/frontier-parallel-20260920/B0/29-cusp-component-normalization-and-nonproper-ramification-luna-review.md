# Independent Luna review: B0/29 cusp-component ramification

20 September 2026.  This review audits the normalization and ramification
control only.  B0 and the unrestricted JC2 claim remain open; no PLAN, graph,
or route-ledger file was changed.

## Frozen inputs

- Base: `main@a2a8a05e6848747e8ab4f3df48cbad165dd28c7d`.
- Packet SHA256:
  `beb847a77099ef7f1b03f844b5c1d10b9b6414be18461a09763b177a623f2625`.
- Packet 25 SHA256:
  `e38d9564c993919dbc953243960711072e9b8345185318503481520b632c4cd7`.
- Packet 26 SHA256:
  `c51e4fa16f7c68e97effbd4d788b63fd190200d0faa93dff3020bbcf6379ae63`.
- Finite-normalization boundary input (`docs/proof.md`) SHA256:
  `fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534`.

No checker is supplied; this is a proof audit.

## Verdict

**PASS WITH SCOPE.**  The stated componentwise result is correct under the
packet's Keller hypotheses, the centered target point being in the finite
étale open, and the standard closedness/purity facts for the actual finite
normalization.  No fatal algebraic gap was found in the parameter, affine
étale, finite-cover, or Riemann--Hurwitz steps.

For an irreducible component `C_i` of
`Q^r-beta^r P^s=0`, write `q=Q/beta` and choose `ar+bs=1`.  In the component
function field, `z=P^a q^b` satisfies `z^r=P` and `z^s=q`.  The monic equation
`z^r-P=0` puts `z` in the affine normalization, and the projective
normalization therefore has a finite map to `P^1_z` whose degree is the
residue degree `f_i`.

At an affine point with `z!=0`, the target cusp is smooth and the étale
Keller map identifies the pulled-back branch étale-locally.  At `z=0`, the
chosen target origin is in the finite étale open, so completed local rings
identify the source branch with `q^r-p^s=0`; its normalization parameter is
`z` and has index one.  Thus all affine points are unramified for the
component map.

The only input needed for the degree sum `sum_i f_i=mu` is that the target
cusp is not contained in the actual nonproper set.  The centered origin is
outside that closed set, so irreducibility of the cusp gives precisely this
condition; consequently its generic point lies in the finite étale locus and
all `mu` generic sheets occur among the affine components.  This dependency
should remain explicit when the packet is consumed, but it is available from
packets 25--26 and the finite-normalization record.

If a component has no projective boundary point over a finite `z`-value, its
affine normalization is exactly the inverse image of `A^1_z` under the finite
projective map.  The restriction is therefore a connected finite étale cover
of `A^1_C`, hence degree one.  Contrapositively, `f_i>1` gives a finite
boundary point.  Since affine normalization contains every point where the
source coordinates are finite, such a projective boundary point is an
escaping source branch and its finite target value lies in the actual
nonproper set.  The centered origin excludes the value `z=0`.

With `X(P)=rP`, differentiation of `P=z^r` gives the exact rational identity
`X(z)=z`.  The local expansions in the packet then correctly show that a
finite ramification index `e>1` produces a pole of the lifted field, while
the points over zero and infinity have the stated regular local behavior.
Riemann--Hurwitz for the degree-`f_i` map gives

`R_fin,i = 2g_i-2+f_i+n_inf,i`,

because the total contribution over infinity is `f_i-n_inf,i`.  Since
`g_i>=0` and `n_inf,i>=1`, this yields `R_fin,i>=f_i-1`; summing gives
`R_fin,total>=mu-#components`.  Unramified finite missing points are not
silently counted as ramification, which is essential and is handled correctly.

## First unsupported bridge and scope

The first unsupported bridge is the proposed *next consumer*: bounding the
finite intersection/contact capacity of the actual nonproper set `A_F` with
the target cusp strongly enough to contradict
`R_fin,total >= mu-#components`, or eliminating the remaining all-`f_i=1`
branch.  Packet 29 does not claim either conclusion.  In particular it does
not turn `mu>1` into an `f_i>1` component, and it does not itself prove B0,
automorphy, Keller, or JC2.

Recommended precision when integrating: state explicitly that
`sum_i f_i=mu` uses `origin notin A_F` plus closedness of `A_F`, and that the
finite-cover argument uses the equality of the affine normalization with
`z^{-1}(A^1)` under the “no finite boundary value” hypothesis.  These are
clarifications, not substantive repairs.
