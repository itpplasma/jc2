# Orbit 1806: complete integral link-cover homology

24 September 2026. Scoped research packet; no source-admission claim.

## Claim

For every transitive seven-sheet action with two meridians of cycle type
`[3,2,1,1]`, support union seven, product `c=ab` a 7-cycle, and cusp
relation residue `k=3 mod 7`, the actual meridian-filled cover of `T(2,n)`
has

    H_1(M_n; Z) = 0,       n=2k+1=7+14m, m>=0.

In particular this holds for the local action in frozen item-2 orbit 1806.
Its mod-two defect is zero, and its integral link homology is also trivial;
the local cyclicity and torsion-linking tests therefore give no exclusion.
This identifies an exact abstract link survivor. It does not establish that
the pair is placed as a complete isolated cusp orbit in an actual Keller
normalizer, nor does it admit the census passport to a Keller source.

## Target representative and central fibre

Restrict the reviewed witness for orbit 1806 to its seven-sheet component
with labels `[0,1,2,3,4,5,7]`, then relabel in increasing order. The two
permutations are

    a = (0,2,3,1,4,6,5) = (1 2 3)(5 6),
    b = (1,0,4,3,5,2,6) = (0 1)(2 4 5).

Products act by applying the left factor first. Then `c=ab` is a 7-cycle,
`c^3 a = b c^3`, and the admissible odd exponents are exactly
`n=7+14m`. The central regular-fibre permutation is
`h=c^n=1` for every such exponent. Thus its central blocks are the seven
singletons; none is quotiented away. The actual filling uses all four
`a`-cycle meridian discs, for cycle lengths `3,2,1,1`.

The parity counts are `z(a)=4`, `z(c)=1`, and `z(x)=4` for `x=c^3a`, with
one fixed point of `x`. Hence the reviewed defect is `4+1-4-1=0`. In the
filled Seifert cover the base is a sphere, with one order-two fibre and the
fibre over the order-`n` cone of multiplicity `n/7=1+2m` (multiplicity one
at `m=0` is omitted). The meridian fillings themselves add only regular
fibres, since `h=1`. This includes the full fixed-sheet and nontrivial-cycle
filling data rather than deleting it.

## Integral chain presentation and recurrence

Use one vertex per sheet and oriented edges `a_i:i->a(i)` and
`b_i:i->b(i)`, ordered `a_0,...,a_6,b_0,...,b_6`. Let `D_n` have as columns
the seven lifts of

    R_n = (ab)^k a ((ba)^k b)^-1,   k=(n-1)/2,

followed by one meridian-filling disc for each cycle of `a`. The boundary
map is `d_1(a_i)=v_{a(i)}-v_i`, `d_1(b_i)=v_{b(i)}-v_i`; it has rank six,
and `im(D_n) subset ker(d_1)`. Thus `ker(d_1)` has rank eight and
`H_1(M_n;Z)=ker(d_1)/im(D_n)`.

For the displayed representative, the complete `14 x 11` matrix at `n=7`
(first seven columns are lifted relators; last four are the `[3,2,1,1]`
meridian fillings) is:

```text
 1 -1  1  0  0 -1  1 | 1 0 0 0
 0  0  1  0  0  0  0 | 0 1 0 0
 0  0  1  0  0  0  0 | 0 1 0 0
 0  0  1  0  0  0  0 | 0 1 0 0
 0  0 -1  1  1  0  0 | 0 0 1 0
 0  1 -1  0  0  1  0 | 0 0 0 1
 0  1 -1  0  0  1  0 | 0 0 0 1
 0 -1  1  0  0 -1  0 | 0 0 0 0
 0 -1  1  0  0 -1  0 | 0 0 0 0
 0  0 -1  0  0  0  0 | 0 0 0 0
 0  0  1 -1 -1  0  0 | 0 0 0 0
 0  0 -1  0  0  0  0 | 0 0 0 0
 0  0 -1  0  0  0  0 | 0 0 0 0
-1  1 -1  0  0  1 -1 | 0 0 0 0
```

Its Smith diagonal is `(1,1,1,1,1,1,1,1,0,0,0)`. Hence `im(D_7)` is a
primitive rank-eight sublattice of `Z^14`. Since it lies in the rank-eight
kernel of `d_1`, it equals that kernel, and `H_1(M_7;Z)=0`.

For every compatible pair in this seven-sheet profile, `ab` and `ba` are
7-cycles. At any starting sheet the path `(ab)^7` traverses each `a_i` and
each `b_i` exactly once: its successive `a`-edge origins run through all
sheets under `ab`, and the corresponding `b`-edge origins are their images
under `a`. The path `(ba)^7` has the same edge-count vector, with the roles
reversed. Therefore, in the abelianized lifted relator, each extra block
of seven in `(ab)^{3+7m}` and `(ba)^{3+7m}` cancels exactly. The filling
columns are independent of `n`, so

    D_(7+14m) = D_7   for every m>=0.

This is an exact chain recurrence, not an inference from sampled exponents.
It proves the stated integral homology for all admissible `n`.

## Pair coverage and independent oracle

Conjugate `a` to `(0 1 2)(3 4)` with fixed points 5 and 6. Enumerating the
420 permutations `b` of type `[3,2,1,1]` with five-point support leaves
exactly 36 pairs whose support union is seven, `ord(ab)=7`, and
`(ab)^3a=b(ab)^3`. Every one has the unique relation residue `k=3 mod 7`.
The Python certificate computes the integral `D_7` Smith form for all 36
and checks the block recurrence at several exponents. This covers the whole
abstract pair profile containing the orbit-1806 witness, not just its labels.

The independent GAP oracle forms the preimage of a sheet stabilizer in the
two-generator knot group, uses Reidemeister--Schreier, then kills the actual
conjugates of the `a`-cycle powers and abelianizes. It independently returns
trivial `H_1` for all 36 pairs at `n=7,21,35`. The all-exponent conclusion
comes from the chain identity above.

Since `H_1(M_n;Z)=0`, the torsion linking form is the unique form on the
zero group. The local link passes the cyclicity/marked-torsion obstruction.
No actual Keller placement follows. Keep orbit 1806 OPEN at source admission
and broader R7 status.

## Reproduction

Run from the repository root:

```sh
timeout 120 python3 research/coord-20260922/bp1-r7-1806-integral-link/integral_link.py
timeout 120 gap -q research/coord-20260922/bp1-r7-1806-integral-link/gap_oracle.g
```

The scripts are exact local computations with separate presentations; they
do not re-run or promote the upstream census.
