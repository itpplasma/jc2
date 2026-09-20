# Independent Luna review: D0 reflection-odd asymmetric closure

20 September 2026. **PASS, with the explicit constructor scope below.** This
is a fresh audit of `06-reflection-odd-asymmetric-closure.md`, its D0/03
critical-equation dependency, the exact checker/receipt, and the named native
decoder context. It does not edit `PLAN.md`, `docs/proof-graph.yaml`, or
`docs/route-ledger.md`, and it makes no unrestricted Keller or JC2 claim.

## Frozen inputs

The exact synchronized base for this review is

    origin/main = main@719b07773b1656beddae88f5113436fe4abfda6e

The packet says that its live mathematical base was `33a38cdb`; the packet,
checker, and receipt below are frozen by their content hashes at the newer
base. Existing unrelated worktree changes were outside this review.

| input | SHA-256 |
|---|---|
| `research/frontier-parallel-20260920/D0/06-reflection-odd-asymmetric-closure.md` | `2a4ebc4f9411130157e114f80b8271feaf19124564150c904a0432c58de191b5` |
| `research/frontier-parallel-20260920/D0/03-rational-time-and-asymmetric-repair.md` | `d08ef9464d73ce8522ff7cea0bc2e9c111f2a7bc21056f75824d35b0827e26ca` |
| `research/frontier-parallel-20260920/D0/check_reflection_odd_asymmetric.py` | `41da882e45b402f0182d68e2552cd9dadf9ed26294ff2baa2a26fb1d31b17c92` |
| `research/frontier-parallel-20260920/D0/06-reflection-odd-asymmetric-closure-receipt.json` | `a09f974458b6fc093bef9da041f064296777bee6a8a8a0014b1340dd40b87482` |
| `research/frontier-parallel-20260920/D0/01-two-layer-critical-algebra.md` (decoder context) | `d41beb8a191f20aded136b50f5756bfc48ee2e1e728e5371c7fc36a1976dc5af` |
| `research/general-pq-carry-20260911/r14/c0-terminal-contract/review-late-constructors.md` (decoder review) | `35a7f5bef0df8a9331be682414a506d59e535a3b58ef27480d5a6b4c27e5df83` |
| `research/frontier-parallel-20260920/D0/04-maximal-native-ring-and-pseudoplane-lift.md` (native-scope context) | `da14d9c7dd9c79e67a54eb7f2514bdd0d6d8524804106244645221822c8a9f61` |
| `docs/proof-graph.yaml` (scope read only) | `3c846319fbf3162aff43df08a9ded785689eb5a246c6e90d57b73b88baf8141a` |

The packet names and supplies this exact checker. I replayed it from the
frozen tree:

    PYTHONDONTWRITEBYTECODE=1 python3 \
      research/frontier-parallel-20260920/D0/check_reflection_odd_asymmetric.py

It returned:

    {'status': 'PASS',
     'scope': 'b=2,3,4,5; lambda=mu=sigma=1',
     'records': [{'b': 2, 'q_order': 24, 'residual_degree': 42},
                 {'b': 3, 'q_order': 24, 'residual_degree': 53},
                 {'b': 4, 'q_order': 24, 'residual_degree': 64},
                 {'b': 5, 'q_order': 24, 'residual_degree': 75}]}

The receipt agrees with this output and with the checker hash. The checker is
only a finite control at `lambda=mu=sigma=1`; it is not the all-parameter
proof.

## Literal claim and critical equations

The packet works in the smooth surface

    B_2 = C[q,w,r]/(q^2*r-T),       T=w*(w-1),

with the literal polynomial

    F=q^8*r^6 + lambda*r + mu*q^b + sigma*(2*w-1),

where `b>=2` and `lambda,mu,sigma` are nonzero. On `q*T!=0`, substitute
`r=T/q^2` and write `z=2*w-1`, so `z^2=4*T+1`. Differentiating at fixed
`w` gives

    -q^5 F_q = 4*T^6 + 2*lambda*T*q^2 - b*mu*q^(b+4) = f_b.

Differentiating at fixed `q` gives

    q^4 F_w = z*(6*T^5 + lambda*q^2) + 2*sigma*q^4.

Squaring the latter with `z^2=4*T+1` gives exactly

    g=(4*T+1)*(6*T^5+lambda*q^2)^2 - 4*sigma^2*q^8.

Conversely, any common zero of `f_b,g` outside the origin has `q*T!=0`.
The factor `6*T^5+lambda*q^2` cannot vanish there because then `g` would be
`-4*sigma^2*q^8`. Define

    z=-2*sigma*q^4/(6*T^5+lambda*q^2),
    w=(z+1)/2,
    r=T/q^2.

Then `z^2=4*T+1`, hence `T=w(w-1)`, and the unsquared `F_w=0` is recovered.
Thus the displayed system is equivalent to a critical point on the legal
smooth chart, not merely a necessary squared condition.

## Projective homogenization and forbidden boundaries

For `d_b=max(6,b+4)`, the homogenizations are exactly

    f_b^h = 4*T^6*Z^(d_b-6)
            +2*lambda*T*q^2*Z^(d_b-3)
            -b*mu*q^(b+4)*Z^(d_b-b-4),

    g^h = (4*T+Z)*(6*T^5+lambda*q^2*Z^3)^2
          -4*sigma^2*q^8*Z^3.

