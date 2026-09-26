# Uniform 6a link homology in the sole-active r=3, mu=9 cell

Status: AUTHOR-PROOF for the local link theorem below; the actual-source
application is conditional only on the reviewed SA8 entrance and LAT. This
packet does not exclude the coprime mu=9 profiles or close SA9.

Author checkpoint when first derived: `7a64bc9b6f2e787069f13407053c52b011b05fa5`.
Review base: `e47afe2a43f687b0220102fce94c47f7a5d4cc12`; the frozen SA7,
SA8, PIN, all-n A6 and LAT inputs below are unchanged between these commits.
The independent integer-chain oracle is `oracle.sage.py`; the finite local
pair and symbolic block-chain replay is `check.py`. No review has been
requested by the author.

## Theorem

Let `n=6q+3`, `q>=0`. Take a transitive six-sheeted representation of the
torus-knot group `T(2,n)` in the reviewed 6a meridian profile: both meridians
are 4-cycles, their supports have union six, and their image is the degree-six
S4 action. The first homology of the associated branched cover of `S^3` is

    H_1 = Z/(2q+1) = Z/(n/3).

The order-one case `n=3` means the zero group.

## Local representation and marking

The reviewed SA8 census identifies the 6a profile by `ord(ab)=3`,
`n=3 mod 6`, and image S4. Fixing one meridian to

    a = (0 1 2 3)

on sheets `0,...,5`, the exact S6 enumeration in `check.py` finds four second
meridians `b` satisfying the 6a relation, support, and image-order conditions.
They form one orbit under the centralizer of `a`. Thus every ordered local
pair is simultaneously conjugate to

    b = (1 4 3 5).

Here words act on the right and are read from left to right. The product `ab`
is `(0 4 3)(1 2 5)`, so `(ab)^3=(ba)^3=1`. This finite classification is only
used to identify the local branched cover; it does not replace the uniform
homology calculation.

## Covering chains and branched filling

Use the meridional presentation

    <a,b | (ab)^k a = (ba)^k b>,     k=(n-1)/2=3q+1.

The connected presentation cover has vertices `v_0,...,v_5` and oriented
edges `a_i:i->a(i)` and `b_i:i->b(i)`. Branched filling kills one lifted
meridian cycle for each cycle of each meridian permutation. In edge notation,
the six filling cycles are

    a_0+a_1+a_2+a_3, a_4, a_5,
    b_1+b_4+b_3+b_5, b_0, b_2.

The generators `a,b` are two based Wirtinger meridians of the same knot
peripheral class. The standard branched-fill construction kills the lifted
meridian powers on every peripheral orbit; recording the cycles for both
based generators is the same normal meridian filling used in the reviewed
A6 covering-chain proof, and adds no extra filling relation.

Consequently the filled `C_1` quotient is free with basis

    A=a_1, B=a_2, C=a_3, D=b_3, E=b_4, F=b_5,

where `a_0=-A-B-C`, `a_4=a_5=0`, `b_1=-D-E-F`, and `b_0=b_2=0`.
The boundary matrix, with rows `v_0,...,v_5` and columns `A,...,F`, is

    [ 0  0  1  0  0  0 ]
    [-1  0  0  0  0  1 ]
    [ 1 -1  0  0  0  0 ]
    [ 0  1 -1 -1  1  0 ]
    [ 0  0  0  0 -1  0 ]
    [ 0  0  0  1  0 -1 ] .

Solving these six integer equations gives the primitive kernel generator

    c = A+B+D+F,     ker(d_1)=Z c.

Write `W_i` for the chain of the lifted path `aba` minus the lifted path
`bab`, both starting at sheet `i`; write `V_i` for the lifted chain
`(ab)^3-(ba)^3` from `i`. Reducing the six lifted paths in the filled edge
basis gives

| starting sheet `i` | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| `W_i` | 0 | `c` | 0 | `-c` | 0 | 0 |
| `V_i` | 0 | `2c` | 0 | `-2c` | 0 | 0 |

Since `(ab)^3` and `(ba)^3` return every sheet to itself, each inserted
three-block contributes the same lifted cycle at the same starting sheet.
For arbitrary `q`, the six lifted relator chains are therefore exactly
`q V_i + W_i`; their image in `ker(d_1)` is `(2q+1)Zc`. Hence

    H_1 = ker(d_1) / im(d_2) = Zc/(2q+1)Zc.

The calculation is integral and uniform in `q`; no extrapolation from a
finite list of knot exponents is used. The link homology depends only on the
presentation cover and the meridian fillings, so higher cells of a knot
exterior presentation are immaterial to `H_1`.

## Actual-plane source consequence and boundary

For an actual sole-active `r=3, mu=9` Keller source, reviewed SA8 gives `u=0`
and the two distinct cusp places have 6a or 6b local orbits. Each nontrivial
local orbit is a point outside the original plane, so with `u=0` both marked
singular points lie on the same unique missing curve `Z`. Theorem A gives
rational-homology-sphere links, and the plumbing identification in reviewed
LAT identifies their finite link `H_1` with their exceptional discriminant
groups. Thus two 6a cusps with exponents `n_+,n_-` can pass LAT only if

    gcd(n_+/3, n_-/3)=1.

When this holds, the abstract direct sum is cyclic and can embed in `Q/Z`;
LAT alone leaves such a marked source profile open. For a 6a/6b pair, the
reviewed 6b result gives 3-torsion in the finite local link group, so LAT
excludes the pair when `3 | n_6a/3` (equivalently `9 | n_6a`). The pairs with
coprime local orders remain open. These are necessary source-lattice filters,
not constructions of Keller pairs.

The argument is specific to the original plane: LAT uses the unimodular
intersection lattice of a compactification of `A^2`. A `C x C*` control lacks
that boundary basis, and the three-dimensional control has no curve-generated
middle-dimensional lattice. No invertibility conclusion for a control is
claimed.

## Reproduction

`check.py` enumerates the finite six-sheet 6a pairs and verifies the symbolic
block-chain table using integer edge vectors. `oracle.sage.py` independently
uses Sage permutation groups and Sage integer matrices to enumerate the pair
class, construct lifted edge chains, compute the integral boundary kernel,
and replay several exponents through exact matrix arithmetic. The uniform
step itself is the displayed identity `qV_i+W_i`.
