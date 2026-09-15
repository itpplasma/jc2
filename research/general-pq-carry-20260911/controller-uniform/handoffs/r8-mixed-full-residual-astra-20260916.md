# R8-3 handoff: delayed full-residual rows

AUTHOR PROOF, not independently reviewed. Scope: c=0, b!=0, reconstructed
scalar GGV data, both leading roots and both m strata, with explicit
handling of the zero quadratic jet on the H1/S1 profile.

Primary file: ../../r8-mixed-full-residual-astra-20260916.md
Checker: ../../r8-mixed-full-residual-astra-20260916-check.py

New result: all-order formal origin lifting plus CRT gives, for every
d>=11 and 3<=delta<=d-8, saturated polynomial reconstructions with one
simple contact, one simple-A location, and many regular locations.
Their generic first nonzero square-residual row is delta+3 when m=0,
and delta+2 when m!=0 with a2!=0. All lower rows vanish. That first row
is affine in the CRT parameter with nonzero slope and has one zero.
Increasing delta realizes this cancellation off the degeneration locus.

The m!=0, a2=0 branch on this profile is excluded by rows 4 and 5:
it would force 27d^2-322d+243=0, impossible for integer d. No such
zero-jet exclusion is asserted for arbitrary other contact profiles.

Degree-48 warning: E6=60sqrt(15)*q3-1008 vanishes at
q3=28sqrt(15)/25. Therefore the old q3=0 control cannot support a
universal nowhere-zero claim for row 6. Arbitrarily long finite origin
windows can pass at larger d, even with contact denominator degree 3.

Combining the reviewed degree bounds with the controller's supplied
C_d certificates through d=8 also excludes h=1, s<=2 for m=0, and
h=1, s<=1 for m!=0, for every degree and arbitrary regular multiplicities.
The finite-degree certificates are explicit inputs, not rerun here.

The complete residual remains nonzero on these families: the reviewed
support bounds already exclude h=s=1 at their degrees. This is not a
counterexample to B16 or an arbitrary-profile exclusion. R8-3's target
is still unproved. Global-connection and finite-colength work was not
duplicated. No branch or commit was created: exposed actions are read-only.
