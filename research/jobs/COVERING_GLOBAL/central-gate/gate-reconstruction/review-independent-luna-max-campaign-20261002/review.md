# Independent Luna review — gate reconstruction

**VERDICT: PASS**, for the conditional peripheral theorem and its stated
higher-residue obstruction. The historical source admission remains open.

## Freeze

Reviewer environment: `HEAD=d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`;
tracked worktree patch SHA-256 is
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty).
The author packet freeze names base `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
I verified its frozen result, checker, oracle, candidate-patch and
source-manifest hashes against `freeze.json`; the candidate patch SHA-256 is
`b57255484b23541dd0c29d09fb8181c27db4e1bc02004a6f6e753201d6552969` and the
frozen `result.md`, `check_peripheral.py`, and `oracle-results.json` SHA-256s
are respectively `e22fe4e91780b1ab18a0a5e4f007953016d1f1205185c204115b54febcd190cb`,
`bca912e42f4e9a524f321033d3e376e528d5f8d0f44f05fa136e965ab18cb955`, and
`69c188522684619407bd5b308562ffc8aa671ead6424937fdeefa59c9b49fb4d`.
The source-manifest SHA-256 is
`2e8b07e14bea947b2a4619ace398071c946f84f2cd6b8dcfda96c0e75a4dbdc1`.
All eleven cited input hashes in that manifest match their named immutable
revisions:

| Input | Revision | SHA-256 |
|---|---|---|
| `03-marked-collar-repair.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa` |
| `w9r2-jsj-source-torus-compression/proof.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `555cbc35d986b99af6012cdfcf3ae7808507c4be2f5384e169b561ecf2383c92` |
| `w9r3-jsj-missing-slope-chart/proof.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `291428e624a1052c756b49be728e400ac340fb1ec4206397229aa87036129522` |
| `recursive-end-descent/proof.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `595965e92ccd2cd6c8e87a8e87903a5a53e08201fd592dff36f901150015a446` |
| `recursive-end-descent/source_lift.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `9b8a9938e144d174bdcd61707d0d6408245819760ca0d3d118badb44d5ef66ae` |
| `w9r1-r6a-recursive-descent-review/proof.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `1d419534e8f89bcf48f8a5bb0496363a501291995146322fefbb92bbaeaa8ece` |
| `bb1-r6-depth-descent-bypass/proof.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `63db27fda612175e1cfea15a3e2310e465dd8b00f2fe456bdf76dae9e483bbcd` |
| `w9r2-r7-sole-active-stein-trace/proof.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `164c1a898584c9b3c1017a6b04f30fa6130ba7e05f9d528f4b396d8c12befe8b` |
| `w8r3-r6a-cable-end-residue-one/proof.md` | `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `d8f7379bb3be7f3346e2a7e460db77d2b877a8f4f52765c383c630bf8d13142f` |
| `r4-residue/e3-f2-source/result.md` | `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3` | `b9cc60b7fc23748110b79930779de567ab8fc740fe920409b83e86c982ea94ee` |
| `r4-residue/e3-f2-source/review-independent-luna-low/review.md` | `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3` | `29c53adfeafee6ed253b8f3d10f163dc61ebc8eed0847f0cf351b8faae03633c` |

The finite oracle was not rerun.

## Reviewed scope and evidence

The claim is correct for one connected torus cover with image lattice
\(\Lambda=\langle(n,k),(0,e)\rangle\) in the fixed target basis
\((l,m)\), where \(m\) is the positive meridian, \(e,n\ge1\), and the
source longitude maps to \(nl+km\). For a primitive slope
\(h=al+bm\), a lift of \(Lh\) closes exactly when
\[
ny=La,\qquad ky+ex=Lb
\]
for integers \(x,y\). With \(g=\gcd(n,a)\), \(n'=n/g\), and \(a'=a/g\),
the first equation forces \(L=n'q\); the second is
\(e\mid q(n'b-ka')\). Hence the least such \(L\) is
\[
L=\frac{n'e}{\gcd(e,n'b-ka')}
 =\frac{ne}{\gcd(ne,ae,ak-bn)}.
\]
This is the translation order in the finite abelian quotient, so every coset
has that same orbit length. It equals one exactly when
\(n\mid a\) and \(e\mid b-k(a/n)\). The quotient by the meridian subgroup
has order \(n\); longitude action on its \(n\) residue cycles is translation
by \(a\), of order \(n/\gcd(n,a)\).

The frame changes preserve the formula. Replacing the source longitude by
\(\lambda+t\mu\) sends \(k\) to \(k+te\). For a target longitude twist
\(l'=l+qm\), one has \(k'=k-nq\), \(a'=a\), \(b'=b-aq\), and
\(ak-bn=a'k'-b'n\). For the inner slope
\(-l-Jm\), the same target change sends \(J\) to \(J-q\), so
\(k'-nJ'=k-nJ\). Thus the \(k-J\) formula is the same framed calculation,
not a conflict with the \(k\) formula in the original frame.

For \((a,b)=(-1,-J)\), the order is
\[
o=\frac{ne}{\gcd(e,k-nJ)},\qquad
o=1\iff n=1\text{ and }e\mid(k-J).
\]
When \(n>1\), this innermost fibre has order at least \(n\); for
\((n,e)=(2,3)\) it is \(2\) or \(6\). The specified control
\((n,e,k,J)=(2,3,0,0)\) gives \(o=2\), while the residue-one expression
incorrectly gives \(1\). This no-go is limited to longitudinal coefficient
\(a=\pm1\): other primitive slopes can have order one when \(n\mid a\),
as the packet's \(a=2,n=2\) control illustrates.

Keep \(n\) as the local degree of this source end over this target
normalization end. Over each fixed target end, the local degrees of all
source ends above it sum to the residue-map degree \(f\); \(n=f\) only in a
one-end map such as \(\mathbb A^1\to\mathbb A^1\). The local normal index
\(e\), global residue degree \(f\), end degree \(n\), chart exponent, and
orbit length \(o\) remain distinct. Applying this calculation to a source
requires every actual end and retained/missing mark in the same source record.

## First gap and surviving suffix

**FIRST BAD BRIDGE:** none within the conditional torus-cover theorem.
The first unproved bridge to the historical source gate is admission of this
marked block from one actual source, together with the same-frame
identification of its consumed Seifert fibre and the piece action with this
peripheral orbit. Triviality of that action is still a separate producer.
The packet does not establish the D3 framed finite-place law; that remains a
source theorem conditional on its same-source adapter. The historical gate
also remains separate from literal Row8c scopes.

**REPLACEMENT ARGUMENT:** none needed for the reviewed arithmetic claim.

**CONDITIONAL SUFFIX THAT SURVIVES:** the residue-one formula is the \(n=1\)
specialization. The archived Theorem E/source-lift calculation retains the
signed \(J\) at its stated SP1/SP3 scope and does not force \(o=1\). If the
conditional actual \(e=3,f=2\) component admits the same-frame peripheral
adapter, its one end has \(n=2\); an innermost fibre with \(a=\pm1\) then
cannot satisfy an admission asserting \(o=1\). This is a conditional
inconsistency, not an actual-source admission, R4 exclusion, or R6/R7 closure.

**UNNECESSARY DEPENDENCIES:** the finite oracle is corroborative only; the
universal claim follows from the lattice calculation above. The historical
JSJ and R6/R7 arguments do not enter that proof.

**NON-CLAIMS:** no Keller source or peripheral adapter is constructed; no
global source action, piece centrality, or trivial fibre action is proved;
no chart exponent is identified with \(e,n,f,o\); no actual-source
admission, literal-scope transfer, or parent consumer is closed.

**REOPENING CONDITION:** on one unchanged actual source, supply its full
normalization and every source end above each target normalization end,
their local degrees and marks, and a connected boundary torus map with
meridian and longitude images in a fixed connector frame. Identify the
consumed fibre in that frame and prove the required piece/global action
statement there, or give a direct source-class bypass. A D3 route must derive
its framed law on this same carrier with all finite retained and deleted
places and the deep characteristic twist.
