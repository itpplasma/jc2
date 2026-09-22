# Frozen author checkpoint: source degrees and nonlinear remainders

22 September 2026. Ready for fresh independent reconstruction; no independent
proof status is claimed by the author. The writing skill shaped this handoff
for the reviewing mathematician: the source reduction, exact control, and
remaining integrality implication are separated.

## Quantified result

For every actual Keller source with a selected admitted smooth affine partial
normalization `V=X union M`, Theorem 1 chooses LINEAR coordinates of the same
source ring and a new admitted chart on that same `V`. With ordinary source
degrees `d,N`, its leading coefficients are exactly `u^(nd),u^(nN)` after
constant rescaling, `n=q+e`, and `deg beta<n+q`. It gives the Laurent
coefficient pole bounds (5) and `J_(z,u)=q*kappa*u^(-q-1)`.

Theorem 2 gives a rational number

    q/(d+N-1)<eta<=q

and a common first-face root of degree `g=gcd(d,N)`, with zero multiplicity
`1<=m<g` and `m(n+eta)>=eta*g`. Its chart substitution is polynomial.
The actual boundary degrees satisfy

    deg_c A(c,0)<=floor(q*d/(2q+e))<d/2,
    deg_c B(c,0)<=floor(q*N/(2q+e))<N/2.

After the stated lawful target reductions remove dividing degrees,
Theorem 3 applies with `a=d/g,b=N/g>=2`. For the first relative weights of
the two nonzero remainders it gives

    delta_A+delta_B<=(d+N-1)*eta-q,
    J(A_+,B_+)=q*kappa*u^(-q-1) modulo H^(min(a,b)-1).

These are author proofs. The generic source-coordinate choice, new chart
selection, weighted-form algebra, and the source control all need fresh
independent reconstruction. Existing reviews do not automatically certify
this packet.

## First remaining bridge and exact failed shortcut

No proof shows that the allowed nonlinear corrections force `u` integral
over the literal `C[A,B]`, or provide a legal reduction to a reviewed
degree class. Composite-gcd degree coverage remains OPEN.

The first false shortcut is exact: a polynomial common-face root need not
be a polynomial chart coordinate, and even a full polynomial approximate
root need not contain both target functions in its generated ring.
Section 5.4 supplies a source polynomial pair of degrees `(8,12)` with an
explicit smooth finite normalization, one missing `A1`, residue degree one,
normal index two, and sharp boundary bounds. Its common root is
`H_ch=c*(u^4*c-1)^3`, whose derivative is not a unit; its full root `G0`
has degree four while `A-G0^2` has degree one. The control's Jacobian is
not a constant-coefficient monomial. Therefore it refutes the shortcut
without refuting the still-open theorem using the full monomial Jacobian.

The next mathematical decision belongs to the coordinator: reconstruct
these new necessary conditions, then attack the quadratic remainder term
at the quantified weight while preserving the full source overlap and
target ring. No enlarged degree enumeration is proposed.

## Review base and exact core files

Task intake base:
`2fe2dca8281ace8e30327e7a5cc9634962337cf3`.
Current base for this uncommitted review input:
`db742325e9aafb8d3ee9538f9d1d1e9871fe3cdf`.
The intervening commit is the coordinator's selected-prime coverage update;
none of the mathematical proof/review dependencies changed. The refreshed
PLAN worktree blob is still `6730e0c01cd0b037d26a5e6e210a52dcd3bbaa9a`.

The three core files are new paths relative to this base:

| File | Git blob | SHA-256 |
| --- | --- | --- |
| `01-frontier.md` | `de8dd9feea469befeac715157e691bda0aa95198` | `7baae6f866f402aae3a97f3093b3c2fd70075017a8c8330dde38f52e6e0b06af` |
| `02-result.md` | `c44202e767207fb9fbfc7d12eb0c760d15a1ae7f` | `a299f68525a4040b600017768e811ad942c99e9161bc4b374ecf77b94cf5426d` |
| `check_controls.py` | `f337b5e53a0bd4196b33b29f7cef52611ff6f1bb` | `3ab09868c4088c711c6dc18c2db5481c3b31feb93e908c0d69544fc7a938b89d` |

