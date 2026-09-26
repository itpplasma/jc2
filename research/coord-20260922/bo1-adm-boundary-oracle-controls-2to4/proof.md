# Control (2) boundary audit, controls (3)-(4) citations, and corrected GI3 test

Claim: check the stub-producer boundary model (control 2), record the
bb2 and short-stub controls (3)-(4) with their actual source status, and
correct bo1's third inverse-coefficient calculation on the marked carrier.
Evidence status: EXACT-COMPUTATION-SCOPED for the encoded graph arithmetic,
ray valuations, and corrected GI3 residue calculation. Controls (3)-(4)
are citations only here. In particular, the cited bn1 classification is
AUTHOR-PROOF and explicitly unreviewed; the short-stub theorem has its own
scoped Luna review but is not recomputed in this packet.
Source base used for the control records: origin/main `94a2552d`.
Audit checkout: `14136ca10d7b99c485ac3762d5bc8f1f25d84964`.
Cell: row 8c, ADMISSION (FA/19-22 RED (b1)/(b2); bn1-adm-boundary-mmp
mechanism (b)).
Mechanism: compare the blow-up and valuation facts for control (2), then
solve the inverse-series substitution through order three and test the
resulting differential. Depends on: `row8c-stub-producer-low/proof.md`
(control 2 source); `bn1-adm-boundary-mmp-classification/proof.md`
(control 3 citation); `row8c-actual-chart-admission-low/short-stub-coordinate.md`
and its scoped review (control 4 citation); `row8c-second-leading-integral-low/proof.md`
(carrier and GI2); and the reviewed bn3 reconciliation below. These are
not fresh checks of every control in the cited classification. First gap:
no new bb2 per-divisor table or separate source graph for control (4) is
computed here. The former GI3 mismatch is resolved by the corrected
calculation and reviewed reconciliation.

## Control (2): stub-producer boundary and valuation data

Source: `row8c-stub-producer-low/proof.md` s.1-3. Chain L-A-B-D0-E-C
(satellite/free blow-ups of P2 at [1:0:0], t=1/x,z=y/x), with M a free
point on E (`b=1+ac`). `G=x^2y(x^5y^3-1)`, `P=G^2, Q=G^3` (so `P^3=Q^2`
identically: **J=0**, not dominant — this control tests boundary
geometry, not a Keller mate).

**Route 1** (source narrative: satellite blow-up +1/+1 bookkeeping,
independently re-derived from the construction paragraph, not copied):
self-intersections and `a(D)=1+ord_D(dx^dy)` via `a_new=a(D)+1` (free)
or `a(D1)+a(D2)` (satellite), starting `a(L)=-2`:

| D | self-int | a(D) |
|---|---|---|
| L | 0 | -2 |
| A | -2 | -1 |
| B | -3 | 0 |
| D0 | -2 | 1 |
| E | -2 | 2 |
| C | -3 | 1 |
| M | -1 | 3 |

Matches the source's stated `a(E)=2, a(M)=3` (Lemma C module) exactly.

**Route 2** (`control2_dualgraph.py`) encodes the stated graph and
computes its intersection determinants; it also evaluates `v(x)=-p,
v(y)=q-p` on the listed primitive toric rays. The exceptional 6x6
submatrix has determinant 1. The script prints numerical eigenvalue
approximations as a diagnostic, not an exact inertia certificate. The
full matrix includes L, the retained P2 line of self-intersection zero,
so it is not the negative-definite contracted boundary. The ray
calculation reproduces `v_E(x)=-3,v_E(y)=5`; M is the free blow-up at
`b=1` and has the same values. The script does not derive all
self-intersections or discrepancies independently: it consumes the
listed graph. The independent construction, exact inertia, and
adjunction reconstruction are documented in the scoped review of
`row8c-stub-producer-low`.

