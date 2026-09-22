# Companion B=0 author freeze and execution

22 September 2026, frozen after the run completed at approximately
00:27 UTC. **AUTHOR-PROOF; fresh independent reconstruction required.**
Only this new continuation directory was written. No authoritative files,
shared index, commits, or remote refs were changed by this worker.

## Frozen candidate

Base commit: `afc549e23237159ad78d69dd122f663d34dc9c12`.

| File | SHA-256 |
|---|---|
| `proof.md` | `12363321ffe189dc7dd169d12d5020bcbfbf7f9e0cabe06768c128ca670aade1` |
| `check_companion.py` | `d6e5789f19a43f60718488257b0909ae8b9287db459644508bdc04cd9ec96c02` |

Combined new-file binary patch SHA-256:
`39e87e620757691c65431b12191ceb57305745b6b9840a25e6c9b0fee86fec6e`.
It is the concatenation, in that order, of `git diff --no-index --binary
-- /dev/null PATH` run from the repository root, using paths prefixed by
`research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/companion-b0-continuation/`.
This freeze/receipt is excluded from its own digest.

## Result and review contract

The exact claimed scope is the original smooth one-prime residue-one
marked cap, an actual supplied positive two-pair cable end, the same
covering action and connectors, and `B=0`. The candidate computes

    n+e=2G+2u-1, tau(K_cap)=-G,
    (n+e)-(2 tau(K_cap)-1)=4G+2u>0.

Here `G` is the total genus of the mirror-torus summands obtained from the
actual companion fillings, and `u` counts the solid-torus companion
pieces. This contradicts the reviewed transverse consumer at that scope.
The proof does not construct the marked-cap entrance or cable recognition.

The requested independent audit should reconstruct:

1. actual companion transfer (2.1), including every retained leaf;
2. rational longitude (2.2) and the signed edge determinant;
3. the meridian-sphere connected-sum decomposition (3.2) inside the
   original oriented source sphere;
4. integral fibre coefficient, the companion cases, and mirror chirality
   (4.4), rather than a classification of unmarked surgery types;
5. the simultaneous framing sum (5.3) and its use of the actual degree
   partition `sum delta_j=m(e-t+1)`;
6. source applicability and the inherited scope of the transverse bound.

For `B!=0`, the proposed general edge formula (2.5), including the
zero-`X_j` alternative, is a reduction only. The first remaining gap is
the simultaneous companion restriction and knot-type computation needed
to compare that framing with the transverse bound. No general
special-infinity exclusion or unrestricted JC2 result is claimed.

## Consumed dependency hashes

The source pins below are at the stated base; historical author headers
are interpreted with their current exact scoped reviews.

| Dependency | SHA-256 |
|---|---|
| `bridge-b-astra/proof.md` | `41a1668098eb7b2bde38d7d0f14bcdf80aa0b0726c830da3f53f3de9a78a3aab` |
| its `review-luna-20260922/review.md` | `ea40ba017e1c305795edde231d1a00acf855791b4c04cc9ca464402be49ebbbf` |
| `SI-stein-trace/02-result.md` | `8eb3a383a13c2b2e1001e33c2fc229a3369bc13fc0217a8a0b336ba3a69c8ac2` |
| `framed-pair-adapter-astra/proof.md` | `20f7b893e485cd565d7a44cfe386acfaab8ffca409c458fe59c8ebce4998285f` |
| its `review-luna-20260922/followup.md` | `5763fef515bb46e50283bc8c3febd9cdba7e9a9d73b2b02429214ae63b37bf2e` |

The new primary-literature use is Ozsvath--Szabo's tau additivity:
Proposition 3.2, printed pp.626--627, of *Knot Floer homology and the
four-ball genus*, Geometry & Topology 7 (2003),
[published primary text](https://msp.org/gt/2003/7-2/gt-v7-n2-p02-p.pdf).
The statement and proof were read; Lemma 3.3 and Corollaries 1.5/1.7 were
also read at their exact passages. Only these statements are imported.
The actual summand knot types and orientations are proved in this packet,
not supplied by the literature. No novelty claim or registry promotion
is made.

## Execution receipt

Executed from `/Users/ert/proj/jc2`:

```sh
python3 research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/companion-b0-continuation/check_companion.py
```

Exit status `0`. Exact captured output:

```text
Python 3.14.6; standard library exact Fraction arithmetic
Range: 2<=m<=9, 2<=r<=8, r<s<=12, gcd(r,s)=1; 1<=nu<=16
Target parameter rows: 240
Admissible local scalar rows with a primitive integral edge lattice: 158
Cone-count distribution: {0: 7, 1: 79, 2: 72}
One/two-row scalar-star blocks after integral repetition: 356
Integral Seifert-presentation rows: 2610
Named mutation/negative controls rejected: 7
Named controls: (e,n,G,u,t)=(8,1,0,5,5), (21,-14,4,0,1)
PASS: exact peripheral, transfer, Euler, homology and framing arithmetic
NON-CLAIM: these scalar rows do not realize a global action, cap, or Keller source
```

Field and specification: exact rational arithmetic with integer vectors in
the ordered target basis `(m_0,ell_0)` and source edge Hermite lattices.
The arithmetic oracle solves the two transfer equations directly, then
compares the closed framing formula. A second representation uses maximal
minors of integral Seifert homology presentations. These are behavioral
arithmetic checks, not source realizations or an independent review of
their specification. No floating-point tolerance, saturation, localization,
external package, hidden cutoff theorem, or denominator cancellation across
`B=0` is used. The zero-`X_j` case is excluded only within the proved
`B=0` source contract and is retained separately in the general formula.

The seven negative/mutation rejections cover two wrong edge-sign rows,
omission of retained sheets in companion transfer, omission of the retained
longitude term, a false positive fibre coefficient for a solid torus,
reversal of the longitudinal chirality sign, and the false torsion-free
claim for two order-two cones.

The writing-skill heading/prose check returned `PASS` for `proof.md`.
New-file `git diff --no-index --check` emitted no whitespace diagnostics
for the proof and checker; exit `1` records their new-file differences.
The mathematical-frontier skill kept this packet scoped to the actual
companion adapter and separate from coverage or status promotion.

No full repository gate, Lean run, independent mathematical review, source
realization search, or broad iteration beyond the two-pair `B=0` sector
was performed by this worker.
