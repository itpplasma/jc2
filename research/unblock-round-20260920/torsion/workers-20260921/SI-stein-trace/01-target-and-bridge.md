# SI-stein-trace: target and first unsupported bridge

21 September 2026. Fable/Claude frontier worker (Opus 5). Worker-preamble
rules apply. AUTHOR/EVIDENCE level only; no authoritative status is changed;
no git commands were run. Live `refs/heads/main` at writing:
`57276463ef21dea44e103c42bd88403958bd81ca` (inputs first read at
`e7d79aad`; the intervening commits do not touch any input file, see
README).

## EXACT TARGET (restated)

**Statement S' (assigned).** Let `(P,Q)` be a polynomial Keller pair with
`mu>1` whose complete reduced nonproper divisor `C` is irreducible with a
finite birational polynomial normalization `t -> (p(t),q(t))` of degrees
`(m'r, m's)`, `m'>=2`, `gcd(r,s)=1`, `2<=r<s` (special/nonprimitive
infinity; torsion/30, 35, 42). Assume (H1'--H2'): the actual finite
normalization `Y=Spec A` is smooth; `Y \ X` is exactly one reduced
`M = A^1` of residue degree one and normal index `e`; the actual common
compactification `V` and the marked normal disk cap are constructed as in
the coprime case (slack-one/03, C/201--202, C/126). Then, with
`W_Y = V \ int N(B)` the compact core (Theorem S, Section 1), the claim to
be proved was:

1. the filled oriented source boundary is a specific Seifert/graph manifold
   determined by the Puiseux pairs at infinity of `C`;
2. `W_Y` is the smooth trace `X_{n'}(K')` of a specific knot `K'` (a cable
   of a torus knot) with a specific framing `n'`;
3. the inherited Chern evaluation is `|<c_1(T_Y),[Sigma]>| = e-1`;
4. the Stein-trace inequality `n' + |<c_1,[Sigma]>| <= 2 tau(K')`
   (MPV17-STEIN-TRACE-TAU) FAILS.

Quantifiers: for every such `(P,Q)` and every such `Y` (all `m'>=2`, all
coprime `(r,s)`, every special-infinity level, every finite singularity
configuration of `C`). Frame: the original source ring `S=C[x,y]`, the
actual normalization `Y`, the source sphere at infinity `partial W_X = S^3`
with its complex orientation. The claim concerns the COMPLETE nonproper
divisor. Downstream consumer: the H_B frontier node
`C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER` (PLAN Q5). Statement
made unnecessary on success: the two-piece source-end gluing arithmetic
for nonprimitive infinity (T123/07 Section 7 "multi-piece version").

## FIRST UNSUPPORTED BRIDGE (as assigned)

The coprime proof chain is

    (H1-H2) -> corner normal form (T123/05 s.4) -> Seifert exterior with a
    central regular fibre -> retained-deck N=1 -> transfer relation ->
    S^3 filling determinant -> end arithmetic (0.1): a=1, e=2AB-A-B-1,
    E_fill=-1/(AB) -> K_cap=T(A,-B), n=1-AB (Theorem S s.2) ->
    c_1.Sigma = e-1 (s.3) -> MPV violated (s.4).

For `m'>=2` the first arrow that is not reviewed is the third: the target
link at infinity `K_inf` of `C` is an iterated torus knot with at least two
Puiseux pairs (computed in 02-result, Section 1), its exterior is a graph
manifold with `>=2` JSJ pieces, and NO regular fibre is central in
`pi_1(E(K_inf))`. Hence the retained-deck fibre-degree argument, the single
transfer relation and the Seifert filling determinant are all unavailable
(T123/05 "Review and non-claims"; T123/07 Section 7). Everything after
(0.1) in the chain is, however, independent of the Seifert structure and
survives verbatim: `W_Y = X_n(K_cap)` for the normal circle `K_cap` of `M`,
`|c_1.Sigma| = e-1`.

## Falsification phase (done first; it decided the outcome)

Rather than rebuilding (0.1) for a two-piece end, I asked whether the
LAST arrow can fail at all for an actual smooth sphere-like `Y`. The BGV
chart of `(Y,M)` (R1-embedding-E-in-Y Part A, PASS-WITH-SCOPE in
`review-fable-chart-normal-form-20260921.md`) determines `K_cap` and the
framing `n` from source data alone, without any end arithmetic:

* `K_cap` = link at infinity of the punctured transverse disk
  `{c=c_0}`: the closure of an explicit `q`-strand Puiseux braid `beta_M`;
* `n = lk(K_cap, K'_cap) = -N_c + w(beta_M)`, `N_c = q+e`, `w` = writhe;
* `|c_1.Sigma| = e-1`.

So `n + |c_1.Sigma| = w(beta_M) - q - 1 = sl(beta_M) - 1`, and the transverse
Bennequin bound `sl <= 2 tau - 1` (Plamenevskaya) makes the MPV inequality
hold with slack `>= 2` for EVERY smooth sphere-like `Y`, whatever the
infinity type of `C`. The numeric Gauss-integral oracle
(`linking_framing_check.py`) and the exact `D_n` plumbing determinant
(`chart_trace_identity.py`, Section B) confirm the framing identity on
seven charts including knotted `K_cap`.

Consequence: the assigned statement 4 is FALSE for every `m'`, including
`m'=1`. In the coprime case Theorem S's contradiction is exactly the
statement that the reviewed end arithmetic (0.1) is not chart-realizable
(`n+e = (A-1)(B-1)-1 >= 1` versus `n+e = sl(beta_M)`); the Floer input is the
same in both formulations. The exact obstruction, the residual and the
re-scoped first open implication are in 02-result.md.
