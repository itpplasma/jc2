# Audit: reducible nodal generating core

Date: 2026-09-21.  Independent proof-audit; no repository or Git state
changed.

## Verdict

**PASS, scoped to the stated complete nodal `A1`-normalized union and the
actual based-generation hypothesis.**  The single-local-surjection proposal
is correctly falsified by affine-complement abelianization.  The Euler ledger,
C262 saturation, common-retained-sheet union bound, and final transitive-action
contradiction all check.  The root-of-unity pair remains explicitly
conditional on a two-meridian based generation certificate.

Frozen candidate:
`/home/ert/proj/jc2-scratch.WuqWEE/sol-reducible-generating-core.md`
SHA-256 `71726712defcafb938db166ea43ff788dcfccba7cfad8485ce40ba398cd7641f`.

Consumed actual-source inputs: C31 SHA
`426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`, C126
SHA `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`,
C201 SHA `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`,
and C202 SHA `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.
The repaired C262 input is consumed at candidate SHA
`0b32b041313445d8b58aa712246340a92b8e6541f75ac563f74878654b0180fd`, with
final review SHA `828da8d7917de706e3e2dd0d2d729f6aac9a0aa64212c86a452ee64c9b2e3cfb`.

## Audit

### Single-local falsifier

For a reduced affine divisor with `h>1` irreducible components,
`H_1(C^2\D;Z)=Z^h` with basis the component meridians.  A sufficiently
small ball at a total-unibranch point on `C_i` meets no other component, so
every local loop has global linking vector in `Z e_i`.  Its local-group image
cannot surject onto the global group when `h>1`; consequently the fundamental
group map cannot be surjective either.  This is an abelianization obstruction,
not merely a failure to find words.

### Euler ledger and node cancellation

For a connected nodal union, with intrinsic node counts `nu_i`, mutual-node
incidences `m_i`, and total mutual-node count `M`, normalization and
inclusion-exclusion give

    chi(C^2\D)=1-h+M+sum_i nu_i,
    chi(C_i^sm)=1-2 nu_i-m_i.

C126's actual retained sets give the exact source fibre counts
`2d_i-mu` at an intrinsic node and `d_i+d_j-mu` at a transverse mutual
node.  Substitution into C31's original-source Euler stratification cancels
all node terms:

    1=mu(1-h)+sum_i d_i.

Therefore, with `e_i=mu-d_i`,

    sum_i e_i=mu-1.

The calculation handles repeated intrinsic branches and component
intersections separately; no node is counted twice in the mutual sum.

### C262 saturation at one smooth point per component

Choose a smooth total-divisor point `y_i` on each component and transport
all retained sets into the same actual sheet frame.  C262 gives

    n_i >= 1+sum_(j != i)e_j
        = 1+(mu-1)-e_i
        = d_i.

The actual source fibre injects into the retained set `R_i`, so `n_i<=d_i`.
Thus `n_i=d_i`, every retained sheet in `R_i` is an actual etale local
section, and

    R_i subset Fix(rho(K_i)).

This uses C262 at smooth total-unibranch points and does not confuse a global
component with an unibranch point after adding other components.

### Common fixed sheet and generation distinction

The union bound in the common sheet carrier is exact in the needed direction:

    |intersection_i R_i|
       >= mu-sum_i|Omega\R_i|
       = mu-sum_i e_i
       = 1.

Choose a sheet in this intersection. It is fixed by every `K_i`; if the
actual based local groups generate `G`, the sheet is fixed by all of `G`.
The actual complement cover is connected, so `G` acts transitively on the
`mu>1` sheets, contradiction. The same proof only needs the images of the
`K_i` to generate the actual permutation image; abstract group generation is
stronger than necessary, while normal generation is insufficient because
conjugates need not fix the same sheet.

## Root-of-unity boundary

The packet's `(3,5)` root-of-unity calculation correctly derives
`d_1+d_2=mu+1`, hence `e_1+e_2=mu-1`, and the common-retained-sheet
conclusion. I do not promote its final exclusion: the required based positive
meridians, with connectors, must still generate the complement or its actual
sheet action. The known normal-generation fact and the infinity contact data
do not supply that stronger statement.

**FIRST BAD BRIDGE:** none in the uniform nodal generating-core theorem under
its explicit joint-generation hypothesis.

**NONCLAIMS:** no two-generator result for the root-of-unity complement, no
extension to triple/nonordinary contacts, no componentwise generation inferred
from the contact graph, and no unrestricted JC2 conclusion.

**REOPENING CONDITION:** reopen if retained sets are not transported in one
actual sheet frame, if C126 node counts/separation fail, or if “generation”
is weakened to normal generation without a permutation-image argument.
