# T9: the H5 order-27 stratum as a finite polynomial system (export and runs)

14 September 2026. Claude (T9 computer-algebra helper, lane T9, worktree
t9h5). **Mechanical note: no new mathematics, no status change; the (2,3),
d=6 decision stays OPEN.** Builds the single surviving stratum of
`r3-h5-decide-23-gpt-6-astra-pro-20260914.md` (14) as a fixed polynomial
system with integer coefficients, exports it for msolve, runs it locally
under a 10-minute cap and submits it to acluster/scluster. What a finite run
of that file proves is exactly what `controller-uniform/cas-pipeline/
cas-pipeline-howto.md` ("What `[-1]` means") and `AGENTS.md` (Evidence
discipline) say: a mod-p `[-1]` is evidence only; a char-0 `[-1]` is exact
for the fixed file; only a verified cofactor identity is a certificate.

Builder: `controller-uniform/cas-pipeline/h5_order27_system.py`.
Checker: `check_t9_h5_order27_system.py` (40 checks, ~28 s; `--full-g` adds 3, ~150 s).
Sidecars: `controller-uniform/cas-pipeline/h5-order27/` (index, elimination
log, manifest with sha256 and sizes). The `.ms` files are 5.1-5.6 MB each
and are kept outside the repository under `~/data/jc2-scratch/cluster/
h5-order27/` (rule: commit below 5 MB, otherwise sha256 + size).

## Working packet

TERMINAL CLAIM (of the lane, not of this note): decide H5 (12)-(13) at
(2,3), d=6 with the entire positive-end support, both faces, all 17
endpoint constants and c*lambda*kappa != 0, on the b-order-12 stratum (14).
ESTABLISHED (used): H5 sections 1-4 (reduction, reviewed fixed-case scope);
U3 section 5 (five source periods, reviewed); r3-h5-decide-23 sections 3-5
(homothety, single Newton edge (11), order-27 equality (14); review
`controller-uniform/reviews/r3-h5-decide-23-astra-opus-2.md`,
CONDITIONAL-PASS under (H1)-(H3)).
FIRST GAP: the stratum system itself; no finite run has decided it.
FALSIFIER of this note: a generator of the export that is not implied by
the hypotheses below; a hypothesis not implied by the reviewed notes; an
elimination that divides by a polynomial.
FORBIDDEN INFERENCES: mod-p emptiness as emptiness over C; a timeout as
evidence either way; the fixed (2,3) file as a statement about any other
(m,n); the normalization (N) without its verified torus action.
CHECK: the checker rebuilds the system deterministically, compares the
export hashes, replays every elimination at random points, and checks the
rows, periods, supports, faces and the torus action against the pinned H5
checker (blob `b6eab713`) and the U3 bivariate period oracle.

## 1. Hypotheses, exactly as imposed

(H1) The (2,3), d=6 source support E_h (H5 (1)) and both faces (H5 (2)),
with the p=4m -> 6m rescaling of the cited support input, as in the review
of r3-h5-decide-23 (its (H1)). Taken from `check_h5_laurent_d6.source_model`
(blob-pinned): F has 319 support monomials, 49 prescribed (the whole row
f_12=B^6 and the polar-face top coefficient of every row -6..12); G has 694,
73 prescribed (g_18=B^9 and every polar top). Nothing else is prescribed.

(H2) F and the WHOLE G polynomial in u (every G row in the support (4) with
h=3), f_12=B^6, g_18=B^9, J_(u,v)(F,G)=-kappa with kappa != 0, c*lambda != 0
(the review's (H2)). Imposed as the complete chart equation H5 (5)-(6): all
rows t=-15..28 of sum_(i+j=t+1)(j f_i' g_j - i f_i g_j') + kappa*[t=0] = 0.
The 18 residual rows t=-7..10 are these rows; the rows t>=11 and t<-7 are
exactly the endpoint conditions "G_+ = sum A_k T_k" and "G_- = N_9 + sum C_k
N_k" of H5 sections 2-3 (both directions proved there for fixed F), so the
17 endpoint constants and both endpoint projections are imposed in their
unreduced form: G's positive rows carry the T_k-coordinates A_k implicitly,
G's negative rows the C_k. The T_k are NOT expanded (section 2 explains
why; the expansion is not needed for the equivalence).

