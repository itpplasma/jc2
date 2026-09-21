# Independent hostile audit — polynomial local-core control

Date: 2026-09-21.

## Frozen inputs

* Candidate: `astra-universal-local-core-control.md`
  SHA-256 `40af2ae1c3a9e1ca44626d12e72d515c51c086b820485774486fdd0d78915977`.
* Checker: `check_universal_local_core_control.py`
  SHA-256 `2258c6856783b2aa8590cfb81be5096752cabe4c7c1b8d6851da9d20eacbc5aa`.
* Referenced C267/C280/C284/C285 files were read at the exact hashes printed in
  the candidate; all four hashes recomputed unchanged.
* Orevkov--Norbury section 6 was checked against the frozen local PDF and the
  cited arXiv HTML. It is correctly marked historical context, not a premise
  of the polynomial calculation.

## Verdict

**VERDICT: PASS, scoped to the displayed controls and conditional theorem.**
No unsupported load-bearing bridge was found in the reviewed scope. The packet
does not prove `(EXISTS)` or `(BAD)`, and correctly leaves the source-faithful
producer open. The only recommended changes are exposition-tightening points
listed below, not mathematical repairs.

## Reviewed scope and evidence

### 1. Degree-five polynomial and tube image

The displayed divided difference is exact:

    q_t(z) = z^3 + 2*t*z^2 + 3*t^2*z + 4*t^3 + 1,
    disc_z(q_t) = -200*t^6 - 140*t^3 - 27.

The self-intersection resultant, independently recomputed from the two
coordinate differences of `h(t)`, is

    2*(10*t^3+1)^2*(200*t^6+140*t^3+27).

The factor `10*t^3+1` is the diagonal immersion failure; the six simple roots
of the other factor give three paired non-diagonal self-intersections. The
factors are coprime, `f'''` is nonzero at the flex roots, and the two branch
tangents are `(-1,t)` and `(-1,s)`, so the claimed ordinary cusps and nodes
follow. No extra affine singularity is hidden in this calculation.

The normalization argument is valid: `t` is integral over the coordinate
ring because it satisfies the monic degree-four equation from `-f'(t)`, and
the function-field degree divides both 4 and 5, hence is one. On `a=0`, the
four simple critical points of `z^5+z^2` have four distinct critical values.
The connected degree-five polynomial cover has transposition-generated
transitive monodromy, hence its image contains `S5`; therefore `rho(G)=S5`.

The residual cubic is irreducible over `C(t)`: a polynomial root must be
linear, `lambda*t+delta`; the `t^3` and `t^2` coefficients force
`Q(lambda)=0` and `delta Q'(lambda)=0`, while the constant term then gives
the contradiction `1=0`. Its six simple discriminant roots give transposition
monodromy, and connectedness makes the residual image `S3`. Removing the
three flex parameters does not change that image because the residual cover
is unramified there.

Thus a sufficiently small normal tube has image

    S_{ {1,2} } x S_{ {3,4,5} }.

The quotient to the residual `S3` is supplied by transported loops in the
normalization; any possible pair swap is cancelled by a normal-circle turn
`(12)`, so the image contains the pure residual subgroup. Conversely root
separation keeps the distinguished pair setwise fixed. This validates the
direct-product claim and the availability of every residual rewhiskering.

At a cusp the local root image is `S3` on the triple-root labels; at a node it
is the product of the two commuting double-root transpositions. A connector
in the same tube sends the selected positive meridian to `(12)`. Independent
pure-residual rewhiskerings can therefore send every cusp third label to 3
and every node residual pair to `{3,4}`. All local images then lie in
`S_{1234}`, fix 5, and cannot generate the surjective `S5` action. This is a
valid counterexample to `(ALL)` only.

### 2. Checker and mutations

The frozen checker exits zero and prints all three expected PASS lines. An
independent in-memory mutation run made each of the following fail with an
assertion, as required:

* alter the displayed `q_t` constant;
* alter the peripheral order 12;
* alter the aligned subgroup order 24;
* alter the iterated `sigma_2^3` Artin word.

The checker therefore exercises the polynomial, peripheral, obstruction, and
Artin-word assertions rather than merely printing a receipt. It does not and
cannot certify tube geometry or polynomial realizability; the candidate says
this explicitly.

### 3. Ramification-tree warning

The braid calculation is correct under the stated Artin convention. With
`beta_1=sigma_1` and `beta_2=sigma_2^3 sigma_1 sigma_2^-3`, the strand graph is
the connected two-edge tree, while the coinvariant relations reduce to

    x1=x2,
    x1=sigma_2^3(x2),
    hence <a,b | aba=bab>.

The map `a -> (12), b -> (23)` supplies a nonabelian `S3` quotient. This
disproves the proposed tree-only clean-attachment inference at presentation
level. The packet correctly does not call it a polynomial curve or an
`(EXISTS)` counterexample; the cited Neumann--Norbury example is distinct.

### 4. Ordered clean-corridor theorem

Under the four stated geometric certificate clauses, the theorem is valid.
Van Kampen on `D_j` and `E_j` gives the amalgam over the one-puncture overlap;
the certificate's actual transported tangency relation is `alpha_j=beta_j`
in the global based group. Therefore the image of each enlarged disk group is
contained in the previous image. The final disk contains all `n` punctures,
and the monic fixed-polynomial fibre-surjection lemma from C267 supplies the
whole complement group. The argument is subgroup generation, not normal
generation, and it retains the specified connector frame.

The theorem is conditional exactly as stated: it does not produce the ordered
corridors for arbitrary polynomial normalizations.

### 5. C284 consumer distinction

For `k>=1` unibranch points and `N` nodes, C284's source-Euler identity gives
`sum n_unibranch=(k-1)d+1` and `n_node=2d-mu`. If all `N+k` sets were placed in
one common frame, the elementary union bound would only give

    1 - N*(mu-d)

for their common retained intersection. This can be nonpositive. Therefore an
`(ALL)` result, even if available with arbitrary node connectors, would not
discharge C284's unibranch-only `(BAD)` consumer. The packet keeps this scope
distinction correct.

## Exposition tightening (not blockers)

1. Say explicitly that `P` is chosen sufficiently small (with varying radius
   if needed) so root separation holds for every compact loop; an arbitrary
   large-radius tube need not preserve the pair.
2. Add one sentence giving `f'''(t)=60t^2 != 0` at the flex roots and the
   resulting cusp 2-jet/3-jet independence.
3. In the direct-product paragraph, state explicitly that a residual loop may
   induce `(12)` on the near-double pair and is multiplied by the fibre turn
   to obtain its pure `S3` action. The current text implies this correctly.

## Conditional suffix that survives

    displayed polynomial => (ALL) is false;
    tree-only ramification data do not certify clean corridors;
    actual ordered clean-corridor certificate => L=G;
    `(EXISTS)`, `(BAD)`, and a universal source-faithful producer remain open.

## Non-claims and reopening condition

No Keller-source realization, source-label preservation, universal corridor
producer, `(EXISTS)` counterexample, or unrestricted JC2 proof is supplied.
Reopen if a consumer drops the sufficiently-small common tube, replaces the
actual tangency relation by a permutation-tree edge, uses arbitrary connector
conjugations while claiming source-frame generation, or treats the node groups
as interchangeable with C284's unibranch groups.

No repository files were edited by this review; this report is scratch-only.
