# R8-3 handoff: delayed full-residual rows

AUTHOR PROOF, not independently reviewed. Scope: c=0, b!=0, reconstructed
scalar GGV data, both leading roots and both m strata, with explicit
handling of the zero quadratic jet on the H1/S1 profile.

Delivery branch: worker/r8-mixed-full-residual-astra-20260916.
Reconciled base: 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc (main).
Checker checkpoint: 6575da00cba30a5395af6903213322965b3be6ba.
Proof/provenance checkpoint: f47dc5e89f844cfe068a2d491c619a99032145cc.
These are remote GitHub connector commits, not local-only work.

Primary file: ../../r8-mixed-full-residual-astra-20260916.md
Checker: ../../r8-mixed-full-residual-astra-20260916-check.py

All-order formal origin lifting plus CRT gives, for every d>=11 and
3<=delta<=d-8, saturated polynomial reconstructions with one simple
contact, one simple-A location, and many regular locations. Their generic
first nonzero square-residual row is delta+3 when m=0, and delta+2 when
m!=0 with a2!=0. All lower rows vanish. That first row is affine in the
CRT parameter with nonzero slope and has one zero. Increasing delta
realizes this cancellation off the degeneration locus.

The m!=0, a2=0 branch on this profile is excluded by rows 4 and 5:
it would force 27d^2-322d+243=0, impossible for integer d. No such
zero-jet exclusion is asserted for arbitrary other contact profiles.

Degree-48 warning: E6=60sqrt(15)*q3-1008 vanishes at
q3=28sqrt(15)/25. Therefore the old q3=0 control cannot support a
universal nowhere-zero claim for row 6. Arbitrarily long finite origin
windows can pass at larger d, even with contact denominator degree 3.

Combining the reviewed degree bounds with the controller's supplied
C_d certificates through d=8 also excludes h=1, s<=2 for m=0, and
h=1, s<=1 for m!=0, for every d>=4 and arbitrary regular multiplicities.
The finite-degree certificates are explicit inputs, not rerun here.

Coordination: the parallel R8-3 branch
worker/r8-mixed-full-residual-gpt-6-astra-pro-20260916, inspected at
3bae8588530f85372b3f9bea9745d6c7160c89a3, contains overlapping
first-mismatch and delayed-CRT results. Cite its note alongside this
one; this is overlap, not independent refereeing. Section 2 here supplies
the explicit H1/S1 zero-jet exclusion. That worker branch was not changed.
The R7 global-connection handoff on main was read; its rational-descent
and square-class results are not reproved or promoted here. The active
finite-colength lane was not changed.

Verification: the delivered checker gave 53 PASS, 0 FAIL in 8.479 s.
After reporting/guard improvements: 53 PASS, 0 FAIL in 8.546 s, with all
53 checks individually reported and a 55-second cap. No prediction
changed or failed. No Groebner basis, cluster run, repository-wide gate,
independent review, or status promotion is claimed.

Frozen file digests (SHA-256):
- note: 457f4d0c772097a135e880a1c4fc5241df89e509ba5a83499be78dfdde74d685
- checker: cb7fb0d034d7dc3e595f66b5cd251a20bf60d75af5f7b38b46e816d51342c420

The complete residual remains nonzero on these families: the reviewed
support bounds already exclude h=s=1 at their degrees. This is not a
counterexample to B16 or an arbitrary-profile exclusion. R8-3 remains
OPEN at the incompatibility of ALL residual rows for unbounded h or s.
The controller retains independent review, graph/gate registration and
integration. No write to main or max was made by this delivery.
