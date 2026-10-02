# One marked valuation-action control: the quadratic Hénon automorphism

## Scope and quantifiers

This certificate fixes one control map, one source/target function-field identification, and one marked compactification pair. All computations below are exact for this configuration. It does not assert coverage of every boundary prime, every Keller map, or an actual noninverse Keller source.

Let the ground field be any field of characteristic zero, let source affine coordinates be `(x,y)`, target affine coordinates be `(X,Y)`, and fix
\[
H_2:\mathbb A^2_{x,y}\longrightarrow\mathbb A^2_{X,Y},
\qquad (x,y)\longmapsto (y,y^2-x).
\]
Its inverse is `(x,y)=(X^2-Y,X)`, so this is a polynomial automorphism and hence is not an admitted noninverse source. Its Jacobian is `1`.

## Compactifications, fields, and complete initial marking

Use the source and target compactifications `P^2_{x,y}` and `P^2_{X,Y}`. In each copy the entire boundary is the single prime line at infinity; the complete listed boundary-prime set is therefore exactly
\[
B_s=\{L_s=(z=0)\},\qquad B_t=\{L_t=(Z=0)\}.
\]
There are no other initial boundary primes in either chosen compactification. The source field is `K=k(x,y)`, the target field is `L=k(X,Y)`, and the pullback is the field isomorphism
\[
H_2^*:L\xrightarrow{\sim}K,\qquad X\mapsto y,\quad Y\mapsto y^2-x.
\]
The source marking is the divisorial valuation `v_s=ord_{L_s}`, with the affine-coordinate convention `v_s(x)=v_s(y)=-1`. On the listed target prime, `v_t=ord_{L_t}` has `v_t(X)=v_t(Y)=-1`.

Here “listed” or “recorded” means preserved in this certificate, not retained inside the affine plane. Both `L_s` and `L_t` are omitted boundary primes relative to their copies of `A²`; the transported valuation below is also infinity-centered. These are compactification control marks, not retained/missing primes of an admitted noninverse-source normalizer.

The homogeneous formula is
\[
[x:y:z]\dashmapsto [yz:y^2-xz:z^2].
\]
At the generic point of `L_s` (where `y\ne0`), its image is `[0:1:0]`. Thus the target center of the transported valuation lies on `L_t`, at the specific point `p=[0:1:0]`.

## Raw action, restriction index, residue, and marks

Define the raw pushforward on every `g\in L^*` by
\[
v_H(g)=(H_{2*}v_s)(g)=v_s(H_2^*g)=v_s(g(y,y^2-x)).
\]
This specifies the full valuation, not just two weights. For a polynomial `g(X,Y)`, its value is minus the total degree of the substituted polynomial `g(y,y^2-x)`; for a rational function it is the numerator value minus the denominator value after substitution and cancellation.

Directly,
\[
v_H(X)=-1,\qquad v_H(Y)=-2.
\]
The value group is `v_H(L^*)=Z`: it is contained in `Z` by definition, and `v_H(X)=-1` generates `Z`. Hence the local restriction/value-group index is
\[
e=[v_s(K^*):v_H(L^*)]=[\mathbb Z:\mathbb Z]=1.
\]
The residue field map is also explicit. The source residue field is `k(t)`, with `t=\overline{y/x}`. The target rational function
\[
T=\frac{X}{X^2-Y}
\]
has `v_H(T)=0`, and `H_2^*T=y/x`; consequently `\overline T\mapsto t` identifies the target residue field of `v_H` with `k(t)`. In particular, the residue degree is one. A linear target form `aX+bY+c` has value `-2` if `b\ne0`, and `-1` if `b=0,a\ne0`, agreeing with the full valuation formula.

Mark disposition is as follows. The sole source boundary prime `L_s` is recorded as the input mark. The sole listed target boundary prime `L_t` is recorded as the reference boundary branch, and its point-center `p` is recorded. The raw image `v_H` is preserved with its full valuation, center, and residue data; it is not identified with `v_t` and is not itself a prime in the initial `P^2_{X,Y}` boundary list. Thus, relative to the fixed target list, the transported prime is absent from that list (but not erased from this certificate). No other source or target boundary prime is absent because none is in these initial lists. A refinement extracting `v_H` is not asserted to preserve any larger source marking or to be dynamically stable.

## Positive-denominator normalization

For the infinity normalization, the denominator at the listed source valuation is
\[
d(H_2,v_s)=\max\{-v_s(H_{2,1}),-v_s(H_{2,2})\}=\max\{1,2\}=2>0.
\]
Normalization is therefore defined here, and
\[
H_{2\bullet}v_s=\tfrac12 v_H,
\qquad (H_{2\bullet}v_s)(X)=-\tfrac12,
\quad (H_{2\bullet}v_s)(Y)=-1.
\]
The normalized value group is `(1/2)Z`; this scaling denominator `2` is not the raw local index `e=1`. The raw image center is the boundary point `p`, not an affine point, and no denominator-zero case occurs in this control.

## Consumer consequence and first gap

For this one automorphism and this one marked `P^2` boundary configuration, the exact raw action exists, has index `e=1`, has the residue identification above, and has a defined positive-denominator infinity normalization. The output retains its actual two-coordinate valuation and point-center; it is not a scalar copy of the listed target line valuation. This finite control supplies no invariant covering a noninverse source and proves no source-wide inverse conclusion.

The missing source-admission datum is a specific actual noninverse Keller map together with its actual omitted boundary valuation/prime and the complete source marking. For the dynamical consumer, the first additional producer must give a stable-domain adapter for that same omitted valuation, preserving target/source labels and showing that its actual image has nonzero normalization denominator (or else construct an invariant on its raw affine-centered orbit). This automorphism cannot supply that producer because it has a polynomial inverse. The next distinct action is to obtain that actual-source prime-and-mark producer, then compute its raw orbit and center/residue data before applying any infinity-domain theorem. No finite control orbit, spectral radius, boundary ledger, or iteration in this example implies an inverse theorem for another map.

## Frozen inputs

- Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
- Tracked worktree patch digest at task start: `e3b0c44298fc1c149af4c8996fb92427ae41e4649b934ca495991b7852b855`.
- `research/jobs/VALUATIVE_DYNAMICS/valuation-action/valuation-controls/controls-20261001.md`: SHA-256 `2403b7b45b43d86adcfb66f33867f70ac373db236c5f1d3fa4e8636c3657bdcd`.
- `research/coord-20260926/proof-paths/dynamics-path.md` (including §D): SHA-256 `7884242605ab2d25ade457b987e0fc9a6d58b7211feb77c20742195b6e66fcee`.
- Job capsule rendered by `python3 scripts/proof_context.py job VALUATIVE_DYNAMICS/valuation-action/source-action-certificate`; queue source `docs/queue/valuative-dynamics.yaml`: SHA-256 `7908cecdfee8b1358a78b886de14c59c712eddce219310434205764b5ab4624a`.