(H3) f_11 in u^6 C[u], deg f_11 = 34, leading coefficient -36c (the
review's (H3); U3 section 3, H5 section 4).

(H4) r3-h5-decide-23 (11) and (14), PROVED HERE there under (H1)-(H3)
(review sub-results 4-6): ord_(u-lambda) f_j >= 3j-6 for j=3..11,
f_2(lambda) != 0, and f_11 = u^6 (u-lambda)^27 (A u + B0), A=-36c,
A*lambda+B0 != 0. This is the stratum. (11) is imposed as well as (14)
because every solution of the stratum satisfies it (same theorem) and
because without it the F side has 243 free coordinates instead of 135.

(H5) The G-side corollary of the same note's section 3 (the pole Newton
polygons of F and G at u=lambda are homothetic with ratio 3/2 for every
weight w>1; review sub-result 3 states it explicitly as a free corollary):
ord_(u-lambda) g_j >= 3j-9 for j=3..18 and g_3(lambda) != 0. **The
valuation bounds are not an extra hypothesis: they are derived.** Building
the same system with G free on its whole support (758 unknowns, 1786
generators, 715546 terms) and running the same linear elimination pass
eliminates 342 variables, of which exactly the 315 coordinates that (H5)
removes are set to ZERO by rows with the fixed factors f_12 = B^6, g_18 =
B^9 (the top rows t >= 11 and the bottom rows), and the reduced system is
generator-by-generator identical to the export (1005 generators, same
tags, same remaining variables after the index shift in the G names;
`check_t9_h5_order27_system.py --full-g`, 150 s, outside the default
55-second run). The builder uses the bounds only as a shortcut (11 s
instead of 123 s). The nonvanishing g_3(lambda) != 0, imposed through the
nonzero generator, is the one input taken from the review's corollary
rather than from the note's text; under the note's section 3 the G vertex
(3,0) corresponds to the attained F vertex (2,0), and dropping it would only
enlarge the variety by a locus the theorem already excludes.

(N) Normalization lambda = c = 1. The torus action x -> alpha x,
y -> beta y, P -> P/(alpha^36 beta^60), Q -> Q/(alpha^54 beta^90) maps the
support to itself and both faces to the faces with lambda -> lambda/(alpha
beta^2), c -> c/(alpha^2 beta^3), and kappa -> kappa alpha^-89 beta^-149;
the matrix [[1,2],[2,3]] is unimodular, so every (lambda,c) with
lambda*c != 0 is reached from (1,1). The checker verifies the face
transformation symbolically on all 49+73 prescribed entries and the
Jacobian scaling. This is the normalization the U3 checker's numeric
fixtures already use (`all_roots`: B = u(u-1)^5, e = -4). kappa stays a
variable. The nonzero conditions kappa != 0 (H2), A*lambda+B0 != 0 (H4),
f_2(lambda) != 0 (H4), g_3(lambda) != 0 (H5) are one equation
t*kappa*f11_0*f2_0*g3_0 - 1 = 0 (one auxiliary variable t).

The five source periods P_2..P_6 of U3 section 5 (necessary conditions,
reviewed) are imposed as generators, built by the checker's partition
formula (12) at lambda=c=1 and checked against the bivariate binomial
oracle; P_1 vanishes identically.

## 2. The system and its variables

Chart u = x y^2, v = 1/y; delta = u - 1 (lambda = 1). Each row of F and G
is written in the delta basis with its valuation bound and its prescribed
top coefficient factored out:

    f_j = (1+delta)^a_j delta^b_j (f{j}_0 + f{j}_1 delta + ... + top_j delta^d_j),
    a_j = max(0, ceil(j/2)),  b_j = max(0, 3j-6),  d_j = 12+2j-a_j-b_j,
    g_j = (1+delta)^a'_j delta^b'_j (g{j}_0 + ... + top'_j delta^d'_j),
    a'_j = max(0, ceil(j/2)),  b'_j = max(0, 3j-9),  d'_j = 18+2j-a'_j-b'_j,

