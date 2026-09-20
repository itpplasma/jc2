# A3/A1: the M1 pole, the codifferent, and the source-volume pairing

20 September 2026. **PASS WITH SCOPE / exact local adapter only.** This note
freezes the A3/A1 calculation requested from the M1 route. It does not reprove
M1, does not produce a Keller-specific contradiction, and makes no A0 or JC2
claim.

## Frozen inputs

The frozen source base is `main=origin/main@719b07773b1656beddae88f5113436fe4abfda6e`.
The first read occurred at `1a4ffd40ace66207a3e1270682de88ce8773422e`; its
only intervening file was an unrelated C0 review-contract file, so the listed
source paths are byte-for-byte unchanged between the two commits. The worktree
had concurrent uncommitted
files; none was edited here except this new note, and no PLAN, graph, or route
ledger file was touched.

The load-bearing source hashes are:

| input | SHA-256 |
|---|---|
| `docs/proof.md` | `fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534` |
| `docs/finite-boundary-carrier.md` | `6e2f9611466bd81070350c93b1881a73ad53ede1af10df59b461e5eabddeb9a1` |
| `docs/conductor-companion-intersection.md` | `99618fc8a0daab16adae2651359b333cb4f8a6f5fe7d8d62790ff6c3e612ee1f` |
| `docs/paper-producer-obstructions.md` | `81ab314f84574706042707eed285851523e442c07a95ceccdaadf6213af9d84c` |
| M1 author `151-quasi-finite-trace-dichotomy-author.md` | `87a482a5e61d2bed4ae09610240ddb0e79578c1813234b5c43e788c832a6e23e` |
| M1 review `153-quasi-finite-trace-dichotomy-review.md` | `ae032612dfa170bcef9e9ffd15aa20ca47663788da28f4d98cc0e540af109280` |
| trace-ideal note `07-trace-ideal-codifferent-and-valuative-test.md` | `4875db32054d70bfe4e4aec8e133269652923449f4002c3d024497bf8a0172f0` |
| trace-ideal review `126-trace-ideal-review.md` | `2976ca0dbeb260fbfac76104f7b65d075021202a3838226586ea5d0fc418a68d` |
| filtered-codifferent author note | `15126352cb1b3c5c0a7d5dd9aef428b105d113959b105b8c13d678223ceb9330` |
| filtered-codifferent review | `38d318b02f391bbf10fb37e88dbc0ef76cc1d36b1dcc2fdda91e01b0f39cb42d` |
| literal quadratic note 168 | `98093bf84cbc6346666afa4e1405f9acd9fd269246185987c377af7e662efb99` |
| literal quadratic checker 168 | `607fde940b2f549027d2e38a32a0003de218f0f957be74c34e4f8fb100c343f1` |
| literal quadratic receipt after replay | `132eb07bd4c75dccf8d3bf8295b62d3ce5fd93c6a5d42b7a739e44d1c883f692` |
| common-record note 171 | `89ed1e8ed20742b902060bb92e4e2be33a698fd0217b16254d64b8ac72b3e7a7` |
| common-record checker 171 | `e6e2a72d71a7ac350afb78a094f0950f95027602be48e665d5ebb95aeaefc755` |
| common-record receipt after replay | `5409bc1784fdc9df3a7362dc54eeab910da40ef0cad314716e5ba79f1778c277` |

The primitive-conductor control used below was also replayed from note
`38675307e55c12c878542cb1e75c1909073658eaff1a238acd749ba73115b45a`, checker
`28c29d5166b2ad5a882d5d9597d4a85f3e3be0da878a6f474ba83c68bac94437`, and
receipt `716f380b9ee332a601f80b9e4f5262a22b92c242b2a2f3bcc315caf6470de69b`.

## 1. Exact codifferent threshold at a target DVR

Let \(R=A_{(h)}\) be a target height-one DVR with uniformizer
\(\pi=h\), let \(\mathcal A\) be the finite normal algebra in the source
field, and let \(q\) run over its DVR branches above \(h\). Write
\(\nu_q(u_q)=1\), \(\nu_q(\pi)=e_q\), and
\(f_q=[\kappa(q):\kappa(h)]\). In characteristic zero, after strict
henselization and completion,

\[
 R\subset S_q,\qquad \pi=\text{unit}\,u_q^{e_q},
 \qquad S_q^\vee=u_q^{1-e_q}S_q,
\]

and the codifferent quotient has length

\[
 \operatorname{length}_R(S_q^\vee/S_q)=f_q(e_q-1).
 \tag{A3.1}
\]

This is the reviewed finite-DVR calculation. It is exactly the local term in
the finite carrier

\[
 \ell_R(A^\vee/A)=\sum_q f_q(e_q-1),\qquad
 \ell_R(A/I_Z)=\sum_{q\subset Z}f_q,
\]

so that

\[
 \ell_R(C_F)=\sum_{q\subset Z}e_qf_q.
 \tag{A3.2}
\]

The second summand in (A3.2) is essential: a removed unramified sheet has
\(e_q=1\), contributes nothing to \(A^\vee/A\), but contributes to
\(A/I_Z\).

