# Independent audit: indecomposable conductor dichotomy

VERDICT: PASS WITH SCOPE

No unsupported load-bearing bridge was found in the new extension from the
reviewed conductor certificate dichotomy to the indecomposable-projection
statement. The result is an author-level scoped theorem, not a JC2 proof.
The member and Keller-source conclusions remain conditional on the frozen
C/265--266 interfaces and their stated hypotheses.

## Freeze and reviewed objects

The shared research checkout was first inspected at `9a7c8668`; concurrent
work then advanced `main` to the merge commit
`5104aec8e7293d4ab4cdf8a6253f6a872dafac4b`. The two reviewed files were
unchanged between those revisions and are clean relative to the final frozen
HEAD. This report freezes the latter revision.

```text
HEAD:       5104aec8e7293d4ab4cdf8a6253f6a872dafac4b
packet:     research/frontier-global-20260920/C/indecomposable-conductor-dichotomy-20260921.md
packet SHA: 587f2705be56eed118fd4e74cfc8a305174f758c092bba298b9826ed6402f26
checker:    research/frontier-global-20260920/C/check_primitive_projection_20260921.py
checker SHA:5af883b56d3068e1929017af77e4003febcd9638846d491f1e9fedbea4f7f4e1
input P:    6a60312220de7732289e32c1685cac2d2a1e902e1543c617bd41890da76b3966
C/268 rev:  9e4d54197d67f71d2ea8dd81085f1068ec61327faeb4027804d5f01415240925
C/269 rev:  78460b42eafc09d88237b8e84b4a6334cff4262818490112ea0156334b98c95c
C/265 rev:  1ccdabd1e977ee59efee895ddeac75c9939eda718d99e879a1596d779c4ccc73
C/266 rev:  41337852e8fa8fed1c18c0f53333e5b55d41bcbba2eb44895f9e4e1ab1d07b
```

The packet hash is
`587f2705be56eed118fd4e74cfc8a305174f758c092bba298b9826ed6402f26`.

## Reviewed scope

I independently reconstructed:

1. The standalone primitive-projection certificate: the unit-circle minor
   lemma, transfer from the large-infinity branches to the generic
   fibre, the exact role of indecomposability, and the finite symmetric-product
   bound.
2. The new degree-residue producer (R): closure of the canonical space under
   multiplication by `p`, reduction by `1,m`, and the invocation of the
   reviewed C/268 rank-two theorem.
3. The dimension/codimension calculation and the threshold
   `delta_bad >= s-1-floor((s-1)/r)`.
4. The specification-to-code correspondence and mutation behavior of the
   supplied checker.
5. The exact scope of the unchanged C/265--266 member-transfer and the final
   cyclic source consumer.

I did not re-promote C/268, C/265, or C/266; their reviewed conclusions are
imported only at their frozen scopes.

## Evidence

### 1. Primitive projection and the removed homogeneity assumption

For monic `p` of degree `r`, the branches over `u=U^r` have
`t_i(U)=U zeta^i+O(1)`. Thus the leading pair and triple evaluations are the
corresponding powers of `r`-th roots of unity. For three distinct unit-circle
points, a vanishing determinant means that three points of one circle lie on a
second circle. The two circles must coincide, so either all `z_i^d` agree or
all `z_i^(s-d)` agree. The residue exclusions forbid both alternatives for a
triple containing `(1,zeta)`; for prime `r`, every pair ratio is primitive and
the same argument covers every triple.

For composite `r`, indecomposability of `p` is used exactly once: the standard
polynomial block/monodromy correspondence makes the generic monodromy
primitive. The large-circle continuation supplies a regular cyclic `r`-cycle.
Burnside--Schur then gives 2-transitivity for composite degree; the prime
degree case was already handled directly by the unit-circle argument. I
checked the cited theorem statement in Evdokimov--Ponomarenko,
`arXiv:math/0310373`, which states “2-transitive or a subgroup of the affine
group of prime degree.”

If a pair or triple determinant vanished identically, monodromy transports it
to a pair `(0,1)` or a triple containing `(0,1)`. The nonzero leading term at
infinity contradicts that identity. This only needs 2-transitivity on ordered
pairs, and never invokes ordered 3-transitivity or unordered-triple
homogeneity. The argument therefore has the exact advertised indecomposable
scope.

### 2. Degree-residue producer (R)

Assume `L0` is larger than the shear space and choose a least-degree
non-shear `m`. If its leading degree were divisible by `r`, subtracting the
matching power of the monic `p` would give a lower-degree non-shear, so its
degree is not divisible by `r`. Under failure of (R), its degree is therefore
congruent to `s` modulo `r` and is below `s`.