with f_12 = B^6, f_-6 = 4096, g_18 = B^9, g_-9 = 4^9, B = (1+delta) delta^5,
and top_j, top'_j the polar-face coefficients ([z^(j+6)]((z-1)^2(z-4))^6 and
[z^(j+9)]((z-1)^2(z-4))^9). The exponent lower bound a_j is the source
condition (4) (i >= ceil(j/2)); the u-degree 12+2j (18+2j) is its upper
bound; b_j, b'_j are (H4), (H5). f_11 = (1+delta)^6 delta^27 (f11_0 - 36
delta): f11_0 = B0 - 36 = A*lambda + B0. Negative j is written fm{|j|}_i.

Unknowns before elimination: 135 F coordinates (j = -5..11: 2,4,6,8,10,12,
13,15,13,12,10,9,7,6,4,3,1), 306 G coordinates (j = -8..17), kappa, t: 443.

Generators before elimination (1065, 264921 terms):

| block | count | content |
|---|---:|---|
| rows t=-15..28, all delta-orders | 1059 | [delta^m] of sum_(i+j=t+1)(j f_i' g_j - i f_i g_j') + kappa[t=0]; 1000 bilinear (f x g), 59 linear (a fixed factor f_12, f_-6, g_18, g_-9 or a top coefficient) |
| periods P_2..P_6 | 5 | degrees 1,2,3,4,5; unit pivots h/12 on f9_3, f8_4, f7_4, f6_5, f5_5 |
| nonzero | 1 | t*kappa*f11_0*f2_0*g3_0 - 1 |

The rows are computed from the definition with python-flint (per row pair
(i,j) in a small ring) and are checked against the pinned H5
`RawSystem.chart_equations` (source monomial derivatives, exponent map
(a,b) -> (a,2a-b)) at random rational points after exact conversion from the
delta to the u basis: the delta-basis coefficients of a row span the same
Q-space as its u-basis coefficients, so the ideal is the same and the
coefficients stay small (binomials of (1+delta)^a with a <= 9 instead of
(u-1)^495).

### Why the T_k are not expanded

The first attempt followed the packet literally: substitute the
parametrized f_j into `check_u3_h5_residual_23.generic_residual_replay`'s
row basis (the sixth-root unit powers (1+Z)^(k/6), Z = sum f_(12-i)/B^6
v^-i, to order 2k). Measured under the stratum (135 F unknowns,
lambda=c=1, python-flint, scaled recurrence n H_n = sum ((q+1)i-n) f_(12-i)
H_(n-i)): the order-n coefficient of (1+Z)^(3/2) has 56, 246, 746, 2110,
5266, 12699, 28590, 62680, 131854, 271292, 542592, 1065705 terms for
n = 1..12 (42 s, 9.5 GB at n=13 when stopped); order 18 is needed for T_9
and order 29 for the U3 prefix. Each residual row would have ~10^9 terms.
Without (11) the count is worse by orders of magnitude (f_10 alone would
have 27 unknowns). The bilinear form above is the same system in its
original coordinates (H5 section 4: the raw system's rows outside -7..10
are equivalent to the endpoint normal forms), with 443 unknowns and 2.6e5
terms, and it is the form a Groebner engine can read.

## 3. Elimination log (exact, cheap, linear only)

Rule: a generator that is linear in a variable x with a NONZERO RATIONAL
coefficient and no other occurrence of x is solved for x, and x is
substituted everywhere (generators and earlier closed forms). Since x - e
is a generator this is an isomorphism of solution sets; nothing is divided
by a polynomial, nothing is saturated. Order: shortest linear generator
first, pivot on its least-shared variable (ties: highest index). 27 rounds:

| variable | source generator | closed form (leading terms) |
|---|---|---|
| f9_3 | period_2 | -495 f11_0 - 30 f10_2 + 11880 (U3 (14)) |
| g17_0 | row_t28_d71 | (3/2) f11_0, i.e. g_17 = (3/2) B^3 f_11 = [v^17] T_9 |
| g16_2, g15_3, g14_5, g13_6, g12_8, g11_9, g10_11, g9_12, g8_14, g7_15 | rows t=27..18, top delta-order | (3/2) f_(j-6)'s top free coefficient - 27 f_(j-5)'s + ...: the leading u-coefficient of [v^j] T_9 |
| gm8_1, gm7_3, gm6_5, gm5_7, gm4_9, gm3_11, gm2_13, gm1_15 | rows t=-15..-8, lowest nontrivial delta-order | -96 fm5_1, 648 fm5_1 - 96 fm4_3, ...: the leading coefficient of [v^j] N_9 (e.g. [v^-8] N_9 = (3/2) e^3 f_-5) |
| g0_17, g1_18, g2_20, g3_21, g4_20, g5_18, g6_17 | rows t=-7..-1 | the same N_9 leading coefficients continued into rows 0..6 (11-12 terms) |

