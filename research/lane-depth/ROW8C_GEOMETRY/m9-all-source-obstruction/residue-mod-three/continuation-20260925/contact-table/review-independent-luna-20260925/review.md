# Independent audit: retained m=9 contact table continuation

25 September 2026. **PASS WITH SCOPE.** Audited the frozen candidate
`continuation-20260925/contact-table/result.md` at SHA-256
`b9855f3d012a65a246abc8b2dce1c74cf7cfa2ce8b527fdabe12ef4005765083`.
Its base is `fa05a2d86e2c48285ea1786edc3142394d5947f4`. The working checkout
has advanced beyond that base; all 19 listed input blobs match their frozen
hashes when read from the pinned base commit. The candidate digest matches.

## Audit findings

1. **Complete rootwise identities and totals.** For each actual prime (B),
   the stated identity
   \[
   S_{i,B,b}=m_i(\alpha)e_b,\qquad \sum_{b\mapsto\alpha}e_b=\delta_B
   \]
   yields the root total (m_i(\alpha)\delta_B). The contact definition
   retains all divisor components with multiplicity, including exceptional
   terms. The root patterns ((2,1,1)) and ((1,1,1,1)) therefore give
   (4\delta_B) for each (i) on each individual prime. The double root
   correctly contributes contacts (2e_{0,j}), with total (2\delta_B);
   it is not collapsed to a simple-root row.

2. **Marked entries and residues.** The (e=3) rows are conditional on
   (B=B_i), and equation (4) records the reviewed complete local contact
   (S=3\cdot1+0=3) at the specified point. The other points in that fiber
   remain in the residual partition. Equation (5) leaves
   \(\delta_{B_i}\bmod3\) equal to the unspecified residual-index sum
   modulo three. It supplies no value for that residue and no pointwise
   divisibility conclusion when the residual sum is zero.

3. **Retained branch support.** The reviewed theorem applies to actual
   retained (B_i): at any normalization point whose center is in (X),
   the map is unramified. Thus finite-target ramification, including the
   marked (e=3) point, can occur only at points centered in (Y\setminus X).
   This conclusion uses the retained branch-support theorem and does not
   classify the boundary points or their contacts.

4. **Separate RH ledgers.** For missing primes the cited boundary theorem
   gives rational completion and total ramification (2\delta_B-2), with
   infinity included. For retained primes the valid formula is
   (2g_{B_i}-2+2\delta_{B_i}); genus and remaining ramification are
   unknown. A marked index-three point spends two units, and two distinct
   marked points on one map spend four. No missing-prime boundary estimate
   is transferred to retained primes.

5. **First gap and scope.** The first unresolved source adapter is the
   classification, for each retained (B_i), of branches over the seven
   distinct finite roots and infinity, with centers, indices, complete
   divisor terms, and the coupling to the actual source. The candidate
   correctly leaves (B_0=B_1), degree residues, numerical tables, the
   m=9 exclusion, and JC2 open. It makes no source-realization claim.

## Wording boundary

The sentence “all ramification of a retained (q_B) ... is centered in
\(Y\setminus X\)” should be read as referring to points over the affine
target whose normalization branches have centers in (Y). The cited
branch-support theorem is explicitly a finite-target statement; points
added over target infinity in the projective completion do not have centers
in (Y) under this setup. The candidate later states the conclusion as
“all finite ramification ... centered outside (X),” which is the supported
scope. This is a wording qualification, not a defect in the finite-root
claims or RH ledgers.

**First invalid mathematical bridge:** none within the stated finite-target
scope.

**Non-claims:** This audit proves no actual source realization, no residue
degree modulo three, no global contact table, no m=9 exclusion, and no JC2
implication.
