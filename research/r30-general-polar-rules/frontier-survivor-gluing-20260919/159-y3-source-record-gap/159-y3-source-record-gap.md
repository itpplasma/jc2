# Y3 source-record gap: local normalization data does not determine global filling input

20 September 2026. **EXACT SYNTHETIC CONTROL; source adapter remains open.**
This note attacks the first actual-source gap after GF3. It does not repeat
the GF3 Schreier/filling certificate. Instead, it asks whether the local
finite-normalization packet and its degree-(N) sheet action already determine
the global data needed by (H_{m fill}).

## Claim tested

The Y1 record requires one same-source object containing, among other fields,

\[
\Gamma=\pi_1(\mathbb A^2-D),\qquad
H=F_*\pi_1(\mathbb A^2-F^{-1}(D)),
\]

the complete infinity relations, the retained-prime labels, and the based
retained-meridian words in (H). The finite-cycle and local normalization
packets provide local branch labels, local inertia/permutation data and a
normalization graph. They do not, as currently specified, provide a certified
van Kampen presentation or the paths that turn local meridians into based
words.

The exact control in this directory keeps the visible local packet fixed and
gives two valid global group completions:

\[
\Gamma_F=\langle a,b\mid a^2=1\rangle\cong C_2*\mathbb Z,
\]

and

\[
\Gamma_C=\langle a,b\mid a^2=1,\ [a,b]=1\rangle
\cong C_2\times\mathbb Z.
\]

Both have the same transitive degree-two action

\[
\rho(a)=(0\ 1),\qquad \rho(b)=1,
\]

and the same local retained meridian label (R_1\mapsto b), whose local
inertia is the identity on the sheets. The additional commutator is a global
relation invisible to this local packet.

## Exact stabilizer distinction

Use the transversal (T=\{1,a\}). The index-two stabilizer has Schreier
generators

\[
u=b,\qquad v=aba^{-1},
\]

after the temporary (a^2)-edge is removed by the relator (a^2=1). The
resulting presentations are

\[
H_F=\langle u,v\mid\ \rangle\cong F_2,
\]

and

\[
H_C=\langle u,v\mid vu^{-1},uv^{-1}\rangle\cong\mathbb Z.
\]

The checker computes these relators from the two presentations and verifies
their mod-two abelianization ranks, respectively (2) and (1). Thus even
the subgroup on which the retained filling must be imposed is not determined
by the common local action. This is a global-data distinction, not a second
claim about (H_{\rm fill}).

There is a second, independent missing field. In the free completion, the
same local retained meridian can be based through two source paths with
words

\[
u\qquad\text{and}\qquad vuv^{-1}.
\]

Both act trivially on the sheet set and are (H_F)-conjugate, so they have
the same local permutation and the same normal-closure effect. They are,
however, distinct reduced words. An exact finite certificate must retain the
chosen path/conjugator even when the eventual filling theorem is insensitive
to conjugacy.

The point is not that based paths are mathematically non-choosable: for a
fully specified actual source one may choose them. The point is that local
inertia and a normalization graph do not choose them or determine their words.

## What this does and does not refute

This is an exact underdetermination control for the currently exposed Y1/GF3
input. It identifies two fields that cannot be recovered from that input:

1. the complete global relation set of (Gamma), in particular the
   infinity/van-Kampen relations; and
2. the based path system and its source-labelled retained words in (H).

It does **not** assert that a complete polynomial equation for (D), together
with the actual open embedding and a certified plane-curve van Kampen
algorithm, could not determine (Gamma). Such an algorithmic source adapter
is a legitimate future task. The control only says that its output cannot be
reconstructed from the current local finite-normalization packet by reading
off permutations or graph labels.

Accordingly, no actual Keller source is claimed. Neither abstract group
completion is asserted to be (pi_1(\mathbb A^2-D)) for a JC2 candidate, and
no polynomial map, nonproper value curve, or (H_{\rm fill}) quotient is
constructed.

## Minimal source-faithful adapter contract

To turn an actual hypothetical Keller pair into a GF3-consumable record, an
adapter must be given or certify all of:

\[
\begin{array}{l}
\text{the exact target divisor equation }D,\\
\text{a complete presentation of }\Gamma=\pi_1(\mathbb A^2-D)\text{ with infinity relations},\\
\text{the actual finite-cover action and chosen sheet/basepoint},\\
\text{the factorization and retained/missing labels of }F^{-1}(D),\\
\text{a path from the basepoint to each retained generic meridian},\\
\text{the resulting based words in }H,\\
\text{and provenance tying every block to the same source pair.}
\end{array}
\]

The finite normalization/open immersion proves the existence of one common
source geometry; it does not, by itself, supply the missing van Kampen/path
certificate in the current evidence graph. If the full equations are used to
compute that data, the adapter must preserve the actual source labels and
replay every relation before (H_{\rm fill}) is evaluated.

## Verification

Run:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/159-y3-source-record-gap/check_source_record_gap.py
```

Expected output:

```text
PASS_EXACT_LOCAL_PACKET_UNDERDETERMINATION_WITH_SCOPE
```

The receipt records the two stabilizer presentations, their different
mod-two ranks, and behavioral rejection of both a mutated local action and a
silently dropped global relation.

## First unsupported implication and nonclaims

The first unsupported implication is

\[
\text{actual finite normalization/open embedding plus current local packet}
\Longrightarrow
\text{certified global }(\Gamma,H,\text{paths},\text{retained words}).
\]

The result is a control and adapter specification, not a same-source
contradiction, not a surviving finite quotient, and not a JC2 proof.
