# Independent Luna Low review: W16 equality repair v2

24 September 2026. Fresh audit of the exact frozen `equality-repair-v2` result.

## Verdict

**PASS WITH SCOPE.** The positive-\(M\) degree, one-root, next-coefficient, and first exact intersection-membership claims follow from the frozen hypotheses. There is no bad bridge in this packet's conditional algebra. The result sharpens a necessary-condition slice; it neither excludes nor constructs a full source pair.

## Frozen object and provenance

- `result.md` SHA-256 `1e8870d93f1e77ca6bca5623c41a9ebcf39e3522051fe84acc07b88de4784411` and `candidate.patch` SHA-256 `3d055888c3c86485dda779d489a03c51aa9f39a1985e053a95c90c20596c322c` match `freeze.json`.
- The candidate, patch, and 13 unchanged frozen input files match their recorded hashes. The two task-start files `PLAN.md` and `docs/proof-graph.yaml` differ in the live worktree, but their recorded hashes match the versions at the frozen base commit. The frozen base commit `733be57f024a94464cfcf21366844389c7731b77` exists. Its `PLAN.md` and `docs/proof-graph.yaml` hashes equal the recorded task-start hashes. The live worktree versions of those two files have advanced since the freeze; I did not use them as the frozen source.
- The source-pinned dependencies are the terminal-keyform result and review, exact-J key-form reduction, and prior equality residual and review; their hashes match the v2 freeze. The closest control is the separately reviewed lower-jacobian-membership fragment, which I checked against its own freeze. The source-pinned terminal result conditions the coefficient calculation; it does not establish actual chart admission.

## Reconstructed degree and root argument

Use the stated exact identity

```text
w*r'*gamma-d*r*gamma'=C*r^(L+1),  C!=0,
```

with `w=dL+1`, `M=deg_s(r)`, `0<M<d`, and `N=deg_s(gamma)`. The right side has degree `M(L+1)`, not `d(L+1)`. The coefficient at degree `M+N-1` on the left is the product of leading coefficients times `wM-dN`. If nonzero, equality of degrees gives

```text
M+N-1=M(L+1), hence N=ML+1.
```
If it vanished, `N=wM/d=ML+M/d`, impossible for integer `N` because `0<M<d`. Thus the packet's degree conclusion is correct. The earlier Luna Low review's `N=dL+d-M` uses the wrong right-side degree; that review's objection is not valid for the frozen ODE.

At a root of `r` of multiplicity `m`, write `n=ord(gamma)`. The first local coefficient of the left side is proportional to `wm-dn`; vanishing would require `n=mL+m/d`, impossible since `0<m<d`. Therefore the left order is `m+n-1`, and equality with the right order `m(L+1)` forces `n=mL+1`. For `v` distinct roots, these zeros use `ML+v` degrees of `gamma`. Since `N=ML+1`, `v<=1`; since `M>0`, `r` has a root, so `v=1`. This proves the claimed single-root forms and leaves no room for additional zeros of `gamma`.

Substitution gives

```text
wM-d(ML+1) = (dL+1)M-d(ML+1)=M-d,
```
so `a*b*(M-d)=C*a^(L+1)` and `b=C*a^L/(M-d)`. The scalar and exponent in (3) are correct.

## Next Jacobian coefficients

For the coefficient of `t^(p+w-2)` in `J(P,W)`, the only index pairs are `(p,w-1)` and `(p-1,w)`. They produce the four displayed terms. As `p+w-1=(h-1)q`, the RHS coefficient one step below its top is `h*kappa*(h-1)*b_q^(h-2)*b_(q-1)`. The symmetric formula follows from `J(Q,W)=lambda*k*kappa*P^(k-1)` in the same way.

At `s0`, `a_p`, `b_q`, and `gamma` vanish to orders `hM`, `kM`, and `ML+1`, each at least two. Every displayed left term therefore vanishes there, independently of the lower coefficients. When `h=2`, the first RHS is `2*kappa*b_(q-1)(s0)`, forcing that value to vanish. When `k=2`, the symmetric equation forces `a_(p-1)(s0)=0`. Coprimality permits at most one of `h,k` to equal two. When both are at least three the evaluated RHS also vanishes, so this evaluation yields no condition. These are necessary conditions only.

## Exact `I` membership and control

Substitution `t=u^3c-u^2` gives

```text
[c^(D-1)]F = u^(3D-3) f_(D-1)(u^-1)-D*u^(3D-1)f_D(u^-1).
```
When `deg_s(f_D)<3D-1`, the second summand has strictly positive `u` powers and cannot cancel negative powers of the first. Polynomiality therefore requires `deg_s(f_(D-1))<=3D-3`. Here `deg(a_p)=hM<p`, `deg(b_q)=kM<q`, and `deg(gamma)=ML+1<w`; each implies the needed strict hypothesis. The three bounds in (5) follow exactly.

The one-root `r,gamma` data solve the ODE, and their separate top coefficient terms meet `I` membership (indeed their coefficient degrees are below their respective `t` degrees). The degree-two forced vanishings are compatible with these upper bounds. This is only a leading-data control: it does not define a full pair satisfying `W=Q^h-lambda*P^k` or the unlisted coefficient equations. The lower `H_j` rows remain open.

## Applicability, novelty, and surviving gap

The argument is applicable only in the selected `q_chart=1,n=3,beta=s` conditional coefficient carrier, with the exact Keller identity, key-form assumptions, and `I=S intersect T` membership stated in the packet. No actual normalizer admission or transfer to `q_chart>1` is derived. The result is not a new global W16 obstruction: it corrects the prior review's arithmetic objection and rigorously recovers the positive-\(M\) one-root characterization; the neighboring reviewed fragment already leaves the full coefficient system open.

**First bad bridge: none in v2.** The first unresolved bridge remains coupling the nonzero leading coefficient of `W` to deeper coefficients through the full identity `W=Q^h-lambda*P^k`, together with all lower Jacobian equations and all lower membership rows. No contradiction or exact pair follows.

## Nonclaims

No full source pair, contradiction, actual normalizer admission, `q_chart>1` transfer, literal integrality, or unrestricted JC2 conclusion is proved. The leading-data control is not a source-pair control and cannot be promoted as one.
