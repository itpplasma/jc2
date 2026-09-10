# Concurrent-main integration

The mathematical input and local replay checkpoint for this packet was
086938e7b340d604db4fec182720806976794373. Before publication, main advanced
to e9f4238145efb5b2ed5ed929cde59378574c11b8, titled "Test restored interior
coefficients and consolidate cluster scans". This packet is rebased onto
that commit; all its files and job records are preserved unchanged.

The concurrent wave3 account reports a complementary test on the actual
two saved beta9 factors: adding xi*x*y^2 produces degree-four determinants,
and the undeformed preliminary minor no longer vanishes at xi=1. Those
results are the concurrent lane's work, not computations rerun here. They
make the same essential scope distinction: a deformed base point is not
necessarily a point of the full deformed tail solution scheme.

This packet contributes different written mathematics: an exact formula
for a blind factor of the old row template, original-support controls with
all six high slots nonzero, and all-coefficient low-remainder exclusion via
degree-adapted triangular rows. The quadratic five-row determinant is
(5/24)*rho^4 and its adjugate yields an explicit normalized-tail ideal
certificate. The general statement requires beta>ceil(q/p)*deg(R).

No cluster task was submitted, cancelled, modified, or counted by this
packet. Its 3410 exact rational checks were run locally twice with identical
output. Neither packet proves unrestricted JC2. Independent mathematical
review of this packet remains pending.
