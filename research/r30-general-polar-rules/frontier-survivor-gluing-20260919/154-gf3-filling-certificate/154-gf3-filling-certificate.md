# GF-3/GF-4 filling certificate interface: synthetic control

19 September 2026. `EXACT-COMPUTATION-SCOPED`, source bridge missing.

This note implements the bounded GF-3/GF-4/GF-5 contract from packet 05. It
does not assert an actual global presentation for a Keller source. No
source-faithful record with all of the following was present in the current
packet:

\[
\Gamma=\pi_1(\mathbb A^2-D),\quad H=F_*\pi_1(V),\quad
\text{based retained meridians},\quad \text{infinity relations},\quad
\text{the actual cover action}.
\]

The frozen input is therefore explicitly a **synthetic control**, not a
surrogate JC2 source. It uses

\[
\Gamma=\langle a,b\mid a^2=1\rangle
\]

with a transitive degree-two action in which `a` swaps the sheets and `b`
fixes both sheets. The base sheet is 0, so `H` is its stabilizer and has
index 2. The deterministic right Schreier transversal is

\[
t_0=1,\qquad t_1=a.
\]

The checker exposes the canonical positive-edge Schreier edges

\[
s0\_a=1,\quad s0\_b=b,\quad s1\_a=a^2,\quad
s1\_b=aba^{-1}.
\]

The tree edge `s0_a` is imposed as an exact Schreier identity and omitted
from the resulting H-generator list, leaving `s0_b`, `s1_a`, and `s1_b`.

The input also gives the subgroup generators \(a^2,b,aba^{-1}\), based paths,
and the infinity relation (a^2). The presentation relation is replayed on
both sheets and rewritten in the stabilizer presentation. The checker also
requires the supplied subgroup list to rewrite to each canonical non-tree
Schreier generator exactly once; stabilizing the base sheet alone would not
certify that the input list is the claimed index-two subgroup.

## Two exact filling controls

The first case fills only the based retained meridian (b). The candidate
cyclic quotient sends

\[
s1\_b\longmapsto 1\in\mathbb Z/2,\qquad
s0\_b,s1\_a\longmapsto0.
\]

It kills every Schreier relator and the retained relation (s0\_b), while
retaining the nonzero image of (s1\_b). The checker therefore emits the
finite certificate

\[
H_{\mathrm{fill}}\twoheadrightarrow\mathbb Z/2\mathbb Z,
\qquad H_{\mathrm{fill}}\ne1.
\]

The second case adds the based retained meridian (aba^{-1}). Its exact
Schreier word is (s1\_b), whose value is 1 modulo 2. The same candidate
quotient is consequently killed by that retained relation. The checker
reports the exact source-labelled relation and does **not** infer that the
resulting quotient, or (H_{\mathrm{fill}}), is trivial.

Both results are finite exact statements about the frozen presentation and
action. The script checks every Gamma relator on every sheet, transitivity,
the index, all Schreier relators, every retained relation, and the cyclic
quotient map. A separate additive evaluator is used for the cyclic map, and
the expected surviving/killed outcomes are asserted as behavioral controls.

## First unsupported source bridge

The first missing implication is not group theory. It is the construction,
from an actual hypothetical Keller pair, of a source-faithful finite record:

1. a complete finite presentation of \(\pi_1(\mathbb A^2-D)\), including
   infinity relations and chosen base paths;
2. the actual degree-\(N\) cover action and the stabilizer subgroup of the
   chosen source sheet;
3. the based words in that stabilizer represented by every retained prime;
4. a justification that the finite record includes all relations needed for
   the actual global complement.

The packet-05 filling lemma supplies the conditional conclusion

\[
H/\langle\!\langle m_i\rangle\!\rangle_H=1
\]

for the original source plane. The current checker can consume that record
once supplied, but the synthetic input cannot manufacture it. In particular,
local permutation supports, a fixed-sheet choice, or an anonymous finite
cycle are not accepted as source-labelled meridians.

## Nonclaims

- This is not a presentation of \(\pi_1(\mathbb A^2-D)\) for a Keller map.
- It is not a polynomial map, a cover of a Keller source, or a JC2 control.
- The nontrivial quotient is only a certificate for the synthetic `H_fill`.
- A candidate quotient being killed does not compute \(H_{\mathrm{fill}}=1\).
- Even an actual proof that \(H_{\mathrm{fill}}=1\) would be a necessary source
  condition, not a proof that the map is an automorphism.
- No universal retained-meridian survivor, source transfer, or JC2 theorem is
  claimed.

Replay:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/154-gf3-filling-certificate/check_gf3_filling_certificate.py
```