Exactly one free coefficient of every G row j = -8..17 is fixed this way
(the top u-coefficient for j >= 7, the leading N_9 coefficient for
j <= 6), all with pivot +-3/2, +-1 or 1/6. 33 further generators became
identically zero after the substitutions (dependent rows: the other
delta-orders of rows t = 28, 27, ... and -15, -14, ...) and were dropped;
the checker verifies at random points that every dropped generator vanishes
on the reduced solution set. No generator became a nonzero constant.

Nothing else is linear: every remaining row is bilinear in (F, G)
coordinates with both factors unknown (f_11 contains the unknown f11_0).
The A_k, C_k are not variables (section 1, (H2)); the D_i mode constants
of U3 section 2 do not occur in the raw form. The period pivots
f8_4, f7_4, f6_5, f5_5 (P_3..P_6, unit coefficients h/12) were NOT
substituted: doing so is exact but not cheap, measured as 464 generators
of degree 6, 728374 terms, 16.7 MB per file (`--period-pivots` rebuilds
that variant); the four generators are kept with degrees 2, 3, 4, 5.

After elimination: **414 variables** (133 F coordinates, 279 G
coordinates, kappa, t), **1005 generators** (1001 quadratic including P_3,
one each of degree 3, 4, 5), **354731 terms**, integer coefficients up to
13 digits. Two coordinates occur in no generator at all, before or after
elimination, and are therefore absent from the export: f0_0 and g0_0, the
values f_0(1) and g_0(1), i.e. the additive constants of P and Q, which the
Jacobian does not see (443 = 414 + 27 + 2).

| export | before | after |
|---|---:|---:|
| variables | 443 | 414 |
| generators | 1065 | 1005 |
| terms | 264921 | 354731 |
| degrees | 2 (1000), 1 (59), periods 1..5, nonzero 5 | 2 (1001), 3, 4, 5 (2) |

Variant without the (H5) bounds (G free on its whole support: 758
variables, 1786 generators, 715546 terms): the same linear pass eliminates
342 variables (315 of them to zero: exactly the (H5) coordinates) and ends
at the identical 1005 generators (verified generator by generator, section
1). The bounds b'_j are, in other words, what the rows with the fixed
factors f_12 = B^6 and g_18 = B^9 solve linearly.

## 4. Exported inputs (sha256, sizes)

All under `~/data/jc2-scratch/cluster/h5-order27/` (not committed: above the
5 MB rule); recorded in `controller-uniform/cas-pipeline/h5-order27/
h5_order27.manifest.json`, regenerated bit-for-bit by
`python3 h5_order27_system.py --out h5-order27 --ms-dir <dir> --singular`
(11-20 s) and checked by the checker.

| file | bytes | sha256 |
|---|---:|---|
| `h5_order27_Q.ms` (char 0) | 5564409 | `874495dd35f93b20028c7c35979e8f124b128afaeebb2c1fa58af13dc1d112fc` |
| `h5_order27_p32003.ms` | 5143885 | `b19542d2ac8361dd0c330cf7ade58af2ad30c0e2c6db177945bcc750296be803` |
| `h5_order27_p1073741789.ms` | 5498566 | `4c398476c44797beb1b2feacb301380b25a2e9ff3e6126c6c94339ebb0555639` |
| `h5_order27_Q.sing` (liftstd cofactor script, char 0) | 5573725 | `0310e09b3bcc94c3b8da4eb17b46249fd4da6bbe8f5c6f687403811475e22040` |

The three `.ms` files carry the same 1005 polynomials; the modular files
have the coefficients reduced to the symmetric range of Z/p with vanishing
terms dropped (msolve rejects a term whose coefficient is 0 mod p; no whole
generator vanishes mod either prime). The sidecar `h5_order27.index.json`
lists tag, clearing multiplier, term count and degree of every generator;
`h5_order27.elim.json` the 27 closed forms of section 3.

