# Independent Luna review: E-SPECIAL finite-monodromy consumer

20 September 2026. **PASS WITH SCOPE.** This is an independent proof audit of
`02-finite-monodromy-keller-consumer.md`, with packet 01 as context and only
the primary inputs named by that note. It does not edit `PLAN.md`, the proof
graph, or the route ledger, and it does not claim unrestricted Keller or JC2.

## Frozen inputs and replay

The review is frozen at

    origin/main = main@72c138c322007c263042350196efa5e2219c4039

The concurrent worktree changes were left untouched. The audited source
hashes are:

| input | SHA-256 |
|---|---|
| `02-finite-monodromy-keller-consumer.md` | `fec2ec63357dec5b7be1ad730fa4f7f80b4ad8a3f309bfba3f7c724b77f8d98e` |
| `01-extension-defects-and-euler-replacement.md` (context) | `94c2cdd5e540d67f16688d16d915d03eb3bb07abcd707cf1fd1f9cce0be32cbc` |
| `path-e-high-genus-20260920/e_exact.py` (auxiliary control) | `a79a1c8586b0388a81b53add798be23c2a6b1b62dacb219f87b5a332c231a92e` |

Replay:

    python3 research/r30-general-polar-rules/path-e-high-genus-20260920/e_exact.py --self-test

Result: `AUTHOR_EXECUTED_EXACT_CONTROLS`, Python 3.14.6, SymPy 1.14.0.
The supplied hyperelliptic controls returned an exact obstruction for `n=5,7`
in the non-affine systems and a compatible unique supplied-system solution for
the isotrivial systems. The receipt itself explicitly reports
`geometric_source_certified_by_this_code: false`, so this replay is only a
control and is not evidence for Theorem FM, Theorem GL, or a universal source
claim.

## Audited deductions

### Zaidenberg adapter and correction boundary

The note uses the correct part of Zaidenberg 1988: Section 1.2 defines
geometric monodromy as a puncture-preserving mapping class, Proposition 4.10
says finite degeneration is of finite type, and Theorem 5.3 gives the three
finite-type structures. In type II the total number of `C*`/crossing connected
components is at most `s-1`; in type III the generic fiber covers the smooth
component with degree equal to its divisor multiplicity. These are precisely
the facts used by the note.

The all-closed-fibers hypothesis supplies the primitive/irreducible generic
family required by that theorem: a reducible geometric generic fiber would,
after the standard Stein factorization of the polynomial map, give a
nontrivial polynomial factorization `P=h(R)` and hence reducible fibers for
generic closed values. For complete formal self-containment, the source note
could state this one-line adapter explicitly; it is not a mathematical change
to the consumer.

The nowhere-vanishing `dP` makes every affine fiber smooth and reduced. Thus
type I is impossible; irreducibility in type II leaves only `A^1` or `C*`;
irreducibility removes the attached `A^1` components in type III, and
reducedness makes the covering degree one. Hence the displayed trichotomy

    F_c ~= A^1,  F_c ~= C*,  or  F_c diffeomorphic to the generic fiber

is valid. The `C*` option retains the required `s>=2` qualification.

The 1992 erratum is respected: it retracts the acyclic-surface Proposition
6.5/Theorem 6.4 route and corrects the exhaustion function to `||x||^2`.
The reviewed argument uses neither the retracted rectification nor the false
singular-`C**` exclusion; it uses only the corrected finite-degeneration
structure theorem and rectifies a line in the actual plane via AMS.

Primary checks: [Zaidenberg 1988](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=1308&what=fullteng), especially pp. 504--505, 516--519, and [the 1992 erratum](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=1019&what=fullteng), p. 437.

### Euler identity and the elliptic one-puncture corner

For the original whole plane, `chi_c(C^2)=1`. If the generic completion has
genus `g` and `s>=1` punctures, put `d=2g+s-2`; then
`chi(Gamma)=-d`. Additivity over a finite set `Sigma` containing every
bifurcation value, together with local triviality off `Sigma`, gives exactly

    1 = -d + a(1+d) + b*d = a + (a+b-1)d,

