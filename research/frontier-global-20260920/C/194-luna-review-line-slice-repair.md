# Independent audit of the repaired line-slice criterion

VERDICT: PASS (repair validated)

REVIEWED SCOPE:

- Frozen Luna report
  /home/ert/proj/jc2-scratch.WuqWEE/luna-review-line-slice-criterion.md,
  SHA-256 07d7341739c1bee37abdf67acc1447646f01da3eca2ec0fe53cbd910026108b9.
- Original note34, §1 only, at immutable commit
  cd858b3d584f66cc83e59565d902218cdc825f1b,
  research/unblock-round-20260920/torsion/34-exact-criterion-and-single-point-strata-theorem.md;
  the source blob SHA-256 is
  64ae3b019aa4e65f56034c200d0d3391be6da4c6e06b927391742ae1cb048918.
- I audit the explicit counterexample and the repaired pair-separation plus
  triple-rank criterion, including r=1,2 and simultaneous genericity.
  Theorem U and all later member/classification bridges are out of scope.

FIRST BAD BRIDGE (in the original note):

The implication

    triple evaluation rank = 3 for every triple
        => one direction m in L_0 has all pairwise distinct values

is false. Triple rank detects non-concurrence choices, but says nothing
about whether a slope difference functional vanishes identically.

EVIDENCE:

1. The proposed counterexample is exact. Take

       p(z)=z^3-z,  u_0=0,  q_*(z)=z^4,
       L_0=span_C{1,p,z(z+1)},  L=q_*+L_0.

   Here p is monic, p-u_0 is squarefree, L consists of monic quartics,
   and 1,p are in L_0. The roots are -1,0,1, and the evaluation vectors are

       ev(1)       =(1,1,1),
       ev(p)       =(0,0,0),
       ev(z(z+1)) =(0,0,2),
       ev(q_*)     =(1,0,1).

   Thus V=ev(L_0)=span{(1,1,1),(0,0,1)}, while ev(q_*) is outside V;
   hence span(ev(L))=C^3 for the sole triple. But every m in L_0 has
   m(-1)=m(0), so two slice slopes always coincide. This also directly
   shows that 1,p in L_0 cannot imply pair separation: both are constant
   on every fibre of p-u_0.

2. The exact repaired conditions are, for every root pair a != b,

       (P_ab)  delta_ab:L_0 -> C,
               delta_ab(m)=m(xi_a)-m(xi_b), is nonzero,

   equivalently ev_ab(L_0) is not contained in the diagonal, and, for every
   triple i<j<k,

       (T_ijk) span{(q(xi_i),q(xi_j),q(xi_k)):q in L}=C^3.

   Under the fixed-p hypotheses L=q_*+L_0, these conditions are necessary
   and sufficient for one (m,q_0) in L_0 x L whose slice has pairwise
   distinct slopes and no three concurrent. The triple list is empty for
   r<3.

3. Necessity is immediate. Distinct slopes force every delta_ab(m) != 0,
   so no delta functional can be identically zero on L_0. If three lines
   are nonconcurrent, with s=ev_ijk(m), t=ev_ijk(q_0), then

       det[(1,s_l,t_l)]_{l=i,j,k} != 0.

   Since ev(1), ev(m) are in ev(L_0) and ev(q_0) is in ev(L), the linear
   span of ev(L) contains three independent vectors; (T_ijk) follows.

4. For sufficiency on one triple, write

       V=ev_ijk(L_0),  t_*=ev_ijk(q_*),
       W=ev_ijk(L)=t_*+V,
       U=span(W)=V+C t_*.

   The constant direction gives e=(1,1,1) in V. Condition (T) is U=C^3,
   and it is equivalent to the determinant D(s,t)=det[e,s,t] being
   nonzero for some s in V,t in W: if dim V=3, take V=W=C^3; if dim V=2,
   then t_* is outside V, choose s in V outside C e, and D(s,t_*) != 0;
   dim V=1 cannot give U=C^3. Conversely any nonzero D supplies three
   independent vectors in U. Therefore the triple-concurrency locus D=0
   is a proper Zariski-closed subset of L_0 x L.

5. For each pair, the equal-slope locus

       {m:delta_ab(m)=0} x L

   is also proper Zariski closed by (P_ab). The product L_0 x L is an
   affine space and hence irreducible. There are finitely many pair and
   triple loci, so over the infinite field C their finite union cannot
   cover the product. Its nonempty Zariski-open complement gives one common
   (m,q_0) avoiding every bad pair and every bad triple simultaneously.
   This proves sufficiency without choosing different directions for
   different triples.

6. Edge cases are exact. For r=1, both requirements are vacuous and any
   m in L_0,q_0 in L gives a one-line arrangement. For r=2, there are no
   triples, and (P_12) supplies an m with distinct slopes; nonconcurrence
   of three lines is vacuous, so any q_0 in L works. The fixed-p setup has
   r>=1; no r=0 claim is needed.

REPLACEMENT ARGUMENT:

The pair-plus-triple criterion above is a complete repair over C. The
original triple-only criterion must remain blacklisted. In particular, the
nonabelian consequence is only: for every squarefree u_0, at least one pair
condition or one triple condition fails. It does not force a deficient
triple alone.

CONDITIONAL SUFFIX THAT SURVIVES:

Any later line-slice consumer that assumes the repaired certificate may
still invoke its separate Lemma S/Hattori/Lemma L inputs. The report's
warning that a rank-only test is insufficient is mathematically necessary.
No claim about Theorem U, generic members, or the complete classification is
made.

UNNECESSARY DEPENDENCIES:

No topological group computation, Hattori theorem, van Kampen argument, or
single-point jet theorem is needed for this repair; it is finite-dimensional
linear algebra plus the fact that a finite union of proper closed subsets
cannot cover an affine space over C.

NON-CLAIMS:

I do not audit the original note's §2 generic-member bridge, Theorem U, or
the assertion that particular strata satisfy pair separation. The explicit
polynomial counterexample is a counterexample to the rank-only criterion,
not a claim about membership in any particular geometric singularity
stratum.

REOPENING CONDITION:

The triple-only test can be restored for a restricted stratum only after a
separate proof that every relevant L_0 separates every root pair for every
squarefree fibre. Otherwise retain both (P) and (T).

No canonical repository or Git state was edited.