`v_D(G),v_D(P)=2v_D(G),v_D(Q)=3v_D(G)` (from `v_D(x^5y^3-1)=
min(5v_D(x)+3v_D(y),0)` plus `v_D(x^2y)=2v_D(x)+v_D(y)`; `v_E,v_M`
cross-checked vs. source's stated `v_E(G)=-1`, `G|_{M°}=c` i.e. `v_M(G)=0`):

| D | v_D(G) | v_D(P) | v_D(Q) | a(D) | Lemma C at D |
|---|---|---|---|---|---|
| L | -11 | -22 | -33 | -2 | n/a |
| A | -7 | -14 | -21 | -1 | n/a |
| B | -3 | -6 | -9 | 0 | n/a |
| D0 | -2 | -4 | -6 | 1 | n/a |
| E | -1 | -2 | -3 | 2 | **YES**: f=G, v_E(f)=-1 |
| C | 0 | 0 | 0 | 1 | n/a |
| M | 0 | 0 | 0 | 3 | regular (Lemma C s.1 needs ord>=2,3; here 0,0, stronger) |

`ord_D(J dx^dy)`: **vacuous** — J≡0 (P^3=Q^2 dependency), no divisorial
order to report; matches `bn1-adm-boundary-mmp-classification`'s control
table ("stub producer | s.2 Step 1, same reason [as bb2]: not dominant").

**Lemma C: PASSES** (f=G, v_E(f)=-1, a1=a2=0, cusp normal form, same
mechanism as bb2). **Lemma T: FAILS at Step 1** (not dominant, kernel
`(P^3-Q^2)`, `k_E=infinity != 7`) — same line as bb2 (control 3), but
EARLIER than control (1) (Step 4, `v_E(J)=-3`, `k_E=4`): weaker instance.

## Control (3): bb2 12-curve tree, P^3=Q^2 — cited, not re-derived or reviewed here

From `bn1-adm-boundary-mmp-classification/proof.md` s.3 (that file labels
its claim AUTHOR-PROOF and says "No review"): 12-curve tree unimodular,
signature (1,11), `a=(3,2,-1,-4,-15)` on the twig, poles (2,3) on E1
regular on M. **Lemma C: PASSES** (f=x', a1=a2=0, bb2 s.2). **Lemma T:
FAILS at Step 1**, same reason as control (2): `P^3=Q^2` gives J=0,
kernel `(P^3-Q^2)`, `k_E=infinity`. The full per-divisor
`(a(D),v_D(P),v_D(Q))` table over all 12 curves was NOT recomputed this
session. These facts are a source citation, not a reviewed result from
that classification packet. The dependence `P^3=Q^2` still makes the
Lemma T failure immediate; no bb2 exclusion follows here.

## Control (4): short-stub coordinate theorem — cited; separated from control (2)

`row8c-actual-chart-admission-low/short-stub-coordinate.md` Statement A
is conditional: if a completion of the original plane has the stated
`M(-1)-E1(-1)-E2` incidence, its pencil gives a polynomial coordinate
with `v_M(f)=-1`. The theorem has a separate scoped Luna review. Control
(2)'s retained valuation admits no such coordinate, by the cited
coordinate-pole theorem, so no completion preserving that same
valuation can meet Statement A's hypotheses. This separates the two
carriers; it is not a contradiction between the results. Control (2)
itself has neighbor E of weight -2 and valence three, not the short-stub
graph.

## Corrected layer-3 primitive test: zero residue

The original packet falsely reported failure with residue -2905/11664.
The committed `../bn3-adm-bo1-gi3-layer3-reconcile/proof.md` and its
scoped review identify the first error: a forward Taylor coefficient
was mislabeled as an inverse-series coefficient. That rejection stands.

For a=B^6(B-1)^4, b=-B^3(B-1)^3(B+3)/2, c=B^2(B-1)^2,
and u=B w^2 with B=w^3+1, write p1=b/a, p2=c/a. Substituting
t=v1/Z+v2/Z^2+v3/Z^3 into
Z*t=u+(u*p1/6)t+u*(p2/6-5*p1^2/72)t^2+O(t^3) yields

    v1=u, v2=u^2*p1/6, v3=u^3*(p2/6-p1^2/24).

The repaired `layer3_primitive_residue.py` evaluates this genuine v3.
`layer3_residue_crosscheck.py` solves the substitution equations before
taking a Laurent expansion. Both scripts pass; the first gives residue
zero at all three points over B=0, at w=0, and at infinity. The second
finds zero coefficient of eps^-1 at w=-1. These checks agree with the
independently reviewed bn3 reconciliation, whose separate Fraction
reversion, actual-polynomial layer extraction, and positive Keller-pair
control identify the same inverse coefficient. The corrected control
passes GI3; it does not construct a polynomial Keller mate.

## Remaining scope

Controls (3)/(4) remain citations, not fresh computations. The bn1
classification citation is AUTHOR-PROOF/unreviewed; the short-stub
theorem is separately reviewed with its stated hypotheses. The GI3
conflict is resolved by the corrected inverse coefficient and the
reviewed reconciliation. This packet supplies repaired provenance and
no new row-8c exclusion.

## Audit replay and frozen source references

On checkout `14136ca10d7b99c485ac3762d5bc8f1f25d84964`, SymPy 1.14.0:

- `timeout 120 python3 layer3_coeff_check.py` recovers the stated
  corrected `a,b,c` from the displayed original polynomial.
- `timeout 120 python3 layer3_primitive_residue.py` exits zero and gives
  zero residues over `B=0`, at `w=0`, and at infinity.
- `timeout 120 python3 layer3_residue_crosscheck.py` exits zero and gives
  zero coefficient of `eps^-1` at `w=-1` after solving the series
  substitution.
- `timeout 120 python3 control2_dualgraph.py` exits zero and returns both
  determinant-one results; its numeric eigenvalues remain diagnostic.

SHA-256 of the audit programs:

```text
control2_dualgraph.py          786fb1d1ce65db51a9d79113cfaf1f162c5f4846df37a284e8fc5230acee1357
layer3_coeff_check.py          e25e15bc96f004ea1f5b9a49e1d28723779b0d4a333fc57d0fc3afeead3ce080
layer3_primitive_residue.py    f9c8e4c46a478961719b89558dc109fc89cf25974bbfa503e1b2cd9bc14e453b
layer3_residue_crosscheck.py   a6afae60eb132a1c3819566a7a7dd1e41de20b4c74cf3fab21c707860a10193a
```

Frozen sources consulted: the stub-producer proof/review hashes are
`c95c95e05b2590a45f86ed789867decc7fe9b041785d66225f657342551f7a6e` /
`e947a15e1cc8989c4fc7b2e9fefe25212565798661a47c0fb82d1ce3a3c562e6`;
the cited bn1 classification proof is
`b3a36435fe1a8c1301f8ed2f12d198bc6c5df907292bb4af9495d1d9546c6bdf`
and has no review; the short-stub proof/review hashes are
`2ebc63f5c03263bb6d67061e6530a548a206321e791f99658433023cd840273f` /
`0bfc821f6212f4bbe1e2f71f8733c550d2fd16d8cf1a0ec0de95946f0c91e286`;
the bn3 reconciliation proof/review hashes are
`af4186a40296aa2e917fdbe615f54ae8b56b1f1498bbd3525be87da31cca10ae` /
`844f760e275fe05051fd9c461c7969932ed6ba32d99eb1c35466bf1ecd8c9f3f`.
