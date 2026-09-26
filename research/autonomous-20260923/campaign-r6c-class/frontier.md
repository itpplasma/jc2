# R6(c) Q3 orbit closure packet

## Frozen target and current boundary

Target: exclude the full Q3 Galois orbit (six parameters) in the protected-rigid
`(4,14)`, `s=7`, `I>=2` family. The parameter `a` is a root of

```text
a^6 - (113480/1971)a^5 + (73045600/53217)a^4
    - (307424000/17739)a^3 + (2166400000/17739)a^2
    - (24217600000/53217)a + 12416000000/17739.
```

Use only this family's actual curve complement and the reviewed actual-plane
abelian-complement consumer. Do not invoke the SP1/SP3 source producers: their
reviewed contracts have `I=1`, while this family has two persistent bad
normalization points and `I>=2`.

## Cheapest falsifier of the producer shortcut

The proposed extension of the I=1 scalar one-prime squeeze to I=2 fails at
the exact ledger `e=4, c=2, J=2, L=0, mu=9`; separate local germs and tail
congruences satisfy its scalar constraints. The reviewed control does not
construct a full Keller cover, so it retires only that scalar implication.
This is the first gate: any Q3 exclusion must use the actual full complement
group and the reviewed Keller consumer, not the I=1 source bridge.

## Intended theorem-sized sector

1. At one exact real Q3 root, certify the affine complement group is `Z` by a
   source-pinned Zariski--van Kampen computation and an independent group/oracle
   check. Finite root-approximation samples alone do not imply a family result.
2. Prove Q3 irreducible over `Q`; its six roots form one Galois orbit. The
   reviewed finite-quotient transfer F6 then gives the same finite quotients
   as `Z` at every conjugate. The reviewed abelian-complement consumer excludes
   an actual Keller map of degree `mu>1` with any of these complete divisors.
3. The construction has `deg(p,q)=(4,14)`, two persistent normalization bad
   points, and protected coefficient `nu_1=112-12a != 0` at every Q3 root.

No implication is drawn for Q4, the remaining (4,14) exceptional values, other
degree frames, or the unrestricted R6(c) class.

## Carrier, data, and first computational checkpoint

Original carrier: the affine plane curve parameterized by `p=t^4+4t` and

```text
q_a(t) = t^14+14t^11+70t^8+140t^5+70t^2
         -(3a/10)(t^10+10t^7+30t^4+20t)
         +a(t^6+6t^3+6)+(70-6a)t^2.
```

This is the exact Laurent-truncation polynomial in bb5's `(4,14)`, `s=7`
family. Its complement is `A^2_C minus C_a`; the Keller
normalizer is used only conditionally through the reviewed actual-source
consumer if `C_a` were a complete nonproper divisor.

Exact input: irreducible Q3 polynomial above; selected root is the unique real
root in `(6.48,6.49)`. First checkpoint: compute `pi_1(A^2\C_a)` from the full
x-projection braid monodromy and independently replay the group relations.

Verifier plan: retain exact defining polynomial, algebraic-root enclosure,
all discriminant points and braids, source script hash, and GAP transcript.
The exact sheared-projection control gives degree 37 and squarefree degree 21
at Q3, versus degree 37 and squarefree degree 23 at generic `a=2`; Singular
independently reproduces both directly from the normalization. The all-at-once
local ZVK attempt timed out at 120 seconds after reporting the exact x-
discriminant pattern `[(1,1),(1,6),(2,3),(7,2)]`. A separate certified
geometry phase completed in 107.5 seconds and produced 11 critical values
and 34 segments. The segment-level primary pipeline and independent
normalization tracker are frozen in this directory for a Slurm array; no Q3
complement-group verdict is claimed yet.
