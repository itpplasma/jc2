# Independent review: Y1 coordinate adapter and ramified delta repair

20 September 2026. Fresh Luna review of the two uncommitted scoped packets at
`jc2/main@4616b2bd`. This review does not edit `PLAN.md`,
`docs/proof-graph.yaml`, `docs/route-ledger.md`, or the frozen registry.

## Frozen inputs

```text
main
  4616b2bd0ed5840670e9a8a2b3bb51aa6cc52166

165-coordinate-kummer-vankampen-adapter.md
  54878e16fbb5b376bea948ac1aef3a0b4d80d326f5994257c38dc0b5b8c2459b
check_coordinate_kummer_vankampen_adapter.py
  816821cff7fc50a3f5c00d3b998506e3bf1fa7330eacbf55980ca6b2d4b295e9
coordinate-kummer-vankampen-receipt.json
  11806cd63ca745267715607996802bf7dcc21f0349af3f4d3bd00aa2f14765f6

165-euler-binomial-nonmorse-conversion.md
  e5dd9a26d8cf30a3bf7c6f7386548377c7920e067a877b8cd5f4ba8ce0d804c9
check_euler_binomial_nonmorse_delta.py
  51f49ec99213f86f628949c68757c0ebc63ae8c250bce416c3146221045630df
```

The packets are uncommitted worktree inputs; these hashes freeze the content
audited here. The current worktree also contains unrelated concurrent edits to
PLAN/graph/ledger, which were preserved.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
 research/r30-general-polar-rules/165-y1-source-record-adapter/check_coordinate_kummer_vankampen_adapter.py

PYTHONDONTWRITEBYTECODE=1 python3 \
 research/r30-general-polar-rules/165-fiber-delta-repair/check_euler_binomial_nonmorse_delta.py
```

The first returned
`PASS_EXACT_SOURCE_FAITHFUL_COORDINATE_KUMMER_ADAPTER_WITH_SCOPE`. The second
returned `PASS scoped Euler/binomial non-Morse delta conversion` for the seven
listed coprime pairs, including the (m=3,q=2) warning case.

## Combined verdict

```text
Y1 coordinate/Kummer adapter: PASS WITH SCOPE after the applied repair
Euler/binomial delta conversion: PASS WITH SCOPE
```

The applied Y1 repair is a genuine word-level correction, not a failure of the
finite cover calculation. After that repair, both packets remain bounded controls and
neither supplies a hypothetical-Keller source record or a JC2 conclusion.

## 1. Y1 coordinate/Kummer adapter

The following bounded algebra is correct. For

\[
F_3(x,y)=(P,Q)=(x^3,y),\qquad D=V(PQ),
\]

the complement is (U=(\mathbb C^*)^2), with

\[
X_U=\operatorname{Spec}\mathbb C[x^{\pm1},y^{\pm1}],
\qquad
\mathcal A=\mathbb C[P,Q,(PQ)^{-1}][x,y]/(x^3-P,y-Q).
\]

The algebra is finite free of rank three and etale: (3x^2) is a unit on
the source complement and the (y-Q) derivative is one. The target group is

\[
\Gamma=\langle a,b\mid[a,b]=1\rangle\cong\mathbb Z^2,
\]

and the degree-three action has (a=(012)), (b=1). Thus the actual source
subgroup is

\[
H=\langle a^3,b\rangle\cong\mathbb Z^2,
\]

of index three. The boundary equations (x=0) and (y=0) have transverse
indices three and one, respectively. These statements are source-faithful for
the supplied coordinate cover and are not inferred from an anonymous
permutation fixture.

### Applied word-level repair

The pre-repair prose had a generator mismatch in section 3. It declares

\[
H=\langle\alpha,\beta\rangle=\langle a^3,b\rangle,
\]

so \(\alpha=a^3\) and \(\beta=b\). The repaired packet now writes the
correct equality

\[
E_P:\quad \alpha=a^3,
\qquad E_Q:\quad \beta=b.
\]

The checker and receipt now use the corrected source generator word and the
target exponent vector \((3,0)\).

There is a second, substantive scope correction concerning infinity. In the
target group,

\[
c=(ab)^{-1}=a^{-1}b^{-1}.
\]

Its monodromy is (a^{-1}), a nontrivial three-cycle, so (c) does **not**
have a based closed lift to the degree-three source sheet cover. The word

\[
a^{-3}b^{-1}
\]

is the source-lattice word \(\alpha^{-1}\beta^{-1}\), not the image of the
target meridian \(c\) under a based lift. A closed power of \(c\) would have a
different word (for example \(c^3=a^{-3}b^{-3}\)); a path-corrected lift
requires explicit coset data.

The repaired packet now states:

```text
The formal source relation gamma=(alpha beta)^(-1) has target-lattice
coordinates (-3,-1). It is not a based lift of the target meridian c.
Calling gamma a source infinity meridian requires a separate projective
compactification and preimage-boundary calculation.
```

The current coordinate source \(X_U=(\mathbb C^*)^2\) has no supplied
projective source-boundary calculation that would justify such a \(\gamma\).
The checker now explicitly records that the target infinity meridian has no
based closed lift and that \(\gamma\) is only a formal source-lattice word.

### Y1 conditional suffix and first global bridge

After the two word-level repairs, the coordinate/Kummer adapter is valid at
its stated scope:

\[
\text{supplied divisor and cover}
\Longrightarrow
\text{finite algebra, target presentation, cover action, }H,
\text{ and based finite-boundary words}.
\]

The first remaining unrestricted bridge is

```text
actual hypothetical Keller source
→ actual nonproper divisor D, finite normalization, complete van-Kampen
  presentation with infinity relations, and source-labelled based paths.