For \(z=x\) or \(y\), put

\[
 a_q(z)=\max(0,-\nu_q(z)),\qquad
 \rho_j(z)=\max\bigl(0,-\operatorname{ord}_h\operatorname{Tr}(z^j)\bigr).
\]

Retained branches have \(a_q(x)=a_q(y)=0\). The exact codifferent
implication is

\[
 \rho_j(z)>0
 \Longrightarrow z^j\notin\mathcal A^\vee
 \Longrightarrow
 \exists q\colon j\,a_q(z)>e_q-1,
\]

or, equivalently in integer valuations,

\[
 \rho_j(z)>0\Longrightarrow
 \exists q\colon j\,a_q(z)\ge e_q.
 \tag{A3.3}
\]

Conversely, the valuation of each conjugate slot is
\(j\nu_q(z)/e_q\), so the nonarchimedean triangle inequality gives the
coefficient-sensitive upper bound

\[
 0\le \rho_j(z)
 \le \left\lfloor j\max_q\frac{a_q(z)}{e_q}\right\rfloor.
 \tag{A3.4}
\]

Cancellation can make the inequality strict. M1 supplies the independent
combinatorial statement that a mixed retained/missing divisor produces a
pole in some \(z^j\), \(1\le j<N\), for \(N=[L:K]\ge2\); it supplies neither
the value of \(j\) nor a lower bound for the pole coefficient. Combining M1
with (A3.3)--(A3.4) is the exact local A3 output. It is not a Keller
incompatibility.

The finite carrier does **not** bound \(a_q(x)\) or \(a_q(y)\): its recorded
numbers are \(e_q,f_q\), not coordinate pole orders. Thus no bound of the
form \(\rho_j\le\Phi(\ell_R(C_F))\) is available from that record alone.

## 2. What the primitive-presentation conductor does and does not add