where `a` and `b` count the `A^1` and `C*` fibers. Fibers with zero Euler
defect remain in `Sigma` and are correctly included in `a+b` even though they
add no separate defect term.

For `d>=2`, `a+b=0` and `a+b>=2` are impossible, so `a+b=1` and then
`a=1,b=0`. The only positive-genus case with `d=1` is `(g,s)=(1,1)`;
Zaidenberg’s `s-1` bound forces `b=0`, and `1=2a-1` gives `a=1`. No
exceptional value is silently omitted. This is the load-bearing whole-plane
Euler step, and it does not apply to the localized `chi=0` control.

### AMS and Chau consumers

An `A^1` fiber in the original `C^2` is rectified by the
Abhyankar--Moh--Suzuki theorem to `{X=0}` in polynomial coordinates. Since
`P-c` is reduced and irreducible, its prime principal ideal is `(X)`, so
`P-c=lambda X`; `P` is a coordinate. This use is confined to the actual
plane, not an arbitrary acyclic surface. [Palka, Theorem B](https://arxiv.org/pdf/1405.5391), p. 1, has the required embedded-`A^1` statement.

If `g=0`, the trichotomy gives geometric genus zero for every closed fiber,
and hypothesis 2 already gives irreducibility for every fiber. Chau’s Theorem
3 therefore applies with its actual hypothesis (all fibers irreducible and
of one geometric genus), yielding that `P` is a coordinate. [Chau, Theorem 3](https://arxiv.org/pdf/1005.3866), pp. 1--4, matches this use.

### Generic lift to finite geometric monodromy

Theorem GL is correctly conditional on a derivation of the *original* source
function field that is regular on the complete generic curve and logarithmic
along the complete boundary. Resolving the pencil only at infinity preserves
the open `C^2`, gives `p|C^2=P`, and puts every pole locus, vertical boundary,
branch value, and boundary intersection over a finite set of base values.
After deleting that set, `p` is smooth proper, the complete boundary is a
disjoint finite-etale divisor, and the field derivation spreads to a regular
vector field with `V(p)=1` tangent to that divisor.

Compact local flows then trivialize the complete pointed fibers. For `g>=2`,
`Aut(C_0,S_0)` is finite, so every loop in the complement has monodromy
represented by a finite-order puncture-preserving mapping class. A small loop
around each original finite bifurcation value lies in this complement; hence
the exact geometric monodromy required by Theorem FM is finite. This is not a
finite `H^1` representation argument and does not forget any actual puncture.

The spread is valid only after the complete generic lift is assumed. It does
not assert regularity over excluded values, does not multiply the derivation
by a denominator, and does not use a ramified base change.

### Keller/source preservation

The Kaliman input is used only as a target automorphism of the original
Keller map, so the source remains the original affine plane. After the target
change, `J(P,Q)=1` gives `dP` nowhere zero and all genus, puncture, and
boundary data are recomputed for the new `P`; no old degree or infinity data
are transported. Once `P` is a coordinate, the displayed `R`-coordinate,
`Q=R+f(P)`, and the four polynomial inverse identities are valid, and
composition with the target automorphism returns an inverse for the original
pair. The proper `A^1 x P^1` model is constructed only after this coordinate
descent and is not used to prove it.

## Scope boundary and first unsupported bridge

`VERDICT: PASS WITH SCOPE` for Theorem FM, Theorem GL, the finite-degeneration
adapter, the all-value Euler consumer including `(g,s)=(1,1)`, the AMS/Chau
consumers, and the stated source-preserving target-coordinate bookkeeping.

The first unsupported implication toward E-GENERIC/JC2 is exactly

    actual reduced polynomial Keller source on the high-genus branch
      => existence of a complete pointed generic logarithmic lift.

The note treats that lift as an explicit E-GENERIC conditional input; it does
not smuggle in the concurrent affine-exhaustion packet, a finite-value
extension theorem, or a universal Keller conclusion. The reviewed result is
therefore a conditional consumer/reduction, not JC2 completion. The suffix
that survives review is: if E-GENERIC supplies the complete lift, Theorem GL
eliminates the `g>=2` branch, while the all-value Euler/AMS and Chau steps
eliminate `g>=1`/`g=0` under Theorem FM’s exact hypotheses.
