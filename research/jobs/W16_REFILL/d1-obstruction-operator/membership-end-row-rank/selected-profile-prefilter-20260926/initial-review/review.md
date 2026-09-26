# Independent Luna review of the selected-profile ten-row assembly

**VERDICT: REPAIR**

## Reviewed scope

The frozen ten-row assembly for one strict `q_chart=1, n=3, beta=s,
delta=1` source pair, including actual chart membership/endpoints, row-input
scopes, and the `[3,3]` coordinate change. No universal chart admission is
assumed.

## Frozen inputs

The committed assembly at `196642868c22f29d04d89336babe05c6e4fc2e88`
hashes to `ed4629c24cec5bc93caeb3e3cbfe85c435649d36555fb69193b5bf0c26df41e2`.
The candidate freeze specifies base `da0d187541b33bd1bb76cbef7d55369e29ca22f3`
and standalone worktree patch digest
`d47127e0e089e01ad6a16131950429e1b5021d2961240c8228f64c0a27dfba54`.

## First unsupported bridge and repair

The assembly applies the constant-S and `[4]` exclusions without explicitly
covering `d=1,2`. Those receipts are scoped to `d>=3`, while the strict exact
system permits `d>0`.

Apply the independently reviewed `W16_MOSKOWICZ_SOURCE_DEGREE_FILTER` before
those rows. For constant S, the source common factor is constant, so
`gcd(d, deg_s r)=d`. For `d=1,2`, the reviewed source shear and Moskowicz
Theorem 1.1 imply automorphy. That contradicts actual selected-chart
membership: automorphy would put `s` in `C[P,Q] subset C[u,chi]`, although
`s=1/u` is not in that ring. For `[4]`, `deg_s r=2d`, hence
`gcd(d,deg_s r)=d`; the reviewed Theorem 2.6 case covers `d=1,2`. The cited
constant and quartic exclusions then cover `d>=3`. These degree-filter
hypotheses match the assembly's same-source q=1 profile.

The ODE reviews cover the ten shapes and their root-position conditions. The
local-unit, cubic, quintic, sextic, and all-weight two-cubic receipts match
their stated same-pair scopes. For `[3,3]`,
`(s_old,t_old)=(m+ell*x,T/ell^2)` means `T=ell^2*t_old`, giving normalized
coefficient `A6*ell^3`; the independent review checks chart restrictions
before field normalization. No other unsupported bridge was found.

## Conditional suffix and non-claims

With the degree-filter precondition explicit, the row contradiction excludes
the selected profile for one unchanged pair satisfying the stated strict
identities and actual membership. No universal chart admission, other `q=1`
profiles, `delta>=2`, `q>1` transfer, literal `C[P,Q]` integrality producer,
W16 closure, or JC2 conclusion follows.

Reopen if the degree filter's same-source or actual-chart hypotheses fail for
this pair, or if a row receipt's frozen input scope does not match.