## 5. Runs

Local (this workstation, 32 cores shared with four other msolve runs of
the lane): `timeout 600 msolve -f h5_order27_p32003.ms -t 16 -v 2`:
**TIMEOUT at 10:00.33 wall, exit 124, max RSS 8.0 GB, no output.** F4
finished two degree-2 rounds (988 x 38786 matrix, 363 new basis elements,
205 zero reductions; then 1369 x 39686, 56 new) and was inside the first
degree-3 round (17160 pairs selected of 1.7e7 in the pair list) when the
cap hit. **No verdict; evidence class: none** (a timeout is not evidence
either way). Log: `~/data/jc2-scratch/cluster/h5-order27/local_p32003.log`.

Cluster jobs (`slurm/submit_msolve.sh`, 32 threads, 12 h, 300 GB, solving
mode, `jc2-` prefix), submitted 14 Sep 2026 ~21:33 CEST:

| cluster | job id | input | state at submission |
|---|---|---|---|
| acluster | **21750572** | `h5_order27_p32003.ms` | RUNNING |
| scluster | **2720052** | `h5_order27_p1073741789.ms` | PENDING |
| acluster | **21750573** | `h5_order27_Q.ms` (char 0) | RUNNING |

Fetch and interpret:

    ./fetch.sh acluster 21750572; ./check_msolve_result.py ~/data/jc2-scratch/cluster/21750572/21750572.out
    ./fetch.sh scluster 2720052;  ./check_msolve_result.py ~/data/jc2-scratch/cluster/2720052/2720052.out
    ./fetch.sh acluster 21750573; ./check_msolve_result.py ~/data/jc2-scratch/cluster/21750573/21750573.out

