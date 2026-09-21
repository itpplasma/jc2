# Independent audit: marked Orevkov / complex transport

Date: 21 September 2026.

## Frozen input

The assigned packet was requested at `jc2@79b4c117` / packet source
`445e31a339819ca9c6965733499bef12d0d34c78`. The shared checkout advanced while
this audit was running; the live HEAD at freeze was
`a75a1bd52dfe3ca7a7daa5c002a8b5f5ce5cc299`, and the packet directory has no
content change after the assigned source commit. The packet blobs audited are:

| file | git blob | SHA-256 |
|---|---|---|
| `proof.md` | `2c9a5c8f1bf7e783bdde2ac12b47c10f77d276f3` | `ce9b2eb25f43149c14bbfaa96a5748ff412c80a0d01cfea7e47eb91fc2f3f514` |
| `nonabelian-complex-transport.md` | `3e673734d632379e0acbc991f22043beb0a88479` | `6dc923623b8ae7404e8b6895ccbf3e806aa20e4b4a7d325713d4e1f3998dd71e` |
| `complex-ordered-transfer.md` | `fdf7f0550a2d8379c370910515e7807f695e29e5` | `095fa9add8e449e138b2ff78b5f19899e2d71e01b9d8c9949ce93cf9741f1e1f` |
| `active-support-extension.md` | `1b645e613111859c96a569a1274e559a5e10ed66` | `26abfca63d68d1010f8cf83f92963787e0c86041a1e9a5bdcd91cd20def81c53` |
| `controls.md` | `f060bebebe8fae1ec521202f87fc4bfb6a2e3821` | `bb8127cef2505f94a84c13ec8a44fed5be2afd4690ba277237e36fd205eccc9d` |
| `check_marked_orevkov.py` | `dd4aba4f9eab9662d67d2bf8ef494f2c9b940510` | `3e8f4b2ce7df9abd8d8614f016883d22f4111c3d6bb6d88db8474675383e1485` |
| `check_nonabelian_transport.py` | `537e34c4baf91f4dc7b6af1c24d0b995c158c592` | `98c4d0deba770a0e73c2b8c7e20ac1ea92e9dbe5f59d142bdc5be29fb9c1f3f8` |
| `check_complex_transfer.py` | `a58b5b2b7dfe91d27744d10f4bce4bf2eca789f9` | `263e8b3351539c17804e8aac50a0f9014d05494e7638410ec8d8db8a6801c061` |

The exact repository dependencies were read at their recorded blobs: C/126
`ee7313cd1d7a4da094d91d0278128519ec0edad7`, C/202
`e6c763738a67c59bb47d75887cf32fa24b9e2dea`, C/287
`0cdd83ccdd375743d361b5ec4d14ff4182b9513d`, and C/288
`db6f86eafde5aef79f1e3ad05f3a415339578f3e`. The ordered endpoint and its
focused repair were read at the packet's recorded blobs; the current graph
review is `review-ordered-addendum-f08caaf8/review.md`.

The external input was read directly from Neumann--Norbury, *The Orevkov
invariant of an affine plane curve*, arXiv:math/0110286v1, Definitions 1--2,
Theorem 1, and Section 3, at https://arxiv.org/html/math/0110286. The paper
defines the quotient by the normal closure of finite local commutators and
states LCP invariance; its Section 3 proof uses the local abelian quotient and
van Kampen. No whole-complement-group invariance, arbitrary moduli
connectedness, or source reconstruction was imported.

## Verdict

**VERDICT: REPAIR (with a valid structured-family theorem and a narrower
conditional complex appendix).**

The main `proof.md` mechanism is mathematically sound at its stated
`(IM)+(NS)` scope, provided the four reviewed actual-source interfaces and the
stated NN01 LCP theorem are retained. The finite algebra, the same-carrier
factorization, the marked quotient consumer, and the endpoint generation are
consistent. The active-support corollary is also sound after retaining its
explicit original-source ledger adapter.

The first unsupported bridge is in the complex/nonabelian continuation, not in
the algebraic family formulas: the packet asserts that the one-step motion from
an arbitrary allowed centre configuration to the open equisingular locus
produces one common labelled boundary isotopy compatible with all branchwise
collar corrections and hence a glued *nonabelian* covering. It gives a credible
construction, but it does not prove the required relative boundary-cover
identification at a configuration with simultaneous finite contacts and
intrinsic singularities. This is exactly the datum on which the nonabelian
action, rather than only its conjugacy classes, is transported.

The repair is local and precise: for each small segment from `a` to `a'`,
first prove that the full labelled link in every fixed transverse boundary
3-sphere is a smooth locally trivial family (including the simultaneous
contact case), choose its single common isotopy `c_s`, and then choose the
branchwise one-component isotopies `f_{beta,s}` with boundary restrictions
corrected to that same `c_s`. The collar extension in Section 2 can then be
applied to the one distinguished branch on each orbit, and the resulting
boundary covering maps must be shown to agree on all overlaps before the
disjoint orbit pieces are glued. A component-by-component affine motion and
separate collar corrections, as currently written, do not by themselves
establish this common relative diagram.

This repair does not require a new source or an abelianization of a singular
branch. It is a genuine boundary/LCP lemma, and the current text has not
proved it at the needed simultaneous-contact scope. Until it is written and
independently checked, the all-complex-centre theorem and the k>1 nonabelian
transport remain author-level.

## Valid portion of `proof.md`

### 1. Source factorization and ledger

The inclusion `A^2\D -> A^2\B` is the correct direction. Its kernel is
normally generated by meridians of the erased inactive irreducible components;
because their generic component meridians have identity image, the original
permutation action factors through `rho_B` on the same carrier `Omega`, with
the same image and transitivity. This does not assign an Euler characteristic
to `A^2\B`.