Every term has the advertised degree, and setting `Z=1` returns `f_b,g`.
At infinity `g^h=144*T^11`, so a common point would have `T=0`; there
`f_b^h=-b*mu*q^(b+4)` is nonzero at the only possible projective point
`[q:0:0]`. Hence there is no common point at infinity.

On `q=0`, the restrictions are

    f_b^h=4*T^6*Z^(d_b-6),
    g^h=36*T^10*(4*T+Z),

and their only common projective point is `[0:0:1]`, the affine origin.
Likewise on `T=0`, the nonzero `mu` term forces `q=0`, so the only affine
boundary common zero is the same origin. Therefore any shared projective
component not already giving a legal point would have to lie at one of these
boundaries or at infinity, all of which have just been excluded. If a common
component exists, its generic point already proves the theorem with `q*T!=0`.

## Puiseux order and residual Bezout intersection

Assume now that `f_b,g` have no common projective component. At `q=0`, the
six roots of `f_b` at `T=0` split into five roots on the Newton edge

    T=c*q^(2/5)+higher,       4*c^5+2*lambda=0,

and one remaining root

    T=(b*mu/(2*lambda))*q^(b+2)+higher.

The five edge roots are distinct/simple because `lambda!=0`; `mu!=0`
ensures the last leading coefficient is nonzero. On every one of the first
five branches, `T^5` has order two and

    6*T^5+lambda*q^2=-2*lambda*q^2+higher,

so `g` has exact `q`-order four. On the last branch,
`6*T^5+lambda*q^2=lambda*q^2+higher`, again giving exact order four.
The leading coefficients cannot cancel because `lambda` and `sigma` are
nonzero. Since `f_b` and `g` are Weierstrass in `T` with constant nonzero
leading coefficients, summing the six branch orders gives

    ord_q Res_T(f_b,g)=5*4+4=24.

All roots of `f_b` over `q=0` are at `T=0`, so this is the local
intersection multiplicity at `[0:0:1]` in the no-common-component case.
Bezout gives total projective intersection number `11*d_b`; there are no
infinite or other boundary intersections. Since `d_b>=6`, the residual
intersection number is

    11*d_b-24 >= 66-24 = 42 > 0.

It therefore supplies another affine common zero, and the boundary analysis
makes it a legal `q*T!=0` solution. This validates the all-`b`, all-nonzero-
parameter projective argument; the checker only samples its finite controls.

## Native decoder

The native map from the frozen decoder context is

    D=1+x^2*y,  q=x*D,  w=D^2,
    r=2*y+x^2*y^2.

It satisfies `q^2*r=w*(w-1)` and

    J(q,w)=2*q^2,  J(q,r)=2*(2*w-1),  J(w,r)=4*r*q.

For a legal solution `(q_0,T_0)`, choose `z^2=1+4*T_0`,
`w_0=(z+1)/2`, then choose `D^2=w_0` and set

    x=q_0/D,
    y=(D-1)*D^2/q_0^2.

Because `q_0*T_0!=0`, both `D` and `D-1` are legitimate where used, and
direct substitution gives `D=1+x^2*y`, `q=q_0`, `w=w_0`, and
`r=T_0/q_0^2`. There are two finite lifts. Also `J(q,w)=2q_0^2!=0`, so
`(q,w)` are local coordinates at each lift. The reconstructed unsquared
critical equations give `dF=0`; consequently for `P=F(phi_2)/2`,
`dP=0` and `J(P,Q)=0` for every native polynomial `Q`, regardless of whether
`Q` descends from `B_2`. Thus the native no-mate consequence is valid.

## Verdict and boundary

`VERDICT: PASS` **for the displayed B_2 reflection-odd constructor and its
all-parameter projective-intersection closure.** No unsupported bridge remains
inside the homogenization, boundary, Puiseux, Bezout, or native-decoder
argument.

`REVIEWED SCOPE:` exact equations (1), their converse on `q*T!=0`; the
projective homogenization; no-infinity and no-boundary analysis; the origin
Puiseux resultant order 24; the residual Bezout count; the exact checker and
receipt; and the two-sheet native decoder lift.

`FIRST BAD BRIDGE:` an arbitrary minimal RNS/polynomial Keller source has not
been shown to reduce to this `B_2` chart and the exact profile
`q^8r^6+lambda*r+mu*q^b+sigma*(2w-1)`. This is a constructor closure, not a
universal source adapter.

`CONDITIONAL SUFFIX THAT SURVIVES:` every member of this explicitly
parameterized family has a legal surface critical point and therefore no
native polynomial constant-Jacobian mate; the checker supplies the stated
finite exact controls.

`NON-CLAIMS:` no closure of arbitrary two-negative/one-positive or other
mixed profiles; no exclusion of arbitrary rational mates beyond the separate
D0/03 trace theorem; no exclusion in the larger `R_n` ring; no polynomial
Keller counterexample, inverse, or JC2 conclusion; and no novelty claim.

`REOPENING CONDITION:` a genuinely new mechanism must either supply a legal
source-preserving adapter covering the remaining profiles or construct a
noncritical candidate outside this exact reflection-odd family. The finite
checker must not be promoted beyond `lambda=mu=sigma=1`, `b=2,3,4,5`.

No PLAN, proof-graph, or route-ledger file was edited.