The separate primitive-conductor record is the following exact adapter. For
an integral primitive element \(\theta\), put \(B=R[\theta]\), let \(f\) be
its monic minimal polynomial, and \(\delta=f'(\theta)\). Then

\[
 \delta\,\mathcal A^\vee=(B:\mathcal A),
 \qquad
 \nu_q(\delta)=e_q-1+c_\theta(q),
 \tag{A3.5}
\]

where \(c_\theta(q)\) is the conductor exponent of this *primitive
presentation*. This is not the conductor of the target curve
\(\Delta=\pi(Z)\). The latter has generator \(H_i(t_i)\) on a normalized
target component and controls the finite companion intersection; at its
generic smooth point its conductor order is zero.

Equation (A3.5) yields a genuine conditional, coefficient-sensitive bound.
If one separately certifies

\[
 \delta z^j\in\mathcal A\quad\text{at every branch over }h,
 \tag{A3.6}
\]

then \(D_\theta=N_{L/K}(\delta)\in R\) clears \(z^j\) (use
\(D_\theta/\delta\in B\subset\mathcal A\)), and hence

\[
 \rho_j(z)\le \operatorname{ord}_h(D_\theta)
 =\sum_q f_q\bigl(e_q-1+c_\theta(q)\bigr).
 \tag{A3.7}
\]

Locally, (A3.6) is the explicit inequality

\[
 j\,a_q(z)\le e_q-1+c_\theta(q)\quad\text{for all }q.
 \tag{A3.8}
\]

No current record proves (A3.6) for \(z=x\) or \(y\). In particular,
\(\delta\operatorname{Tr}(z^j)\) cannot be substituted for
\(\operatorname{Tr}(\delta z^j)\), since \(\delta\) is generally a source
element, not a scalar in \(R\). The safer scalar adapter is: if an actual
\(\gamma_z\in R\) is supplied with \(\gamma_z z\in\mathcal A\), then

\[
 \rho_j(z)\le j\operatorname{ord}_h(\gamma_z).
 \tag{A3.9}
\]

The finite-normalization record supplies neither such a universal
\(\gamma_x,\gamma_y\) nor a strict inequality contradicting (A3.3). The
primitive identity (A3.5) therefore remains a bound conditional on a missing
source-coordinate membership test.

## 3. Genuine local duality and the source-volume twist

Finite flat duality gives a real pairing, not a formal “trace-zero class.”
For \(z\in L\), define its principal-part functional

\[
 \partial_z:\mathcal A\longrightarrow K/R,\qquad
 b\longmapsto[\operatorname{Tr}(zb)].
 \tag{A1.1}
\]

Then \(\partial_z=0\) exactly when \(z\in\mathcal A^\vee\). After choosing
\(d\pi\), the local residue pairing

\[
 ([r],g)\longmapsto \operatorname{Res}_{\pi=0}(r\,g\,d\pi),
 \qquad [r]\in K/R,\quad g\in R,
 \tag{A1.2}
\]

detects every finite principal part: a pole of order \(m\) is detected by a
test jet \(g=\pi^{m-1}\). Thus an M1 pole with \(b=1\) is a genuine nonzero
local duality functional. This is the precise local A1 statement.

At a smooth target point with tangent parameter \(t\), take
\(\omega_R=d\pi\wedge dt\). Relative duality identifies

\[
 \mathcal A^\vee\otimes_R\omega_R
 \simeq \operatorname{Hom}_R(\mathcal A,\omega_R),
 \qquad z\longmapsto(b\mapsto\operatorname{Tr}(zb)\omega_R).
 \tag{A1.3}
\]

For a Keller source, \(dx\wedge dy=\kappa^{-1}\pi^*\omega_R\) on the
original open. In the local model \(\pi=u_q^{e_q}\) (up to a unit),

\[
 u_q^{1-e_q}\,d\pi=e_q\,du_q
 \quad\text{up to a unit}.
 \tag{A1.4}
\]

Therefore the source-volume twist cancels precisely the codifferent pole:
\(\mathcal A_q^\vee\,d\pi\) is regular. This is a genuine
Grothendieck-duality/source-volume pairing, but it is not a vanishing
theorem. It converts a codifferent defect into a regular dualizing form; it
does not make the principal-part functional (A1.1) zero.

The unramified missing case is decisive. There \(e_q=1\), so the volume has
no \(e_q-1\) zero and \(A^\vee/A\) sees no defect, while \(A/I_Z\) still sees
the removed sheet. A separate global boundary-vanishing theorem would be
needed to kill the A1 residue. No such theorem is in the reviewed records.

## 4. Exact controls

The following commands were replayed with Python 3.14.6; all exited zero.

| command/result | scope |
|---|---|
| `check_quasi_finite_trace_dichotomy.py` → `PASS_EXACT_M1_SUPPORTING_CONTROLS_WITH_SCOPE` | reviewed M1 valuation controls; explicitly not Keller trace regularity |
| `check_trace_ideal_controls.py` → `PASS_WITH_NEGATIVE_CONTROL` | cyclic/symmetric/torus trace-ideal controls |
| `check_fiber_trace.py` → `PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW` | 12 \(F_m\) and 18 Newton controls |
| `check_sharp_coordinate_trace_cutoff.py` → `PASS; N=2,\ldots,8` | endpoint cutoff; non-Keller |
| `168/.../check_y1_actual_nonproper_record.py` → `PASS_EXACT_ACTUAL_NONPROPER_SOURCE_RECORD_WITH_SCOPE` | literal \(F=(x,y+xy^2)\), non-Keller |
| `171/.../check_y1_y2_common_record_assembly.py` → `PASS_EXACT_SOURCE_LABELLED_Y1_Y2_COMMON_RECORD_WITH_SCOPE` | same literal source; non-Keller |
| `check_conductor_primitive_replay.py` → `PASS_EXACT_CONDUCTOR_PRIMITIVE_NONKELLER_CONTROL` | exact conductor identities; \(J\) divisible by \(H^2\), not Keller |
| `164/.../check_y1_etale_quotient_control.py` → `PASS_EXACT_LITERAL_Y1_FINITE_ETale_S3_CONTROL_WITH_SCOPE` | literal finite-etale quotient; non-Keller |

The most relevant falsifier is packet 168. On \(U=0\), its retained and
missing branches both have \(e=f=1\), while

\[
 \operatorname{Tr}(x)=2U,\qquad
 \operatorname{Tr}(y)=\operatorname{Tr}(W/U)=-1/U.
\]

Thus \(\rho_1(y)=1\) with zero codifferent length at the missing branch;
the receipt explicitly records `source_pair_is_keller: false`. The cyclic
control \(U=s^e,V=t\) has codifferent generator
\(1/(e s^{e-1})\) and an automatic trace-ideal inequality. The torus with
both axes missing gives a strict valuative deficit but is not an original
\(\mathbb A^2\) source. The \(F_m\) family has the endpoint lower trace pole,
while \(G_N=(xy,y^N)\) exhibits root-of-unity cancellation outside the
quasi-finite hypothesis. Finally, triangular Keller automorphisms have
\(N=1\) and therefore no M1 lower-trace range; they are a sanity control,
not an A3 input.

## Verdict and first unsupported bridge

**Result:** retain (A3.3), (A3.4), (A3.7)--(A3.9), and the genuine local
pairing (A1.1)--(A1.4) as reviewed/scoped adapters. They are exact and
coefficient-sensitive where their displayed membership hypotheses are
actually supplied. The current finite-normalization/conductor record does
not supply those hypotheses for \(x,y\), and the source-volume pairing does
not force its principal part to vanish.

The first unsupported Keller bridge is therefore the conjunction

\[
 J(P,Q)\in\mathbb C^*\ \Longrightarrow
 \begin{cases}
 \text{a scalar source conductor/denominator for \(x,y\) satisfying a strict}\\
 \text{bound incompatible with the M1 witness, or}\\[1mm]
 \text{vanishing of the source-volume residue functional for every M1 pole.}
 \end{cases}
\]

Neither implication follows from the finite carrier, the primitive
presentation conductor, or local duality. In particular, do not identify the
target curve conductor \(H_i\) with a generic coordinate denominator and do
not promote this packet to Keller trace regularity, A0, or JC2 closure.