C/126's orbit statement then has the required consequence under (IM): on a
missing orbit, all non-distinguished branch normal closures are trivial and
the distinguished branch is smooth, so the image of the one-branch local
group is cyclic. Retained singleton orbits contribute trivially. Therefore
each finite local image of `rho_B` is abelian and the action factors through
the Orevkov quotient `O(B)`. The zero-defect/nonabelian control in `controls.md`
correctly prevents replacing (IM) by a numerical defect condition.

The ledger is consumed only from the original complete divisor:

`sum_i e_i + sum_y Delta_y = mu-1`, and `sum_{i in B} s_i <= mu-1`.

No deformed curve is treated as a Keller source, and the support union bound
has the correct strict `mu-1` budget.

### 2. Polynomial-part deformation

The finite generalized-binomial construction of `E_k(p;t)` is correct. The
unitriangular decomposition of `q` recovers the same polynomial parts at every
parameter, and pairwise distinct `Lambda_(i,zeta)` imply finite birationality
and prevent component coalescence. The uniform tail separation is stronger
than a puncture-label assertion: a nonzero leading difference, including a
constant difference, bounds all fibre roots apart for large `|x|`. The symmetric
sum of cut-off vertical velocity fields is the right way to make the tail
motion single-valued under root monodromy.

The finite part is controlled by monicity and compactness. A finite chain of
small deformation neighborhoods gives the LCP path required by NN01. The
marked pushout argument is valid once one common labelled boundary isotopy is
fixed: the local quotient is the free abelian group on labelled analytic
components, complex orientation fixes meridian signs, and the exterior paths
preserve global component labels. This yields an isomorphism of Orevkov
quotients preserving each positive component-meridian conjugacy class, not an
unjustified whole-group isomorphism.

At the power endpoint, the union equation is monic in `y`; a generic vertical
fibre has all `sum r_i` puncture meridians, and the affine Zariski--van Kampen
surjection has no independent base generator because a continuous large-root
section kills base loops. Every endpoint fibre meridian lies in a selected local
branch group. Local abelianization identifies all slice meridians of one
analytic branch, so one positive meridian per global component ordinarily
generates `O(B_0)`, even when several components meet at one endpoint point.
Transporting the entire tuple preserves ordinary generation and support sizes.

### 3. Active-support adapter

`active-support-extension.md` does not apply the complete-divisor theorem to a
proper subunion. It first deletes identity-meridian components from the actual
complement, keeps the original `Omega` and `rho`, and subtracts their original
missing-degree charges from the original ledger. The derived sets `A_p^B` and
the resulting stronger budget are legitimate at the stated C/126/C287 source
scope. It therefore gives a valid conditional corollary when the active union
really satisfies the structured family hypotheses. It does not produce those
hypotheses for arbitrary active support.

## Complex appendix: what survives

The algebraic family claim for

`(x,y)=(a_i+t^r, t(t^r+(1+1/r)a_i))`,

with nonzero centres and pairwise distinct squares, is correct. The equation,
birational inverse, immersion, negative first tail separation, and the removal
of opposite-centre walls all check exactly. The finite incidence construction
correctly identifies a proper open locus with only transverse pair contacts,
and the positive-real endpoint is a valid target for the reviewed real-family
consumer.

The Orevkov marked transfer for this k=1 appendix is valid conditional on the
relative boundary/LCP repair above and on the reviewed endpoint theorem. It
does not cover opposite-centre walls, zero-centre motion, k>=2, or arbitrary
complete nongraph divisors.

For the k>=2 nonabelian extension, the local one-branch cover idea is the
right source-faithful construction and the A5 control is correctly handled.
However, the same boundary-cover repair is load-bearing, and the theorem must
remain `AUTHOR-PROOF` until it is supplied.

## Checker and independent-oracle evidence

The supplied checkers were replayed from the frozen packet, writing only to
`/tmp`:

```text
check_marked_orevkov.py       PASS_AUTHOR_EXACT_CHECKS, 823 assertions, 12 mutations
check_nonabelian_transport.py PASS_AUTHOR_EXACT_CONTROLS, 2127 assertions, 12 mutations
check_complex_transfer.py     PASS_AUTHOR_EXACT_CHECKS, 156 assertions, 19 mutations
```

Environment: Python 3.14.6, SymPy 1.14.0. The independent oracle in this
directory does not import the packet checkers. It recomputes 543 exact tests
over all coprime `2<=r<10`, including the incidence equation, derivative gcd,
generic resultant squarefreeness, first three tail coefficients, the k=1
leading difference and sample discriminants, and the finite support complement
consumer. It returned:

```text
{"status": "PASS_INDEPENDENT_ORACLE", "assertions": 543}
```

These executions certify finite algebra only. They do not certify NN01
applicability, the common boundary-cover adapter, proper ambient isotopy,
source realization beyond the stated actual-source inputs, or arbitrary
union coverage. No repository gate, Lean check, or authoritative status change
was performed.

## Required status and reopening condition

Promote only the structured main theorem as independently passed at `(IM)+(NS)`
and the exact C/126/C202/C287--288 source hypotheses, if the coordinator's
status vocabulary permits splitting it from the continuation. Keep the
all-complex and k>=2 transport nodes author-level/conditional until the common
relative boundary-cover lemma is added and freshly reviewed. Do not infer
arbitrary nongraph coverage, full Orevkov group invariance, or a JC2 proof.

Reopen the continuation when the repaired lemma gives one common labelled
boundary isotopy and an explicit commuting pushout diagram for every initial
finite-contact configuration, with the same original carrier and branch
markings on every orbit.