```

The packet does not prove that a Keller nonproper divisor is a coordinate
normal-crossings divisor, that its cover is Kummer, or that the source-boundary
word gamma exists. It is not a universal van-Kampen algorithm, an
(H_{\rm fill}) contradiction, or a Keller example.

## 2. Euler/binomial non-Morse delta conversion

This packet passes with its stated bounded scope. Let (m,q\ge2) be coprime,
let (M\ge1) satisfy (Mm>q(m+1)), and set

\[
\Psi=\frac{v^{m+1}}{m+1}-s^qv,
\qquad F=\Psi_v=v^m-s^q,
\qquad G=M\Psi-s\Psi_s.
\]

The reduced polar branch is

\[
s=\tau^m,\qquad v=\tau^q,
\]

with ramification (n=m) and polar multiplicity (e=1). Along it,

\[
\phi=\Psi|_\gamma=-\frac{m}{m+1}\tau^{q(m+1)},
\]

and the Euler identity gives

\[
G|_\gamma=\left(M-\frac{q(m+1)}m\right)
\left(-\frac{m}{m+1}\right)\tau^{q(m+1)}.
\]

The strict inequality makes the coefficient nonzero, so

\[
N=\operatorname{ord}_\tau(G|_\gamma)=q(m+1)<Mm.
\]

The zero fiber factors as

\[
f_0=\Psi=v\left(\frac{v^m}{m+1}-s^q\right).
\]

The second factor is a reduced irreducible branch, with

\[
\delta_{\rm branch}=\frac{(m-1)(q-1)}2,
\qquad
I(v=0,\text{branch})=q.
\]

The union formula therefore gives

\[
\delta_0(f_0)
 =\frac{(m-1)(q-1)}2+q
 =\frac{q(m+1)-m+1}{2}
 =\boxed{\frac{N-n+1}{2}}.
\]

The independent Milnor-quotient replay agrees: the Jacobian algebra has
dimension (\mu=mq-m+q), two reduced branches give
\(2\delta=\mu+1), and the (m=3,q=2) case has (N=8),
\(\delta=3\ne\lfloor N/2\rfloor=4). Thus the proposed correction is
mathematically sound and genuinely repairs the naive Morse conversion.

### Delta scope boundary and first unsupported bridge

The result is only for the displayed one-edge coprime binomial family with
one reduced polar branch and (e=1). It does not cover polar multiplicity
greater than one, multiple polar branches, several Newton edges, collisions,
nonreduced fibers, or arbitrary native sources. The q=3 marked double-root
controls remain in the transverse-Morse regime and are unaffected.

The first unsupported implication is

```text
arbitrary ramified normalized polar branch
→ this binomial/one-edge delta conversion (or another uniformly computable
  Newton conversion).
```

A global source-to-packet adapter and a global fiber budget are also absent.
The conditional suffix is reusable whenever the actual branch factorization,
ramification, multiplicities, and fiber components satisfy the displayed
binomial hypotheses.

## Nonclaims

- No unrestricted JC2 proof or characteristic-zero Keller counterexample.
- No arbitrary-branch delta formula from (N) and (n) alone.
- No source-uniform van-Kampen construction or surviving (H_{\rm fill})
  quotient.
- No universal promotion follows: both packets remain bounded scoped controls,
  and the Y1 word repair is part of the frozen evidence consumed below.