Core worktree patch SHA-256:
`6badd6ccd7712dae2b8af056bbb6ec00898f502f7f14a53cacb53af7cd4c93e9`.
It hashes the concatenation, in the table's order, of the output of
`git diff --no-index -- /dev/null PATH` from the repository root, with each
`PATH` equal to `research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/`
followed by the listed filename. This receipt is excluded from its own
core digest. The exact blobs and SHA-256 values also freeze the uncommitted
input independently of Git patch presentation.

## Dependencies and their roles

The complete selected dependency table is in `01-frontier.md`. The proof
uses the independently reviewed W16 source admission (`02-proof.md` blob
`c2a2f44e0ef13b9f552980d4b1ff39bb35ad0958`, review blob
`dda061806cd7b76e69682b3e6f1dd7413ddaa5c3`) on the SAME partial open.
The extra coordinate-projection choice uses BGV Lemma 11.1 and Theorem
11.2(1),(3), arXiv:2609.05746v1, printed pp. 51--54; these pages were
re-read in full during this task. PDF SHA-256:
`814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`.

The reviewed coprime/prime and constant-leading `(4,6)` theorems are used
to subtract covered scope, not as unproved steps inside the new algebra.
The exact `(4,6)` formula was also checked against its original
`CHART-gcd2/family46.sage`, Git blob
`0d841642d4d965f9bac214444bc27933cc99b699`.
The W14 Part C.2 pair supplies the source control's starting polynomial;
the affine normalizer and its finite map are explicitly reconstructed in
section 5.4. No global etaleness/free-action statement from W14 is used.

## Executed checks

The final exact replay command was

    python3 research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/check_controls.py

It completed with exit code zero under SymPy 1.14.0. Its output reports:

* boundary-only birational control with gcd two;
* four nonzero Jacobian coefficients for every `lambda!=0` in the frozen
  `(4,6)` family, and zero Jacobian for `lambda=0`;
* a positive `(4,8)` monomial-J example with explicit `u` in its target
  ring, but impossible source relation `q=-1`;
* source-control degrees `(8,12)`, boundary degrees `(2,3)`,
  `q=1,n=3,e=2,eta=1,g=4,m=1`, relative gaps `(3,3)`, and `Delta=18`;
* exact source-control boundary coefficient `J/u=-6*c^2`, hence failure
  of monomial J, plus rejection of zero-J and `B -> B+c` mutations.

The computation differentiates and substitutes the specified polynomials;
the independently derived formulas printed in the proof are its behavioral
oracle. It also checks the affine control's defining relations in both
coordinate presentations and its normal-order identity. It is not an
independent mathematical review, a proof of chart selection or normalizer
geometry, an exhaustive search, or evidence of universal integrality.
All arithmetic is exact; only `u` is inverted in the Laurent calculations.
No roots, parameter values, degree cutoffs, saturation conditions, or
exceptional values are silently omitted.

The prose check

    python3 /Users/ert/code/prompts/scripts/check-headings.py \
      research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/01-frontier.md \
      research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md

reported `PASS`. This is a style check, not a mathematical test.

`python3 scripts/check_evidence_consistency.py` reported zero errors and
two existing exploratory warnings, for `AUDIT_20260920_EXACT_CONTROLS`
and `UNBLOCK_20260920_COVER_RANK_DEFICIT`.
`python3 scripts/drift_check.py` exited one on existing repository issues:
three missing graph-referenced files, four missing review fields, three
unregistered citation identifiers (each reported twice), obsolete routing
markers, and deprecated wording in authoritative files. It reported no
issue in this unintegrated packet; this does not certify its mathematics.

The full gate was NOT run: the current command builds the shared proof map
and writes gate logs, outside this author's assigned new directory, while
the gate files themselves have concurrent edits. No Lean check was run;
there is no Lean change or formal theorem in this packet.

## Ownership and handoff

Only four new files under `W16-DEGREE-COVERAGE/` were authored: this receipt
and the three frozen core files. No authoritative file, shared index, branch,
commit or remote ref was changed. Existing unrelated dirty files, including
the gate work and other research directories, were left untouched.

Consumer: the selected-smooth W16/RL degree-coverage implication. The
author packet is ready for the coordinator to assign independent review,
not for unconditional downstream promotion. JC2 remains OPEN.
