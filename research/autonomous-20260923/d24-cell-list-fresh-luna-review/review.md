# Fresh Luna review: d=24 common-chart cell list and C45 correction

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE** for the exact d=24 numerical cell list, conditional on the reviewed chart transport/normalization and the printed-table completeness assertion in GGHV17 §6. The arithmetic filter has no omitted cell within that source scope. **FAIL WITH SCOPE** for bn1's original C45 E1-return transfer: its claimed lower-face multiplicity 22 is false. The corrected C45 exclusion in bn2 s.1–3 has a separate Opus `INDEPENDENT-PASS-WITH-SCOPE` review; I found no scope mismatch in that correction.

## Frozen inputs

- Base commit: `d23f3842787691667a51614eedc15eee6fb96887` (`HEAD` = `origin/main` after fetch; no branch or authority changes).
- bn1 proof: `research/coord-20260922/bn1-chart-d24-cell-list-pole-return/proof.md`, SHA-256 `24a04bbab8c1a6784fadb5c2145d7edf481cb15b3b31237f70beacc66cd51f91`.
- GGHV17 primary PDF: `research/autonomous-20260923/gghv-per-pair-scope-repair-low/sources/1708.07936v1.pdf`, SHA-256 `e04e3bfd88c62346c467ec7c32f5bb236cdcb2ee4796525408c0c8d68632fcdb`.
- Printed table extractions: §5 pp.24–25 SHA-256 `b05a57d7e5197e6ef6c2d8d90114fe5302101af1a53a9a6fe55f8a0cfdb89709`; §6 pp.26–29 SHA-256 `6a2fac40cd2b756bbacce964b1816bd5cc1cb47d7742cf46069e1653d3b05abc`. These match the retained source manifest.
- Reviewed transport and chart inputs read: `gghv-per-pair-scope-repair-low` (Luna IPWS), `gghv-u-degree-transport-low` (Luna IPWS for the used transport lemma), `common-chart-first-d22-low` (Luna IPWS for the chart contract), and `row8c-d22-corner-low` (Luna IPWS for the standard-corner filter).
- C45 correction read: bn2 proof SHA-256 `84fe170623500eec6a3fb77cc5008ba619ec175aec2faadd13aeb14e625465f9`; Opus review SHA-256 `fd0325044f397f684ccbe82d2fdad02bd1cb7a479ce1d4bf0e827a0948175987`.

## Reviewed scope: exact chart census

The chart theorem supplies `g=d/2=12`, `16<=G<=4g+1=49`, ordinary degrees `(2G,3G)`, and u-degrees `(24,36)`. The reviewed standard-pair transport/normalization gives a standard `(2,3)` pair with corner `A0=(a,b)`, `G0=a+b`, and inverse-coordinate degrees satisfying

`G=aM+bN`, `g=ap+bq`, with `M,N>=1`.

If `p,q>0`, then `g>=G0`; the raw table corners in scope all have `G0>=25`, so this is impossible at `g=12`. For a zero u-weight, the reviewed Jacobian-automorphism argument reduces to `(p,q)=(1,0)` or `(0,1)`, and `g` is one coordinate of `A0`. Reading both `(2,3)` and swapped `(3,2)` rows, my separate literal transcription and `Fraction` oracle returns the following complete raw corner list through the d=24 bound:

| `G0` | Initial corners |
|---:|---|
| 25 | `(5,20)` |
| 28 | `(7,21)` |
| 32 | `(8,24)` |
| 33 | `(9,24)` |
| 36 | `(8,28)`, `(9,27)` |
| 40 | `(8,32)` |
| 42 | `(7,35)`, `(12,30)` |
| 44 | `(11,33)` |
| 45 | `(9,36)`, `(12,33)` |
| 48 | `(8,40)`, `(12,36)` |
| 49 | `(7,42)` |

The only corner coordinate equal to 12 is the first coordinate of `(12,30)`, `(12,33)`, `(12,36)`. For each, `12M+bN<=49` with positive integers `M,N` forces `(M,N)=(1,1)`. Thus the only exact admitted-chart numerical cells are `G=42,45,48`; the printed chain rows give one C42 chain, one C45 chain, and five C48 chains (C48a–e). The exact chains, first normals, and denominators of `A1` are reproduced by [oracle.py](oracle.py) and [oracle.log](oracle.log). No omitted printed-table cell or arithmetic filtering error was found.

### Printed-table trust boundary

GGHV17 §6 states that its tables describe the 34 possible shapes through maximum degree 150: 13 family instances and 21 complete chains (9 length one, 11 length two, 1 length three). My oracle transcribes and checks every displayed §6 row's `max(deg P,deg Q)=max(m,n)G0`, filters the exact unordered ratio `{2,3}`, retains the swapped orientation, and checks the chart transport with integer arithmetic. Since `3G<=147`, every cell in this d=24 chart range is within the stated source bound. The source's Algorithm 8/9 completeness is not reimplemented; it remains an explicit imported trust point. Agreement between two transcriptions, including this one, verifies the filtering of the printed table, not the proof that the source algorithm emitted every case.

This result applies **only after** the exact original-plane common TD/T chart hypotheses and reviewed transport are available. It gives no universal admission theorem for arbitrary row-8c Keller pairs and no unrestricted JC2 conclusion.

## First bad bridge in bn1's C45 return, and corrected scope

Bn1's cell list passes at the conditional scope above, but its C45 E1 suffix does not pass as written. For printed `A0=(12,33)`, `A1=(11/3,8)`, type II.a is impossible because `A1` is not integral. Type II.b in GGHV17 Theorem 2.20 gives first direction `(3,-1)`, `l1=3`, and from equation (2.5) `m_lambda=16`, `k0=2`. Clause (13) then has `t=0` and identifies `A0'=(1,0)`. Hence the lower face is `U^2 q(UV^3)`, with `deg q=22` and selected nonzero root multiplicity **16**, not 22. This is the first invalid bridge in bn1's C45 transfer; downstream deductions that use its `(UV^3-alpha)^22` face are unsupported.

Bn2 repairs this with a different argument. Its actual face is `U^2(UV^3-alpha)^16 s1(UV^3)^2`, `deg s1=3`; the auxiliary start is `(22,8)=(2/3)(33,12)`, so Corollary 7.4 supplies sixth powers. After the actual E1-centre shear, the pole value on `omega=(1,-3)` is 2. The proof's split positivity argument reaches a genuine edge whose endpoint must lie in `6Z^2`, contradicting that value. The independent Opus review reconstructs this argument and passes s.1–3 at the exact C45 chart/E1 contract. Its s.4 auxiliary-locus computation and s.5 extension notes are outside that review scope and are not needed for the C45 exclusion.

## Non-claims

- No d=24 chart cell is constructed as a Keller pair; the list is a necessary numerical census.
- No universal theorem admits every row-8c source to the common chart.
- No E1-return verdict is given here for C42 or C48a–e; those require separate reviews.
- With C42 and C48 still unresolved here, the d=24 list plus C45 exclusion does not imply the even-degree floor `d>=26`.
- No unrestricted Jacobian conjecture conclusion is claimed.

## Reproduction

From the repository root, run:

```sh
python3 research/autonomous-20260923/d24-cell-list-fresh-luna-review/oracle.py
```

The script uses only `fractions.Fraction` and integer arithmetic. It does not import or read bn1's `cells.py`, `edges.py`, `aux.py`, or `aux2.py`.
