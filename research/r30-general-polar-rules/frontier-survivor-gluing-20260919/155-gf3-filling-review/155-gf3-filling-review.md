# Independent review: GF-3/GF-4 filling certificate

19 September 2026. Review of the frozen synthetic packet after one scoped
repair. This review covers only the GF-3/GF-4/GF-5 checker, its frozen input,
and the conditional SG05 filling contract in
`05-global-retained-meridian-filling.md`.

## Frozen inputs

The reviewed files and SHA-256 digests are:

```text
154-gf3-filling-certificate.md
  afb59abfd0ea3bddfddfbc5ab92c235d5f8b2d48afa1c76d57456ef457861bd6
check_gf3_filling_certificate.py
  0d80775409143ad33b09a7eb490a065b4289f644591d40c1ca0a1a7e6cc85c3d
gf3-synthetic-record.json
  ca345058d7ea616d5029ca2aab3c4341625a4d6c6ce62ef69d3801b26e60c01c
gf3-filling-certificate.json
  b933ffa9f33264c3346ed84a6247c8ffa288d6f106bf821925beddf96ee3916d
```

The SG05 source contract says that the actual subgroup is the stabilizer of
the chosen cover sheet, that retained meridians must be supplied as based
words in that subgroup, and that filling uses their normal closure in (H).
It explicitly rejects replacing these words by local permutation supports or
by the kernel of the total monodromy action.

## Verdict

**PASS WITH SCOPE.** The exact finite computation is correct for the frozen
synthetic presentation and action after the scoped Schreier repair. It does
not provide an actual source record and therefore does not advance the
universal GF-5 survivor question by itself.

## Independent reconstruction

The input presentation is

\[
\Gamma=\langle a,b\mid a^2=1\rangle=C_2*\mathbb Z.
\]

The degree-two action has (a=(0\ 1)), (b=1), so it is transitive and the
base-sheet stabilizer has index two. With transversal (t_0=1,t_1=a), the
positive Schreier edges are

\[
s0_a=1,\quad s0_b=b,\quad s1_a=a^2,\quad s1_b=aba^{-1}.
\]

The tree edge (s0_a) is omitted from the presentation. The relation (a^2)
rewrites to (s1_a), and the supplied subgroup list rewrites to

\[
a^2\mapsto s1_a,\qquad b\mapsto s0_b,\qquad
aba^{-1}\mapsto s1_b.
\]

Thus the listed subgroup generators cover every canonical non-tree Schreier
generator, not merely elements that happen to stabilize sheet 0. The checker
now asserts this coverage explicitly.

After the Gamma relation, (H) is generated freely by (s0_b,s1_b). In the
first filling case the retained relation (b) is (s0_b), leaving the
infinite cyclic class (s1_b); reduction modulo 2 gives the reported
nontrivial finite quotient. In the second case the additional retained word
(aba^{-1}) is exactly (s1_b), so the same quotient fails on that relator.
This proves precisely the two reported synthetic outcomes.

The executable replay also checks every Gamma relator on every sheet,
transitivity, the index, all rewritten relators, all retained relations, and
the cyclic quotient evaluations. The independent hand calculation agrees
with the checker output.

## Scoped repair

The initial checker verified only that the supplied subgroup words stabilized
the base sheet. That was insufficient to attest that the declared list was
the actual index-(N) subgroup. The checker was repaired to require exact
coverage of the canonical non-tree Schreier generators for this frozen
control. The replay still passes with checker SHA
`0d80775409143ad33b09a7eb490a065b4289f644591d40c1ca0a1a7e6cc85c3d`.

## First unsupported bridge

The first unsupported implication remains the source adapter, not the finite
group calculation:

\[
\text{hypothetical Keller pair}
\Longrightarrow
\text{complete source-faithful finite }(\Gamma,H,\rho,\{m_i\},\text{paths})
\]

with all infinity relations and all retained-prime labels. The synthetic
record does not represent \(\pi_1(\mathbb A^2-D)\), an actual Keller cover,
or actual source meridians. No universal surviving quotient, no universal
relation-killing theorem, and no JC2 conclusion follows.

## Nonclaims

- A nontrivial quotient here obstructs only the synthetic filling quotient.
- Killing the displayed candidate quotient does not prove (H_{\mathrm{fill}}=1).
- Even an actual (H_{\mathrm{fill}}=1) calculation is only a necessary source
  condition, not a proof of automorphy.
- This review does not review Y2 endpoint geometry, q3 partitions, M1, or any
  source-to-chart adapter.