The canonical `I` is an `R=C[p]`-module because each local completed algebra
contains the coordinate `p` and is a ring. Descending degree, every element of
`I` of degree at most `s` is reduced by powers of `p` and of `p^k m` to
`R+Rm`: a nonzero term in the `s` residue class has degree at least `deg(m)`
by minimality. The same reduction applies to `q`, so `q` also lies in
`R+Rm`, and `span_K(L)` has dimension at most two. The reviewed C/268 theorem
then forces `L0` to equal the shear space, contradicting nonrigidity.

This checks the subtle point that `q` is in `I` and that the reduction is made
inside the full canonical local-algebra space, not inside a selected list of
vectors. Coprimality gives `C(p,q)=C(t)`, supplying the birational hypothesis
used by C/268; the packet should state this implication explicitly in a
future wording cleanup.

### 3. Dimension and conductor threshold

The local jet map to the direct sum of `T_P/Ahat_P` is surjective by CRT at
the distinct normalization parameters. Its kernel is the canonical `I`, and
each summand has dimension `delta_P`; hence
`dim_C(C[t]/I)=delta_bad`. Restriction to polynomials of degree `<s` gives
`dim L0 >= s-delta_bad`. The shear space has basis the powers of `p` of
degree `<s`, hence dimension `1+floor((s-1)/r)`. Therefore

```text
delta_bad < s-1-floor((s-1)/r)
    => L0 is nonrigid
    => certificate
    => (under MT) pi_1(A^2 - Gamma)=Z.
```

The contrapositive source restriction is exactly the displayed bound. No
claim that this numerical bound classifies the rigid R1 case is justified.

### 4. Member and source interfaces

The new argument supplies only a certificate in the same full affine
conductor family `L=q+L0`. It does not identify a family member with a
universal incidence space by itself. The packet correctly imports C/265's
fixed local-profile neighborhood and C/266's directional member-transfer
isomorphism only for monic coprime degrees and the original complete
birational member. The certificate line uses the original `q` as intercept and
the new `m` as direction, so it stays in that same `L`; no Keller degree is
confused with the projection degree `r`.

The final cyclic source consequence is also correctly conditional: for a
complete irreducible support with `pi_1` equal to the primitive meridian group
`Z`, a transitive degree-`mu>1` cyclic monodromy sends a meridian generator
without a fixed sheet, contradicting the reviewed retained-sheet condition.
This does not exclude the rigid case, decomposable projections, special
infinity, or reducible supports.

## Checker and mutation audit

Command, from the frozen research checkout:

```text
python3 research/frontier-global-20260920/C/check_primitive_projection_20260921.py
```

Python `3.14.7`; 12 tests passed, 0 failures/errors. Counts were:

```text
exact_circle_minor_cases       180336
exact_adjacent_pair_minors     220984
exact_prime_triple_minors      195626
rational_integer_fibre_certificates 4
GL4_F2_group_order             20160
```

Run-log SHA-256:
`3f4456ad0ee816e1e46e9e93de8691a8f5d36b918a3fc51c5d0782247d84e349`.

The code-to-specification map is direct: `minor_zero` evaluates the exact
determinant of `(1,z^d,z^s)` in `Q(zeta_n)`; `predicted_zero` implements the
two alternatives in the unit-circle lemma; `certificate` checks every root,
all slope pairs, and every triple of a complete squarefree fibre; `bound`
implements (F). Two temporary, uncommitted mutation copies were used. Flipping
one determinant sign failed the exhaustive minor suites (mutation-log SHA
`baf7696f16306a6f87b26d9be2e55257b6af9bc26eb4c03a69b8c6cd4bdcb6dd`), and
replacing the triple check by `True` failed the special-fibre and imprimitive
controls (mutation-log SHA
`5770da776423d8a4866d2107f3735492edad1df99937a91f0fe4bb8c2eebf616`).
These are behavioral controls only; they do not prove the all-degree theorem.

## FIRST BAD BRIDGE

None within the assigned scope. Two wording clarifications should be made
before promotion: state explicitly that coprimality gives
`C(p,q)=C(t)` wherever C/268 is invoked, and normalize the packet's displayed
SHA strings without line wrapping. Neither changes the mathematics.

## CONDITIONAL SUFFIX THAT SURVIVES

The certificate-or-canonical-rigidity theorem for an indecomposable primitive
projection, and its canonical delta lower bound under the reviewed MT/source
interfaces, survive. The remaining R1 source contradiction is open.

## NON-CLAIMS

This review does not establish unrestricted JC2, does not remove
indecomposability, does not cover noncoprime/special infinity, decomposable
projections, reducible supports, or the heavy-R1 source forcing, and does not
promote the finite checker or any author packet to a universal topology proof.

## REOPENING CONDITION

Reopen if `I` is weakened from full completed local-algebra membership, if
Burnside--Schur is applied without a regular cyclic monodromy subgroup, if
unordered-triple transitivity is silently substituted for the present
2-transitivity argument, or if C/265--266 is used outside the fixed coprime
member-transfer scope.
