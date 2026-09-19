# R30 notes 30--32 — independent Luna Max review

19 September 2026. **PASS after scoped repairs; generic g5 remains OPEN.**

## Frozen inputs and repairs

The frozen main was
d01b2f35c19513cf2e22a159ff4bfe836484c56c. The reviewed note/checker digests
after the scoped repairs are:

    60c071fb7d7f3f83a23fbf6b731bc7f03ac37fdcc47c35eb8fc5f9e5c6374260  30-q3-two-two-one-one-g5-legal-survivor-control.md
    282075cf7626f6727c3bc14f079360113062dbc2b885bd104cb1b30ae2ad3615  31-fiber-labeled-polar-delta-programme.md
    ea69675484987212f84b5b27272bce8534738a02824faaf2eb5df34e5b1bf36d  32-q3-two-two-one-one-g5-projection.md
    dcd247dbf631e5095ec54530196076a96cb8d9a092824f8f7c0cc49ba766a6c2  check_q3_two_two_one_one_g5_legal_survivor.py
    4a4c33e86e779441a31142ea3ae3f009edc254f92187799642e411b84b401856  check_q3_two-two-one-one_g5_projection.py

I made two scoped repairs:

1. The projection checker now explicitly asserts
   gcd(H,a)=gcd(H,a+1)=1, matching note 32's stated exact gcd claim.
2. Note 31's strategy item now correctly says K0=K1 for the case where both
   high-contact singularities lie on one fiber; its following item explicitly
   handles K0!=K1. This was a prose-label defect, not a closure claim.

## Replay and witness consistency

The legal-survivor checker passes note 30's absolute-position slice

    a=0, S=0, T=-2*p^2*(p+1)^2*(p+2),
    9*p^3+13*p^2-9*p-1=0,

with both g5 equations zero, both g6 coefficients nonzero, distinct critical
fiber values, and contacts exactly 6+6. The projection checker independently
passes the note-32 slice

    a=0, S=2, P=p, T=2*p^2*(p-1)^3,
    9*p^3-32*p^2+40*p-12=0,

with Q_(a+1)=0, Q_a proportional to the displayed cubic, legal leakage/root
factors, and both g6 residues coprime to that cubic. These are distinct
legal witnesses on different S slices, not inconsistent descriptions of one
point. Both retain absolute a=0 in the literal packet; neither is a
translation of the other.

The projection replay also returns the exact resultant/subresultant
fingerprints and leaves all three projection probes OPEN:

    a=0 slice: [1, 4, -1, []]  OPEN
    a=-1 slice: [1, 4, -1, []] OPEN
    U=0 projection: [1, 4, -1, []] OPEN

The repaired checker additionally confirms gcd(H,a*(a+1))=1. No non-unit
msolve output is interpreted as a survivor classification or exclusion.

## Audit and scope

Note 30's packet is literal and position-honest; its algebraic extension
adjoins b with the stated b^2, and its exact Hensel replay verifies
stationarity, Euler coefficients, legal factors, g6 nonvanishing, and
critical-value separation. Its 6+6 contacts correctly explain why a legal
g5-only point is not a 24-unit-budget survivor.

Note 32 regenerates the same note-24 residuals before taking the T-resultant,
retains a and a+1 as projection slices, keeps P, R, S-1, the simple-root
discriminant, and leakage factors explicit, and retains the U=0 exceptional
route. The witness and g6 replay are characteristic-zero exact checks, not
generic closure. Note 31 is correctly labeled OPEN strategy synthesis; its
fiber-labelled delta targets and native-jet programme are proposals, not
theorems.

**PASS**, with the above scoped checker/prose repairs. The evidence supports
only that the generic simultaneous-g5 locus is nonempty and that the
displayed witnesses fail the full 24-unit budget at g6. It does not close
generic S != 1, classify H=0 or U=0, prove a generic g6 exclusion, or imply
anything for other partitions or unrestricted JC2.