The Singular liftstd script `h5_order27_Q.sing` (pattern of the
`d6_c*_cluster.sing` inputs in `slurm/job-ledger-20260914.md`: `option(redSB)`,
`liftstd(I,T)`, result file `DEG0 / LEADCOEF / NGEN /` cofactor column) is
prepared and hashed but **not submitted**: the packet submits it only after
a modular run returns the unit ideal, and none has. If a cluster modular run
returns `[-1]`, submit it with the ledger's sbatch template (24 h, `Singular
-q`, `singular_result.txt` moved to `jobs/<id>.result`) and verify any
result with `slurm/verify_singular_cofactor_result.py` (independent exact
recomputation), as was done for job 2712054.

Expectation, stated before the cluster results: the collapsed (3,5) system
(81 generators, 20 variables) needs ten minutes; this system has 414
variables and 1005 bilinear generators, and its first degree-3 F4 round
did not finish in ten minutes on 16 threads. A 12-hour timeout on all three
runs is the likely outcome and would carry no evidence. The structure the
hand proof uses (the delta-adic pole-order filtration: every row is
graded by its delta order, and the leading orders are the face/source
equations of r3-h5-decide-23 sections 4-5) is what a cascade in pole order
would exploit; the generic Groebner route is expected to be the wrong tool
here for the same reason cas-pipeline-howto.md section 7 gives for the
collapsed (3,4)/(3,5) certificates.

## 6. Evidence class of any outcome

* mod-p `[-1]` (32003 or 1073741789): the stratum system is empty over the
  algebraic closure of F_p; **evidence only**, no statement over C.
* char-0 `[-1]`: the fixed system of `h5_order27_Q.ms` has no solution over
  C; **exact for that file**, i.e. for the stratum under (H1)-(H5), (N).
  Under the reviewed theorems this is emptiness of H5 (12)-(13) at (2,3),
  d=6 with c*lambda*kappa != 0 (the other strata are excluded by
  r3-h5-decide-23 (14)), but it is a replay, not a certificate object.
* a verified cofactor identity sum c_i f_i = 1 for the char-0 file
  (Singular liftstd, recomputed by the independent verifier): a
  **certificate** for the fixed (2,3), d=6 stratum system and nothing more.
* a solution (dimension >= 0): to be lifted back through the 27 closed
  forms and (N) to an actual (P,Q) with J = kappa and checked directly; the
  free directions f0_0, g0_0 (additive constants) are always present.
* timeout: nothing.

## 7. Checker

`check_t9_h5_order27_system.py` (40 checks, ~28 s, SIGALRM 55 s;
python-flint for the build, SymPy for the torus action): H5 blob pin;
torus action on all 122 prescribed face entries and the Jacobian scaling;
the parametrized F and G lie in the H5 support (4) with every prescribed
coefficient and no other prescription, and their delta-orders are exactly
(H4)/(H5); the 1059 rows equal the pinned `RawSystem.chart_equations`
(source monomial derivatives) at two random rational points after exact
delta -> u conversion; the five periods equal U3's source-defined bivariate
binomial oracle at two points, P_2 is (14); the 27 eliminations are
replayed (pivot generators vanish, the 1005 reduced generators equal their
sources, the 33 dropped generators vanish, closed forms use remaining
variables only, P_3..P_6 keep their unit pivots); the export is rebuilt and
hashes as the manifest, the sidecar index matches, the char-0 file is
re-read by `to_msolve.parse_ms_file` (an independent scanner) and every
parsed polynomial equals the rebuilt integer form; the scratch copies carry
the manifest hashes when present. No Groebner computation, no msolve call.

## 8. Replay and provenance

Branch t9h5-20260914 off main c9b3a90 (main and chris equal there). Inputs:
`check_h5_laurent_d6.py` blob `b6eab71399588b91c1b7bd162d17028bd0ce9331`
(the U3 checker's pin), `check_u3_h5_residual_23.py` (period formula and
its oracle, copied; the row basis was tried and abandoned, section 2),
`h5-laurent-d6-gpt-6-astra-pro-20260914.md` (5)-(6), (12)-(13),
`u3-h5-residual-23-gpt-6-astra-pro-20260914.md` sections 2 and 5,
`r3-h5-decide-23-gpt-6-astra-pro-20260914.md` (11), (14) and its review,
`cas-pipeline-howto.md`, `slurm/cluster-howto.md`,
`slurm/job-ledger-20260914.md` (Singular pattern). Tools: python-flint
0.9.0, SymPy 1.14.0, msolve 0.10.1, Singular 4.4.1 (local); the clusters'
`cas` environment (msolve 0.10.1). `python3 scripts/gate.py --fast`: exit 0
(this note has no proof-graph node; PLAN.md and docs/proof-graph.yaml are
untouched by the lane).

Prediction differences: the packet expected the T_k row basis of the U3
checker to be substitutable; the measured growth (section 2) forced the
bilinear form. The packet expected the period pivots to be cheap; P_3..P_6
are exact but multiply the export (section 3), so only P_2 is substituted.
Nothing else deviated.

## First gap

**OPEN:** the stratum system is exported and running; no finite run has
returned. Decide it, or replace the generic Groebner route by the
delta-adic cascade the hand proof indicates (r3-h5-decide-23 section 6 and
its review's escalation hint: lift the order-27 face h, R through the
complete rows at the next s-orders). A `[-1]` in char 0 on this file would
close the (2,3), d=6 decision for c*lambda*kappa != 0 at the file level
under (H1)-(H4), (N); nothing here changes any status.

## Controls

* Zero-Jacobian compositions (P = H^2 + 1, Q = H^3 with the full faces): they
  have kappa = 0 and ord_lambda f_11 = 15, so they violate the nonzero
  generator and (H4); the export contains neither, by construction, and is
  not a statement about them.
* The additive constants f0_0, g0_0 are the only variables absent from
  every generator (the Jacobian kernel P -> P + const); any solution would
  come with these two free directions and no others are known.
* A tampered export is rejected: the checker's hash comparison, and the
  independent re-parse, both fail on a changed coefficient (checked while
  developing with the pre-modular-reduction files, whose hashes differ).
* The torus action is checked, not assumed; the kappa exponent -89, -149
  is reproduced by SymPy from alpha*beta/(alpha^90 beta^150).
* Nothing is truncated: every delta-order of every row t = -15..28 is a
  generator (1059 nonzero ones; the rows outside -7..10 are the endpoint
  blocks in their raw form), and every prescribed coefficient of both faces
  is imposed.
