# T9: the (R4.9)-family probes at the H5 shape, (2,5), (2,7), (3,7), as finite polynomial systems (export and runs)

15 September 2026. Claude (T9 computer-algebra helper, lane T9, worktree
t9h10x). **Mechanical note: no new mathematics, no status change.** Builds
the three finite systems that section 12.2 of the H9 worker's staged
continuation (sections 9-12 of `r3-h9-universal-pole-lemma-gpt-6-astra-pro-
20260914.md`, reviewed CONDITIONAL-PASS, being merged onto main; read here
from the coordinator's copy `coord/h9-note-suffix.md`) specifies as the
probes of the three source-contact families (R4.9) at the H5 shape: the
marked H5/U1 corner (support (1), both faces (2), the whole G, every
Laurent row of J_(u,v)(F,G)=-kappa, kappa*c*lambda != 0) at the smallest
pairs of the families n=4m-1 ((2,7); exit at the secondary vertex (3,4)),
2n=5m-1 ((3,7); at (3,5)) and n=3m-1 ((2,5); at (2,3)). They are the first
non-(2,3) marked corners of the atlas built as fixed systems. Evidence
scope, as the H9 note says: (R4.9) is a NECESSARY condition for every
coprime 1<m<n at the H5 shape (its Theorem 7: degrees 6m, 6n, tops A^m,
A^n with A=u(u-lambda)^5, constant nonzero Jacobian); a unit ideal at one
of these pairs proves only that fixed pair, nothing about the family. What
a finite run of such a file proves is exactly what `controller-uniform/
cas-pipeline/cas-pipeline-howto.md` ("What `[-1]` means") and `AGENTS.md`
(Evidence discipline) say: a mod-p `[-1]` is evidence only; a char-0
`[-1]` is exact for the fixed file; only a verified cofactor identity is a
certificate; a timeout is no evidence either way.

Builder: `controller-uniform/cas-pipeline/h10_exceptional_systems.py`
(generalizes and imports `h5_order27_system.py`; the file name is the
packet's, kept although the "exceptional" motivation was withdrawn, see
section 0).
Checker: `check_t9_h10_exceptional_systems.py` (default < 60 s: the
structural checks for all six systems and the full rebuild, hash and
elimination replay of `25_edge`; `--full` rebuilds and replays all six:
91 checks, 32 min, every manifest reproduced bit-for-bit).
Sidecars: `controller-uniform/cas-pipeline/h10-exceptional/` (index,
elimination log, manifest with sha256 and sizes per system). The `.ms`
files are 12 MB to 1 GB each and are kept outside the repository under
`~/data/jc2-scratch/cluster/h10-exceptional/` (rule: commit below 5 MB,
otherwise sha256 + size).

## 0. What was asked, what was corrected, what is delivered

The packet asked for "the full marked exceptional H10 systems at (2,7) and
(3,7)", motivated by a claim attributed to the H10 worker's newest note
(branch `worker/r3-h10-universal-endgame-gpt-6-astra-pro-20260914`): that
the local lifting analysis leaves exactly the families n=4m-1 or 2n=5m-1
with actual formal local solutions, calibrations "(2,7) on face B" and
"(3,7) on face A". Two coordinator corrections arrived during the work.

First: that claim is in no reviewed H10 material (the fourth Opus review,
`coord/reviews/h10d-opus.md`, of worker tip 0374360 describes an F-only
necessary tower, a vacuous first post-source test, F-data passing all
periods and a reformulation); do not invent the families; build the
general-(m,n) marked corner as U1 and H6 define it. For the record: `git
fetch` during this task moved that branch to 8f7ae15 ("H10: prove uniform
H5 exclusion outside two degree families", 15 Sep 05:34), which adds the
35-line unreviewed file `...-r4-local-continuation.md` (GPT-5.6 Sol, a
"connector-pushed checkpoint" whose proof/checker payload is "retained
separately", i.e. not on the branch) stating the families n=4m-1, 2n=5m-1
and the two calibrations; it does not define "face A"/"face B"; nothing
here depends on it.

Second: the exact specification exists in the H9 worker's staged sections
11.2 ((R4.9): n=4m-1 at (3,4), 2n=5m-1 at (3,5), n=3m-1 at (2,3), necessary
for every coprime 1<m<n at the H5 shape) and 12.2 ((R4.10): the systems
to build at (2,5), (2,7), (3,7)). Section 12.2 is the definition used
below, quoted in section 1.1.

Delivered: the three (R4.10) systems `25_corner`, `27_corner`, `37_corner`
(F and G free on their whole supports, exactly (R4.10) up to the verified
torus normalization lambda=c=1 of section 1.1, the one deviation, stated
and justified there), eliminated linearly, exported for msolve (char 0
and two primes) with sha256 and sizes, run locally under the 10-minute
cap and submitted to acluster/scluster. **Outcome: msolve 0.10.1 cannot
read any of the three** (segmentation fault at parse time, locally and in
all nine cluster jobs; a 32-bit term-index limit of its input reader,
measured on synthetic inputs, section 5.1). Also built, hashed and
recorded: the `edge` variants of the same three pairs (the corner plus
Corollary 9's single Newton edge, section 1.3, the stratum every solution
lies on by that reviewed theorem; at (2,3) this was the T9 export of 14
September); `25_edge` is the only one of the six files below the msolve
limit, so it is the one system actually run (locally, and three cluster
jobs, section 5.2). The non-deliverable angular-face option of section
1.4 (the withdrawn motivation) is a builder flag only.

## 1. Hypotheses, exactly as imposed, and every choice made

### 1.1. The system of H9 section 12.2, and the corner data behind it

(R4.10), quoted: "For a fixed such pair define, separately for q=m,n,
F_q=sum_(j=-3q)^(6q) sum_(a=max(0,ceil(j/2)))^(6q+2j) c^(q)_(j,a) u^a v^j,
[v^(6q)]F_q=[u(u-lambda)^5]^(3q), [u^(6q+2j)v^j]F_q=[Z^(j+3q)](Z-c)^(6q)
(Z-4c)^(3q). Keep every unprescribed coefficient as a variable, including
zero values, and impose ALL coefficients of J_(u,v)(F_m,F_n)+kappa=0,
zeta*c*lambda*kappa-1=0. The Jacobian rows range from -3(m+n)-1 through
6(m+n)-1; zero rows may be omitted only after symbolic identification as
zero." This is the marked H5/U1 corner: U1 section 6 and H5 section 1
define it for every coprime n>m>=2 (the review of U1, `controller-uniform/
reviews/u1-astra-opusreview.md` S6, verified its structure at (2,5) and
(3,4); H5's review scoped its support input as a hypothesis). In H6's
labels (sections 1-3) the corner data is, with no choice left:

| datum | value | source |
|---|---|---|
| top T=A0=(U,V) | (18,30), d=gcd=6, alpha=3, beta=5, p=6m, q=6n | H5 section 1, H6 section 4 ("A0=(18,30), rho=2, h=1") |
| primitive normal (rho,-h) | (2,-1) | U1 section 6, H6 section 4 |
| starting endpoint A0'=(r0,s0), L, roots | (3,0), L=15, one root lambda with e_1=15 | face [x^3(xy^2-lambda)^15]^h |
| source support E_h | {(a,b): 2a-b<=6h, 2b-3a<=6h}, h=m,n; vertices (0,0),(3h,0),(18h,30h),(0,3h) | H5 (1) (the p=4m -> 6m rescaling of the cited support input, a hypothesis in every H5 review) |
| starting face | [x^3(xy^2-lambda)^15]^h: in the chart, f_(6m)=B^(3m), B=u(u-lambda)^5 | H5 (2) |
| opposite (polar) face | [y(x^2y^3-c)^2(x^2y^3-4c)]^(3h): the top u-coefficient of every chart row j, [u^(6h+2j)] f_j=[z^(j+3h)]((z-c)^2(z-4c))^(3h) | H5 (2); the corrected d=6 right face of `ggv-corner-tables-beyond-table-two.md` |
| opposite endpoint type | ell=-3m, A_-=[v^(-3m)]F=e0^(3m), e0=-4c^3, a CONSTANT in u (U1's K1-type datum, D_-=3m); fixed by the polar face, so U1's K1/K2 alternative does not arise | U1 sections 3, 6 |
| chart | u=xy^2, v=1/y, (a,b)->(i,j)=(a,2a-b), determinant -1, J_(u,v)(F,G)=-kappa | H5 section 1, U1 (1) with the transition of U1 section 6 |
| chart support | -3h<=j<=6h, max(0,ceil(j/2))<=i<=6h+2j (H5 (4)); 72h^2+15h+1 entries, 24h+1 prescribed | H5 section 4 |

(H1) That support and both faces for h=m and h=n, nothing else prescribed
(every other coefficient a variable, zero values included): F has 319
entries/49 prescribed at m=2, 694/73 at m=3; G has 1876/121 at n=5 and
3634/169 at n=7.
(H2) F and the WHOLE G polynomial in u, f_(6m)=B^(3m), g_(6n)=B^(3n),
J_(u,v)(F,G)=-kappa, kappa != 0, c*lambda != 0, imposed as the complete
chart equation H5 (5)-(6): every row t=-3m-3n..6m+6n-2 of
sum_(i+j=t+1)(j f_i' g_j - i f_i g_j') + kappa*[t=0] = 0 at every
delta-order (delta=u-1). The rows t>=6m-1 and t<-3m-1 are exactly the
endpoint conditions "G_+=sum A_k T_k" and "G_-=N_(3n)+sum C_k N_k" of H5
sections 2-3 / U1 (4),(6), both directions proved there for fixed F and
all coprime (m,n) (U1 section 6); the 6n-1 endpoint constants and both
endpoint projections are imposed in their unreduced form (the T_k are not
expanded: `t9-h5-order27-system-20260914.md` section 2). The residual rows
-3m-1<=t<=6m-2 (9m of them) are among these rows. The "opposite endpoint",
"whole-G polynomial descent", "all residual rows" and "negative block" of
the packet are therefore all in (H2), literally.
(N) The one deviation from the (R4.10) text: lambda=c=1 by the torus action
x->alpha x, y->beta y, P->P/(alpha^(18m) beta^(30m)), Q->Q/(alpha^(18n)
beta^(30n)): it maps the support to itself and both faces to the faces
with lambda -> lambda/(alpha beta^2), c -> c/(alpha^2 beta^3), and kappa
-> kappa alpha^(1-18(m+n)) beta^(1-30(m+n)); [[1,2],[2,3]] is unimodular,
so every (lambda,c) with lambda*c != 0 is reached from (1,1), and the
solutions of (R4.10) are exactly the torus orbits of the solutions of the
normalized system with the generator t*kappa-1 (t the auxiliary zeta).
Emptiness is therefore the same question; the exported file is smaller
(the prescribed coefficients are integers instead of polynomials of
degree up to 15q in lambda and 9q in c). The checker verifies the face
transformation symbolically on all prescribed entries for h=2,3,5,7 and
the Jacobian scaling; this is the normalization the (2,3) T9 export and
the U3 checker's fixtures use. kappa stays a variable.
The two extreme rows -3(m+n)-1 and 6(m+n)-1 are identified as zero
symbolically (flint) in the builder and again in the checker: the first
pairs the two constants f_(-3m), g_(-3n), the second is
6n (B^(3m))' B^(3n) - 6m B^(3m) (B^(3n))' = 0; every other row is kept.

### 1.2. The infinity condition and the periods (not extra generators)

The "shared infinity equation" of the H10 note (section 6: epsilon=1/u,
t=epsilon^2 z, F=epsilon^-12 Fbar, ...) is the same equation
J_(u,t)(F,G)=-kappa on the same global F,G rewritten at u=infinity; with the
whole polynomial support imposed (H1)-(H2) it is a consequence of the rows,
not a further generator. Likewise the 3m-1 negative-source periods
P_2..P_(3m) of Theorem 10 (26) (U3's five periods at m=2, reviewed; the
general-m formula is AUTHOR PROOF per the fourth review) are residues of
the rows. Neither is added to the exported systems, so the exports carry
no hypothesis beyond (H1)-(H2), (N) and, for `edge`, (H4) below. The
builder option `--periods` adds the periods (m=2: byte-identical to the
(2,3) builder's; m=3: checked against U3's bivariate binomial oracle by
the checker); the resulting files are not exported here.

### 1.3. The `edge` variant: Corollary 9 as a hypothesis

(H4) Corollary 9 / Theorem 8 of `r3-h10-universal-endgame-gpt-6-astra-pro-
20260914.md` (main; Theorem N2 of its `-newton.md` companion; the H9
suffix's section 10 proves the same primary edge "now uniformly"): under
(H1)-(H2) for every coprime (m,n) the pole Newton polygons of F and G at
u=lambda are the single edges (6m,15m)->(m,0), (6n,15n)->(n,0), i.e.

    ord_(u-lambda) f_j >= 3j-3m (j>m), f_m(lambda) != 0,
    ord_(u-lambda) g_j >= 3j-3n (j>n), g_n(lambda) != 0.

Evidence class of (H4): merged on main after the third Opus review
(CONDITIONAL-PASS, "necessity only"); at (2,3) it is the reviewed (H4)-(H5)
stratum of the (2,3) builder (there, F's bounds were the H5 decision note's
(11) and G's the homothety corollary). The `edge` systems impose (H4) as
the delta-orders of the parametrization plus the generator
t*kappa*f{m}_0*g{n}_0-1 (f_m(lambda)=f{m}_0, g_n(lambda)=g{n}_0). A
solution of `corner` is a solution of `edge` by (H4); the converse holds by
construction. `edge` is what the (2,3) T9 export was at (2,3). The edge variants of
(2,5), (2,7), (3,7) are built, hashed and recorded (sections 3-4);
`25_edge`, the only export msolve can read (section 5.1), is run and
submitted; the packet's deliverables remain the (R4.10) corners.

### 1.4. Non-deliverable option: the angular-face restriction

`--face A|B` (edge only) adds the coefficients h_1..h_5 of the common
angular polynomial H=z^6+h_5 z^5+...+h_1 z as variables, the shape
relations h_i=[z^i] z(z-beta)^5 (A) or z(z-beta)^4(z-gamma) (B), the
edge-leading coefficient equations [delta^(3j-3h)] f_j=[z^j]H^m (m<=j<6m)
and [delta^(3j-3n)] g_j=[z^j]H^n (n<=j<6n), and the nonzero generator
t*kappa*beta-1 or t*kappa*beta*gamma*(beta-gamma)-1. That the common
angular form is H^m,H^n with H monic, H(0)=0, H'(0) != 0 is Corollary 9's
text; the SHAPE of H is the unverified 8f7ae15 claim, and "face A/B" is
this note's guess. Measured for the record only (built, hashed, not
exported, not submitted): `27_edge --face B`: 1824 -> 1757 variables,
3529 -> 3418 generators, 2984593 terms, char-0 sha256
ac9fb3a2676c54340722d031fdcf902148c95048e4edaf23ee6c709c86adf321 (61361320
bytes); `37_edge --face A`: 1994 -> 1927 variables,
4358 -> 4235 generators, 7697038 terms, char-0 sha256
2d64cf7e9fd87034df546ef6b68b6d1238bd7d2f53ff4ab9ac43c1e051b41c90
(166108032 bytes). Those two files carried the periods as well
(pre-correction build); they are superseded.

## 2. The systems and their variables

Chart u=xy^2, v=1/y; delta=u-1 (lambda=1). Each row is written in the
delta basis with its prescribed top coefficient factored out, exactly as in
the (2,3) builder:

    f_j = (1+delta)^a_j delta^b_j (f{j}_0 + f{j}_1 delta + ... + top_j delta^d_j),
    a_j = max(0, ceil(j/2)),  b_j = 0 (corner) or max(0, 3j-3m) (edge),
    d_j = 6m+2j-a_j-b_j,   -3m < j < 6m,
    f_(6m) = B^(3m), f_(-3m) = (-4)^(3m), B = (1+delta) delta^5,

and the same for g_j with n, b_j = max(0, 3j-3n) in the edge variant,
top_j = [z^(j+3h)]((z-1)^2(z-4))^(3h) at c=1. The exponent lower bound a_j
is the source condition i>=ceil(j/2) of H5 (4), the u-degree 6h+2j its
upper bound; negative j is written fm{|j|}_i. The coordinate counts are
72h^2-9h per side in the corner variant (all support entries minus the
prescribed ones): 270 (m=2), 621 (m=3), 1755 (n=5), 3465 (n=7); in the
edge variant 135 (m=2), 306 (m=3), 846 (n=5), 1680 (n=7). Two coordinates, f0_0 and g0_0 (the
values f_0(1), g_0(1), i.e. the additive constants of P and Q), occur in
no generator and are absent from every export.

The rows t=-3m-3n..6m+6n-2 at every delta-order are computed from the
definition with python-flint (per row pair (i,j) in a small ring, in fork
workers; the merge is a commutative sum) and checked by the checker
against -J_(x,y)(P,Q)+kappa computed independently in the original plane
from the same coefficients (P4). The unreduced generators are these rows
plus t*kappa-1 (corner) or t*kappa*f{m}_0*g{n}_0-1 (edge).

## 3. Elimination log (exact, linear only)

Rule of the (2,3) builder, unchanged: a generator that is linear in a
variable x with a NONZERO RATIONAL coefficient and no other occurrence of
x is solved for x and x is substituted everywhere; x-e being a generator,
this is an isomorphism of solution sets; nothing is divided by a
polynomial, nothing is saturated. Pivot order: shortest linear generator
first, in it the variable occurring in the fewest generators (ties:
highest index). The implementation solves the linear generators among
themselves and substitutes all closed forms of a round into the nonlinear
generators in one pass (fork workers), repeating until no generator of
degree <=1 remains; the result is deterministic, independent of the worker
count, and byte-identical to the sequential (2,3) code path on the same
input (verified on the pre-correction `27_edge --face B` build: identical
sha256 by both routes).

Sizes (all six builds; `--workers 8`-`12`, sequential substitution for `37_corner`,
peak 45 GB; the (3,7) corner with forked substitution workers exceeded
90 GB twice and was killed by this lane's own memory guard, hence the
sequential option):

| system | (m,n) | variables before -> after | generators before -> after | terms before -> after | eliminated | degrees after | build s |
|---|---|---:|---:|---:|---:|---|---:|
| `25_corner` | (2,5) | 2027 -> 1894 | 3815 -> 3602 | 5956302 -> 6574528 | 131 | 2: 3602 | 115.8 |
| `27_corner` | (2,7) | 3737 -> 3511 | 6371 -> 6030 | 14725533 -> 15702354 | 224 | 2: 6030 | 407.0 |
| `37_corner` | (3,7) | 4088 -> 3907 | 7877 -> 7583 | 36560127 -> 41652082 | 179 | 2: 7583 | 706.6 |
| `25_edge` | (2,5) | 992 -> 946 | 2093 -> 2010 | 932359 -> 1317143 | 44 | 2: 2009, 4: 1 | 14.7 |
| `27_edge` | (2,7) | 1817 -> 1753 | 3474 -> 3367 | 2222195 -> 3033593 | 62 | 2: 3366, 4: 1 | 50.1 |
| `37_edge` | (3,7) | 1988 -> 1924 | 4295 -> 4176 | 5295739 -> 7825936 | 62 | 2: 4175, 4: 1 | 172.1 |

What the linear pass finds. Edge variants: exactly the (2,3) pattern, one
coefficient per G row (the top u-coefficient of the rows j>=n+... from the
rows with the fixed factor f_(6m)=B^(3m), the leading N_(3n) coefficient of
the negative and low rows from the rows with the constant f_(-3m)), 44/62/62
variables. Corner variants: the same cascade starts at the top row
t=6m+6n-2 (linear in f_(6m-1), g_(6n-1) since f_(6m), g_(6n) are fixed) and
sets the low delta-coefficients of g_(6n-1) to zero (row 41: all 103 free
coefficients at (2,7), i.e. g_41 is determined), then continues into rows
6n-2, 6n-3 only as far as the vanishing of already-zeroed G coefficients
makes further rows linear (2-3 rounds, 131/224/179 variables). It stops
there because F is free: with F's low delta-coefficients variables, the
rows pairing f_i (i<6m) with g_j stay bilinear. In the (2,3) `--full-g`
experiment the cascade reached all 315 bound coordinates only because F's
Newton bounds were imposed there. So the corner systems are NOT reduced to
the edge systems by linear algebra; that reduction is Corollary 9. No
generator became a nonzero constant in any build.

## 4. Exported inputs (sha256, sizes)

All under `~/data/jc2-scratch/cluster/h10-exceptional/` (not committed:
above the 5 MB rule); recorded in `controller-uniform/cas-pipeline/
h10-exceptional/h10c_<key>.manifest.json`, regenerated bit-for-bit by
`python3 h10_exceptional_systems.py --system <key> --out h10-exceptional
--ms-dir <dir> --singular` and checked by the checker (`--full`, or the
on-disk files in the default run). The `.index.json` sidecars list tag,
clearing multiplier, term count and degree of every generator; the
`.elim.json` files the closed forms. The `.sing` files are the char-0
liftstd cofactor scripts of the (2,3) pattern, prepared, NOT submitted (the
packet submits them only after a modular unit ideal).

| file | bytes | sha256 |
|---|---:|---|
| `h10c_25_corner_Q.ms` | 126090266 | `69fbb8f1730afe0d1fddc60e958dd9a48dce9b446968197a2a832910459144c8` |
| `h10c_25_corner_p32003.ms` | 110816841 | `92af4f8d7ece87d8effa5db72eb715a2fc927c3b631bbfb512d07893d1f7a84f` |
| `h10c_25_corner_p1073741789.ms` | 120786158 | `004ece62c4edd11e1a6fb8cd9ed49894e648970c65f51291972f156f1c85e29e` |
| `h10c_25_corner_Q.sing` | 126125552 | `6c9c5952796d24d958a07c0d9aad3331f4fd8997122a29b788aa5b62128cba73` |
| `h10c_27_corner_Q.ms` | 324796151 | `af6f9ae583873a1a379db60353cb319657f08008ac646ff9b61978b38d3488d2` |
| `h10c_27_corner_p32003.ms` | 268614300 | `8a4f8bb326102fa5e58345b8c528a1336b8818dd03eb8b2d06d7af0b76429345` |
| `h10c_27_corner_p1073741789.ms` | 300153839 | `bcb76472cd1918359193beee3d733239864cdafcfd210f223421d692d899339a` |
| `h10c_27_corner_Q.sing` | 324855717 | `9ae28eb9654f736868b22f7ab0d5a06f40acc7e8054af97e4cc9aa8a96cbb256` |
| `h10c_37_corner_Q.ms` | 914216317 | `2291380b31f4009601b321690aaa29ca76dac824ab50898cbdb53ee24b946ea1` |
| `h10c_37_corner_p32003.ms` | 743985452 | `993ebf1322f3a51623e3d1ba210b9c6c61fcd275d4f88cb2e0d3869689c61070` |
| `h10c_37_corner_p1073741789.ms` | 844889923 | `2f0d32f6c9cac4cb2a5b2594db08711279ed930b525f5f86cf200ee375c50d4d` |
| `h10c_37_corner_Q.sing` | 914291413 | `db43bd247cd1076fb183ec4c413b2b09b7a0fa4b1979df70031840c171f014ce` |
| `h10c_25_edge_Q.ms` | 24353167 | `a5b234e19b0f20a87632fd3fe69459466fbbfafe9f0a369956eb1e4bb28cb429` |
| `h10c_25_edge_p32003.ms` | 20110253 | `a9b9484b9a0d93dfdb9265b2cd11c5fdb6ceeb0ca19fa99f1761bae5da8e3a1a` |
| `h10c_25_edge_p1073741789.ms` | 22565207 | `61748fc232c9dbd8a047b090e9baa79977c0cbc6225435fd1cbe59806e723a89` |
| `h10c_25_edge_Q.sing` | 24372533 | `6d6a01c5064ae5d3d8ad129eee9fd045d49a519cef282b0c805b7d303d95008b` |
| `h10c_27_edge_Q.ms` | 62769772 | `dd9964ba02a358f3869d9570a4ffea6fbea5cc98b52bcfe6c1661ede75394ba6` |
| `h10c_27_edge_p32003.ms` | 47490513 | `c9760c522cbf5b945cbcd5d26e2ca3603a9e62fabe388ef85d8ed909f1bf1236` |
| `h10c_27_edge_p1073741789.ms` | 53651212 | `49e295c3e7dbef5e7ffedf4211c0c0be06999696fb65d027482fc371f254ff36` |
| `h10c_27_edge_Q.sing` | 62802708 | `424e284d57b43dbba1b539c0556e08faad106e25577ad89cdec0099b54b00ab8` |
| `h10c_37_edge_Q.ms` | 169457854 | `a464309a0871beeebee1be8f1759d4576da78b47158ffe3e2f50c74fb8409e6b` |
| `h10c_37_edge_p32003.ms` | 128909638 | `45cada120431ca604028e6961605e9738146b21d7e4cd9f6f5f53165317a6ef4` |
| `h10c_37_edge_p1073741789.ms` | 146803603 | `2e988f3704dd4ab2ab3f120ce8f710a07f816619a217c4f180e6230fd79bb06e` |
| `h10c_37_edge_Q.sing` | 169498880 | `e7eab2870096d57e9a7c98f4b6367fd68df92d896c1944239f15fc87a6680b87` |


The three `.ms` files of a system carry the same generators; the modular
files have the coefficients reduced to the symmetric range of Z/p with
vanishing terms dropped; no whole generator vanishes mod either prime in
any of the six systems (`dropped_mod_p` empty in every manifest).

## 5. Runs, and the msolve input limit that stops the corner systems

### 5.1. msolve 0.10.1 cannot read the corner inputs (measured)

Local `timeout 600 msolve -f h10c_25_corner_p32003.ms -t 16 -v 2` and the
same for `27_corner`: **segmentation fault (signal 11) after 47 s, during
input parsing**, 7.3 GB / 5.4 GB RSS, no output beyond the seed line. The
nine cluster jobs submitted for the three corners failed the same way
(state FAILED, exit 11 / rc=139, 9-26 s, empty `.out`; table below). The
cause is a size limit of the input reader, not the systems: in v0.10.1
`data_gens_ff_t` (src/msolve/msolve-data.h) stores the input exponents as
one `int32_t *exps` array of nterms x nvars entries with `int32_t nterms`,
and the array index overflows 2^31. Measured boundary on synthetic inputs
with 1894 variables and random bilinear generators: 1080602 terms
(0.95 x 2^31 entries) parses and finishes; 1224682 terms (1.08 x 2^31)
segfaults after 27 s. (Non-blocking adjacent item for the controller: a
sentence on this limit belongs in `cas-pipeline-howto.md` section 2; not
edited here, its digest is frozen in the pipeline's gate entry.) Every
corner export is far above the limit
(terms x (nvars+1): 12.5 G at (2,5), 55 G at (2,7), 163 G at (3,7)); so are
`27_edge` (5.3 G) and `37_edge` (15.1 G). Only `25_edge` (1.25 G) is
readable. There is no newer msolve release (the releases page lists v0.10.1
as the latest, 8 July 2026). A patched build with a 64-bit term index, or
another engine, is the controller's decision; it is not attempted here.
(Done later the same day: section 8, `controller-uniform/cas-pipeline/
msolve-fork.md`.)

### 5.2. What was run

Local, this workstation (32 cores, shared with the other lanes' msolve
runs from 07:28), `timeout 600 msolve -f h10c_25_edge_p32003.ms -t 16 -v
2`, started 07:19: **TIMEOUT at 10:03 wall, exit 124, max RSS 17.3 GB, no
output.** F4 finished two degree-2 rounds (1918 x 106494 matrix, 818 new
basis elements, 418 zero reductions; then 10346 x 143254, 526 new, 7 zero)
and was inside the first degree-3 round (125215 pairs selected of 125216)
when the cap hit. **No verdict; evidence class: none.** Log:
`~/data/jc2-scratch/cluster/h10-exceptional/local_25_edge_p32003.log`. The
two corner attempts (`local_25_corner_p32003.log`, `local_27_corner_...`)
are the parse-time crashes of section 5.1; `37_corner` was not attempted
locally after them.

Cluster jobs (`slurm/submit_msolve.sh`, 32 threads, 12 h, 300 GB, solving
mode, `jc2-` prefix; `SCP_TIMEOUT` raised for the large inputs, the one
change to the script), submitted 15 Sep 2026 06:51-07:19 CEST:

| cluster | job id | input | outcome |
|---|---|---|---|
| acluster | 21750707 | `h10c_25_corner_p32003.ms` | FAILED, exit 11 at parse (15 s) |
| scluster | 2749860 | `h10c_25_corner_p1073741789.ms` | FAILED, exit 11 at parse (10 s) |
| acluster | 21750708 | `h10c_25_corner_Q.ms` (char 0) | FAILED, exit 11 at parse (16 s) |
| acluster | 21750709 | `h10c_27_corner_p32003.ms` | FAILED, exit 11 at parse (17 s) |
| scluster | 2750113 | `h10c_27_corner_p1073741789.ms` | FAILED, exit 11 at parse (9 s) |
| acluster | 21750742 | `h10c_27_corner_Q.ms` (char 0) | FAILED, exit 11 at parse (18 s) |
| acluster | 21750743 | `h10c_37_corner_p32003.ms` | FAILED, exit 11 at parse (21 s) |
| scluster | 2750823 | `h10c_37_corner_p1073741789.ms` | FAILED, exit 11 at parse (13 s) |
| acluster | 21750744 | `h10c_37_corner_Q.ms` (char 0) | FAILED, exit 11 at parse (26 s) |
| acluster | **21750745** | `h10c_25_edge_p32003.ms` | submitted 07:19, see the ledger |
| scluster | **2751308** | `h10c_25_edge_p1073741789.ms` | submitted 07:19 |
| acluster | **21750747** | `h10c_25_edge_Q.ms` (char 0) | submitted 07:19 |

The nine failed jobs were not cancelled (they ended on their own within
half a minute); nothing was cancelled or resubmitted. Fetch and interpret
the three live ones with

    ./fetch.sh acluster 21750745; ./check_msolve_result.py ~/data/jc2-scratch/cluster/21750745/21750745.out
    ./fetch.sh scluster 2751308;  ./check_msolve_result.py ~/data/jc2-scratch/cluster/2751308/2751308.out
    ./fetch.sh acluster 21750747; ./check_msolve_result.py ~/data/jc2-scratch/cluster/21750747/21750747.out

Expectation, stated before the results: the (2,3) stratum system (414
variables, 1005 generators) did not finish its first degree-3 F4 round in
ten minutes; `25_edge` has 946 variables and 2010 generators; a 12-hour
timeout on all three is the likely outcome and carries no evidence.

## 6. Evidence class of any outcome

* mod-p `[-1]` (32003 or 1073741789) for `25_edge`: the edge system at
  (2,5) is empty over the algebraic closure of F_p; **evidence only**.
* char-0 `[-1]` for `25_edge`: no solution over C of that fixed file, i.e.
  of the (2,5) marked corner under (H1)-(H2), (N) and (H4); under
  Corollary 9 this is emptiness of the (R4.10) system at (2,5) with
  c*lambda*kappa != 0; **exact for that pair only**: (R4.9) is a necessary
  condition for every coprime 1<m<n at the H5 shape, and a unit ideal at
  one pair of the family n=3m-1 says nothing about the family, nothing
  about the other two families, nothing about the atlas. A Singular
  liftstd cofactor (the prepared `.sing`) verified by
  `slurm/verify_singular_cofactor_result.py` would be the certificate.
* a solution (`[0, ...]` or a positive-dimensional component): the (2,5)
  marked corner has a supported solution with kappa != 0 on the edge
  stratum; it must then be checked against the original polynomial
  equations by the reconstruction (a,b)=(i,2i-j) before any conclusion.
* timeout or the parse failure: no evidence either way.
* the corner systems: built, hashed, replayable, currently unrunnable in
  msolve 0.10.1; no statement about them.

## 7. Checker

`check_t9_h10_exceptional_systems.py`: pinned H5 blob; the six systems'
table; the torus action on all prescribed entries for h=2,3,5,7 and the
kappa exponents; for every system: support (4) membership, all prescribed
entries at c=lambda=1, delta-orders and coordinate counts, the rows at two
random rational points against -J_(x,y)(P,Q)+kappa computed independently
in the original plane with flint (the chart identity, determinant -1), the
row range and the symbolic vanishing of the two extreme rows of (R4.10);
the m=2 periods byte-identical to the (2,3) builder's and the m=3 periods
against U3's bivariate binomial oracle; the `--face` option against a
direct expansion; the on-disk exports against the manifests when present;
and the full deterministic rebuild of `25_edge` with the sha256 of its
three msolve texts, its symbolic rows against the numeric rows, and the
elimination replay (closed forms solve their pivot generators, every
reduced generator equals its source, every dropped generator vanishes, at
random points of the remaining variables). 54 checks, 42 s on this
workstation at load average 21 (about 30 s idle), inside its 55-second
deadline; the structural checks of the six systems run in fork workers,
the rebuild uses 12. `--full`
does the rebuild and replay for all six: 91 checks PASS in 1894 s (peak
45 GB), i.e. all six manifests, including the two built by earlier
revisions of the builder, are reproduced bit-for-bit by the committed
code; `--system KEY` for one. No Groebner computation, no msolve call, no emptiness claim.

## 8. Runs with msolve-int64

15 September 2026, later the same day (T9 helper, lane t9ms). The
controller's decision of section 5.1 was taken: a patched msolve with a
64-bit input term index. The patch, its tests and the cluster builds are
documented in `controller-uniform/cas-pipeline/msolve-fork.md` (fork
<https://github.com/itpplasma/msolve>, branch `int64-exponent-index`,
commit `726aa95` off `v0.10.1`; unified diff `controller-uniform/
cas-pipeline/msolve-int64-exponent-index.patch`, 4 files, +53/-37). In
one sentence: every index into msolve's dense `int32_t` exponent array
(`nterms x nvars` entries) is now `int64_t`; the storage, the neogb API
and the algorithms are untouched, so the outputs on inputs below the old
limit are byte-identical to stock (checked on `collapsed_m3n4_fp.ms` and
five msolve sample systems), and a synthetic input of 1.035 x 2^31
entries that crashes stock 0.10.1 runs through and returns a reduced
Groebner basis equal to its input term for term. Nothing in this section
changes the evidence classes of section 6: a run of a corner file with
`msolve-int64` is a run of the same fixed file with the same algorithm.

Local test of the (2,5) corner with the patched build (this workstation,
`msolve -t 16 -v 2`, 10-minute cap, `local_25_corner_p32003_int64.log`
under `~/data/jc2-scratch/cluster/msolve-int64/`): `h10c_25_corner_p32003.ms`
(1894 variables, 3602 generators, 6574528 terms, 12.5e9 exponent entries)
**parses** (46.3 GB RSS at the cap; stock 0.10.1 segfaulted at parse,
section 5.1), finishes its first degree-2 F4 round (3600 x 448059 matrix,
density 0.41%, 1739 new basis elements, 418 zero reductions, 213 s real)
and is selecting the second degree-2 round (1173 pairs of 316550) when the
cap hits: **TIMEOUT, exit 124, no verdict, evidence class: none.**

Cluster jobs, submitted 09:03-09:19 CEST with `slurm/submit_msolve.sh`
(`MSOLVE_BIN=msolve-int64`, the new override; `SCP_TIMEOUT=1800`), 24 h
each, solving mode, `jc2-` prefix. Memory and threads deviate from the
uniform 32 threads / 300 GB of the earlier rounds where the parse alone
cannot fit: the exponent array is 4 x terms x nvars bytes, i.e. 50 GB at
`25_corner`, 220 GB at `27_corner`, 650 GB at `37_corner` (21 GB and
60 GB at `27_edge`, `37_edge`), so the two large corners are given most of
a node (acluster nodes: 64 cores, 967 GB; scluster: 96 cores, 1160 GB;
both partitions have no time limit) and, because both schedulers select
by cores only (`SelectTypeParameters=CR_CORE`, memory is not a consumable
resource there), the whole node's core count as thread count so that no
other job shares the node's memory. The p = 32003 files run on acluster
(10 idle nodes at submission), the char-0 files on scluster (no idle node
at submission: the 96-thread (3,7) job waits for a free node). Every input
is the file of section 4, re-copied and re-hashed by the job script
(`binary:`/`banner:`/`sha256:` lines in each `.slurm.log`; every input
hash below was read back from those lines and equals the section-4 table;
the binary hashes are acluster `db10de3b...`, scluster `a3ceb99e...`).

| cluster | job id | input (sha256) | threads / mem | state at submission |
|---|---|---|---|---|
| acluster | **21750764** | `h10c_25_corner_p32003.ms` (`92af4f8d...7f7a84f`) | 32 / 300 G | submitted 09:03, RUNNING on node31; parsed, two degree-2 F4 rounds done by 09:21 (second: 19500 x 526818, 1166 new, 7 zero) |
| acluster | **21750765** | `h10c_27_edge_p32003.ms` (`c9760c52...f1bf1236`) | 32 / 300 G | submitted 09:03, RUNNING on node4; parsed, first degree-2 round |
| acluster | **21750766** | `h10c_37_edge_p32003.ms` (`45cada12...317a6ef4`) | 32 / 300 G | submitted 09:05, RUNNING on node4; parsed, first degree-2 round |
| acluster | **21750768** | `h10c_27_corner_p32003.ms` (`8a4f8bb3...b76429345`) | 64 / 600 G | submitted 09:08, RUNNING on node18; parsed (55e9 entries) by 09:21 |
| acluster | **21750770** | `h10c_37_corner_p32003.ms` (`993ebf13...89c61070`) | 64 / 900 G | submitted 09:18, RUNNING on node24; parsing (163e9 entries, 650 GB) at 09:21 |
| scluster | **2756204** | `h10c_25_corner_Q.ms`, char 0 (`69fbb8f1...459144c8`) | 32 / 300 G | submitted 09:03, RUNNING on node7; parsed, degree-3 round (473898 pairs) by 09:21 |
| scluster | **2756236** | `h10c_27_edge_Q.ms`, char 0 (`dd9964ba...75394ba6`) | 32 / 300 G | submitted 09:04, RUNNING on node5; parsed, degree-3 round (702598 pairs) |
| scluster | **2756366** | `h10c_37_edge_Q.ms`, char 0 (`a464309a...b8409e6b`) | 32 / 300 G | submitted 09:06, RUNNING on node5; parsed, first degree-2 round |
| scluster | **2756575** | `h10c_27_corner_Q.ms`, char 0 (`af6f9ae5...8d3488d2`) | 64 / 600 G | submitted 09:10, RUNNING on node19; parsed by 09:21 |
| scluster | **2756890** | `h10c_37_corner_Q.ms`, char 0 (`2291380b...4b946ea1`) | 96 / 1100 G | submitted 09:19, PENDING (Priority: waits for a whole 96-core node) |

The three `25_edge` jobs of section 5.2 (stock msolve, 12 h) were left
running; nothing was cancelled. Fetch and interpret as in section 5.2
(`./fetch.sh CLUSTER JOBID; ./check_msolve_result.py ...`). Expectation,
stated before the results: the (2,3) stratum system and `25_edge` did not
finish a degree-3 F4 round in ten minutes locally; the corner systems are
2-3x larger in variables and 5-30x in terms; 24-hour timeouts on most or
all of the ten jobs are the likely outcome and carry no evidence. A
finished job is read by section 6: mod-p `[-1]` is evidence only, char-0
`[-1]` is exact for the fixed file, anything else is what it says.

## Controls and what is not claimed

No emptiness, no status change, no statement about any (m,n) other than
the fixed files. The corner systems are exactly (R4.10) up to (N); the
edge systems add (H4). The angular-face option encodes an unverified
claim and is not exported. The msolve limit is a property of the tool at
these sizes, verified on synthetic inputs, not a property of the systems;
its removal (section 8) changes the tool's reach, not any evidence class.
The (2,3) precedent (`t9-h5-order27-system-20260914.md`) and its job
ledger entries remain as they were; this note adds the rows above to the
lane's ledger (`slurm/job-ledger-20260914.md`).

## For integration (controller; nothing here edits PLAN.md or the graph)

Suggested graph node, after the pattern of `t9-h5-order27-finite-system`:
id `t9-h10-r49-family-probe-systems`, status EXACT-COMPUTATION-SELF-AUDIT,
files: this note, `check_t9_h10_exceptional_systems.py`,
`controller-uniform/cas-pipeline/h10_exceptional_systems.py`; depends_on
the H9 continuation node that carries (R4.9)/(R4.10) once merged, plus
`direct-h5-laurent-d6-reduction` (support/faces/chart) and the H10 node
carrying Corollary 9 for the edge variants; result: the six fixed systems
with their hashes, the msolve input limit and its removal in the fork
(`controller-uniform/cas-pipeline/msolve-fork.md`, the `.patch` beside
it), the (2,5) edge runs and the ten `msolve-int64` runs; boundary:
no verdict, fixed pairs only, (R4.9) necessary-condition scope. Frozen
entry: `command: [python3 check_t9_h10_exceptional_systems.py]`,
`cap_seconds: 120`, `extra_files:` the six manifests under
`controller-uniform/cas-pipeline/h10-exceptional/` (the checker reads
them). The `.ms` files stay outside the repository.
