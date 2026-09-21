# Independent hostile review — canonical parallel-slice rigidity

## Freeze

- research HEAD audited: `997aac4b435751bc03eb197dd362a5effc660a9c`
- note: `research/frontier-global-20260920/C/canonical-parallel-slice-rigidity-20260921.md`
  - git blob `53009b0cbf32a5a79da94e5458900adfbde2b914`
  - SHA-256 `e5830f11b4cf88a6c54d90763e8e7e145cd535b68a7fcfe48b8628ea5e2f2223`
- checker: `research/frontier-global-20260920/C/check_parallel_profile_20260921.py`
  - git blob `5c8715342360e97260fb46761693f8f7c28b1c60`
  - SHA-256 `bfb6a252c42114da97ab3cdd7696689fdc6d5883086998b1986eac7c7425ec0c`
- integration YAML blob `6ce7a0199ef9b277926bec5da0468420823ff644`
- reviewed member inputs:
  - C/265 SHA-256 `1ccdabd1e977ee59efee895ddeac75c9939eda718d99e879a1596d779c4ccc73`, blob `aaaa658e0d4921fbf2e5507903e952f853328b4c`
  - C/266 SHA-256 `41337852e8fa8fed1c18c0f53333e5b55d41bcbdbba2eb44895f9e4e1ab1d07b`, blob `052c973de0a0cec9ac0426693052e148cc43e9c2`
  - TEMPLATE-REPAIR/03 SHA-256 `6359066cb1c824fb5866e89fb56f0c841fd1e8eb14a4fad9d343ebd7440b7a84`, blob `5896e8aa0545d511a58a6443c58e1e22f4a40620`

## Verdict

**PASS WITH SCOPE.** No first bad mathematical bridge was found in the new
parallel-slice proof, including decomposable `p`. The theorem is valid only
for the literal canonical full conductor space, coprime fixed degrees
`2 <= r < s`, and the reviewed C/265--266 actual-member interface. It does
not cover noncoprime/special infinity, reducible complete supports, or the
rigid R1 case, and it is not a JC2 closure.

## Load-bearing audit

1. Coprimality gives every `q+tau*m` degree `s` and
   `[C(t):C(p,q+tau*m)] | gcd(r,s)=1`; hence the all-member birationality
   used in the constant-concurrence branch is valid. The projective infinity
   branch has fixed delta because the first two orders are `s-r,s` and their
   gcd is one.
2. C/265's fixed local-algebra profile is used only in a small analytic
   neighborhood. Marked nonnodes and persistent ordinary nodes already use
   the full finite delta budget, so any new finite triple point at a p-value
   outside the finite set of original nonnode p-values is impossible. This
   also handles points escaping in the target: the global delta budget leaves
   no room, not a compactness assertion.
3. On each irreducible ordered-triple root cover, a determinant-identically-
   zero nonparallel triple yields a rational concurrence parameter. A constant
   parameter violates all-member birationality; a nonconstant parameter has
   cofinite image and therefore gives arbitrarily small nonzero parameters
   with a new three-branch point outside the finite exceptional p-values.
   The finite cover then permits one common generic fibre with only ordinary
   double intersections, with parallel classes allowed.
4. For `m not in C[p]`, the field tower
   `C(p) subset C(p,m) subset C(t)` gives `r=h*k`. Generic fibre roots split
   into equal blocks of `k` parallel lines. Oka--Sakamoto applies to every
   union of classes because all cross-class intersections are distinct and
   finite; it gives the abstract product of free groups. The natural map to
   the factor complements is visibly surjective on the common vertical
   fibre. Hopficity makes it an isomorphism, so the actual marked class
   factors are normal and mutually commuting in one fibre frame.
5. The root-bound section/fibre-surjection lemma applies to the one-line
   universal incidence space. A large `u` loop at `tau=0` avoids the finite
   critical, q-collision, and m-collision sets and realizes the full r-cycle.
   Any invariant block system of a regular r-cycle is a coset system, so this
   cycle is transitive on the h intermediate-field blocks. The global section
   contracts the lifted loop in the full complement; normality absorbs the
   conjugators and identifies all factor images. Since h >= 2 and the images
   commute, the universal group is abelian. Irreducible incidence support
   gives `H1=Z`, hence the group is `Z`.
6. The line slice is a whole affine subspace slice containing a complete
   generic fibre, so the same monic fibre-surjection gives `pi1(Y_L)` as a
   quotient of `Z`; irreducible support rules out a finite cyclic quotient.
   C/265--266 then supplies the actual-member isomorphism. The CRT dimension
   inequality and the canonical shear-space dimension give the displayed
   delta floor.

## Mutation/spec audit

Commands:

```text
python3 research/frontier-global-20260920/C/check_parallel_profile_20260921.py
python3 -m py_compile research/frontier-global-20260920/C/check_parallel_profile_20260921.py
```

The checker passed 12/12 under Python 3.14.7. Independent in-memory mutation
replay exposed all six intended dropped-hypothesis controls:

- triple concurrence gives 1 point with 3 incident lines;
- `p=t^9,q=t^10,m=t^4` gives arbitrarily small nonzero concurrence;
- `p=t^3,q=t^6+t^4,m=t^4` has `q-m=p^2` at `tau=-1` when coprimality is
  dropped;
- omitting cross-factor commutation leaves a nonabelian `S3` factor;
- omitting fusion leaves the order-36 `S3 x S3` product;
- mutating the six-line intercept `31` back to `30` creates 10 rather than 12
  distinct pair intersections, including a triple.

These are finite controls only; they do not prove Oka--Sakamoto, the
root-bound fibre lemma, the C/265--266 adapter, or the source consequence.

## Minor repairs before promotion

1. Add one sentence proving that the full infinity r-cycle is transitive on
   the intermediate-field blocks: a block system invariant under a regular
   cyclic group is the coset system of a subgroup.
2. Clarify in the marked-product paragraph that the class-slice inclusion is
   the affine subspace `u=u0` in the universal base, not merely the vertical
   fibre `tau=0`; the fibre-surjection lemma needs that whole subspace slice.
3. Reconcile integration metadata: YAML `last_source_main` is
   `aa89ceff...`, while the note records refresh through `5cfdd4ba...` and the
   audit is at `997aac4b...`. This is provenance bookkeeping, not a mathematical
   defect.

## Surviving conditional suffix / non-claims

The result removes the need for projection monodromy classification in the
nonrigid canonical coprime irreducible branch. It does not prove that the
canonical space is nonrigid, does not kill canonical R1, and does not extend
to noncoprime/special infinity or reducible/intersecting supports. The Keller
source consequence is valid only after importing the separately reviewed
complete-divisor cyclic-complement consumer.

MODE / RESULT: REVIEW / PASS WITH SCOPE.
FIRST GAP: none in the audited theorem; promotion still requires the listed
minor wording/provenance repairs and coordinator review of dependency scope.
NEXT DISTINCT ACTION: preserve this packet as a scoped review and attack the
remaining canonical R1, special-infinity, and reducible/intersecting branches.
