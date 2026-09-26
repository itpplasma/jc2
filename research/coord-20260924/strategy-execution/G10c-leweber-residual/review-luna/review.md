# Independent proof audit of G10c

**Verdict: REPAIR.** The local valuation calculations and the Le–Weber reading are sound at the stated scope. The advertised full-normalizer ledger, however, omits a necessary identification: the displayed common strong divisor D, on the same source model, maps dominantly to an affine target curve because P and Q are both regular and nonconstant on D. It therefore represents an actual missing-prime divisor of the finite normalizer, rather than a third kind of boundary divisor separate from both target-polar components and missing primes. Reclassifying D as a missing prime and adjusting the remaining missing-prime entries repairs the formal scalar ledger; it does not produce a global source map or alter the scoped no-go conclusion.

## Reviewed scope

I reviewed the frozen G10c claim that the Le–Weber coefficient/restriction conditions, the conditional G10b profile, and G08's displayed full-fibre and source-degree scalar identities alone do not yield an incompatibility. I do not review G10b as a new result, and make no claim of source admission, global gluing, or a JC2 exclusion. The frozen G08 and G10b reviews are relevant prior evidence, not promotions beyond their scopes.

## Reconstructed restrictions

At E, use a generic normal coordinate s and parameter t. From
`P=p0(t)+O(s)` with p0 nonconstant and `Q=s^(-q)h(s,t)`, `h(0,t) != 0`, one has
`dP wedge dQ = -q p0'(t)h(0,t)s^(-q-1) ds wedge dt + terms of order at least -q`.
The leading coefficient is nonzero in the function field of E. Hence `k_E=-q-1`. The reviewed G10 identity gives
`v_E(P_y)=q-alpha`, `v_E(P_x)=q-beta`, so their minimum is `q-max(alpha,beta)=delta`. Under the conditional G10b hypotheses, `delta>0`; the reviewed `xy` floor gives `q<=alpha+beta`, hence `delta<=min(alpha,beta)`. Thus `q>=max(alpha,beta)+1>=2` and `k_E<=-3`. The unramified map from E=P1 to P1 is degree one in characteristic zero. Its generic P-fibre contribution to the Q-pole degree is `q*d_P(E)=q`, and the full-fibre identity gives `mu>=q`.

At D, P and Q are regular at its generic point, so their differentials are regular and `k_D>=0`. In the supplied coordinates,
`x=s^(-1), y=s^3t` gives `dx wedge dy=-s ds wedge dt`, while
`d(t^2+s^2) wedge d(t^2+s^2-t/2)=-s ds wedge dt`; the coefficient is indeed `k_D=1`. The restrictions have degree two, and P and Q each have a critical point on D. This is exactly a strong common dicritical of the type the cited Le–Weber Main Theorem leaves open.

The E branch recurrence table is arithmetically correct: smooth blowup adds one to k; crossing blowup adds the two parent coefficients plus one. Starting from -3, the stated sequence gives -2,-4,-6,-5. The displayed E chart has coordinate pole orders (3,3), and its differential order is -5. These are branchwise local controls only.

## Primary source and closest controls

I checked the locally pinned Le–Weber paper, printed pp. 376–380. Its pp. 378–379 Main Theorem excludes a strongly non-equisingular P-dicritical that is not Q-dicritical, and excludes a strong one when either restriction degree is one. The p. 380 corollary concerns a strong P-dicritical with negative canonical coefficient, or with positive coefficient and P-restriction degree one. It does not apply to the one-vertex noncritical E, and at D its hypotheses fail because D is common and both degrees are two. This is the literal theorem scope; G10b's conditional source profile is not the paper's theorem.

The identity-automorphism/full-normalizer calibration in reviewed G08 is the closest bookkeeping control: its target-polar section is not an actual missing prime, and its missing-prime set is empty. It confirms that target-polar divisors and missing primes must be tracked separately in the sums. It does not license omitting an affine-valued boundary divisor that is itself a missing prime. G08's formulas place actual missing-prime contributions in the source-coordinate pole-degree sum and use the e-only Euler budget; no e_i f_i factor is used.

## First bad bridge and ledger repair

The candidate says D is “in neither target-polar set,” which is right, but then its proposed ledger places D outside the actual-missing-prime list as well. On the supplied D branch, P|D and Q|D are nonconstant and both functions are regular. The induced map D -> A^2 has one-dimensional image, so its divisorial valuation has center a curve in the finite normalizer. Thus D is a missing-prime divisor for the normalization of C[P,Q] in C(x,y). On its smooth generic locus the stated differential order k_D=1 also agrees with the generic normal index e_D=2 (the reviewed `k=e-1` relation). In a global ledger D must be counted once as a missing prime, with its actual `m,f,n_P,n_Q,e` data; it cannot be silently omitted or separately counted again as another Z_i.

This defect is repairable at the level of the claimed scalar no-go. A formally compatible corrected ledger is:

| Entry | Choice |
|---|---|
| H_P | E: q=4, d_P=1, m=3, u=-1 |
| H_Q | E': p=4, d_Q=1, m=3, u=-1 |
| actual missing prime D | e=2, f=1, m=1, n_P=n_Q=2, zero local Euler excess |
| one other actual missing prime Z | e=1, f=1, m=1, n_P=n_Q=1, zero local Euler excess |
| normalizer degree | mu=1+2+1=4 |
| source-coordinate degrees | deg_z P=deg_z Q=3+3=6 |

The polar sums are 4 on each side. The signed source-degree sums are `mu + u*d = 4-1=3` on the polar parts, plus missing-prime contribution `2+1=3`, giving degree six for each coordinate. The Euler budget is `1+e_D+e_Z=4`. D is counted once, as an actual missing prime, and is not inserted into H_P or H_Q. This is only a numerical compatibility ledger: it does not assert that the independent E, E', D, and Z local branches glue to one normalizer or one polynomial pair.

The candidate's original three-Z ledger, with D stipulated separate from them, does not describe its displayed common source model and is not a verified full-normalizer ledger. The corrected formal ledger shows that this omission does not create a scalar contradiction; it repairs the intended no-go witness while preserving the strict distinction between target-polar and actual missing-prime terms.

## Replacement argument and conditional suffix

After the reclassification above, the scalar identities remain mutually compatible: the polar degree `mu=4` is carried by E and E'; the signed deficit `u=-1` on each contributes three rather than four units to the source-coordinate degree; the missing-prime terms supply the remaining three units, including D exactly once; and the Euler sum also gives degree four. Le–Weber permits the negative coefficient on the nonstrong E and the positive coefficient on common strong D of degrees two. Therefore these cited restrictions alone still do not yield an incompatibility.

The valid suffix is the E and D valuation/coefficient analysis, the literal Le–Weber scope, and the conditional conclusion that no contradiction follows from those restrictions plus a corrected formal G08 scalar ledger. No local branch construction is a global realization theorem.

## Other requested audit fields

- **Unnecessary dependencies:** None of the G09 proof details are needed beyond G10b's conditional profile; no new G09 claim is established. G08 is needed for the scalar identities and bookkeeping distinction.
- **Non-claims:** No actual polynomial Keller counterexample, no globally glued compactification, no admission of the G10b profile, and no JC2 consequence.
- **Reopening condition:** Reopen if a source-global theorem couples the Q-pole contribution on E to the common strong missing prime D (or otherwise rules out the corrected scalar ledger), or if a globally realized model or a defect in the conditional G10b profile is established.
