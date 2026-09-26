# R4 f=2 smallest configuration: budget forces a two-component split at mu=11

**Claim.** At the exact minimum mu=11 permitted by Theorem C3 for an actual
index-three (e=3, f=2) missing prime, the reviewed boundary-budget identity
forces the complete nonproper divisor C to be REDUCIBLE, with the C3
component contributing exactly 8 (m=2 minimal case) and a second, distinct
ramified component contributing exactly 2. No smaller or irreducible mu=11
split is compatible with the reviewed budget. No actual polynomial source
realizing this split is constructed here.
**Evidence status:** OPEN (structural/arithmetic checkpoint only; not a
theorem, not an exclusion, not a realization).
**Base commit:** beb26c00e0b1911935051a48c3199b0c7bcf2c78 (main).
**Cell:** R4 f=2 (FA/08, frontier-index row "R4"; results-registry l.340-341,357-359).
**Mechanism:** re-application of Theorem C3's own budget accounting
(`docs/cubic-ramification-and-residue-cover-bound.md` sec. 6-7) at the
sharp value mu=11, combined with Theorem R's explicit irreducibility
hypothesis and its w8r3 cable-end extension.
**Depends-on:** C_20260923_INDEX_THREE_RESIDUE_COVER_BOUND (IPWS,
`docs/audits/cubic-ramification-luna-20260923.md`); Theorem R
(`research/connector-20260923/y-normalizer-constraints/central_fibre_residue.md`,
IPWS `.../review-opus/review.md`); w8r3 cable-end witness
(`research/coord-20260922/w8r3-r6a-cable-end-residue-one/proof.md`,
AUTHOR-PROOF/ECS, END-ONLY); C_20260923_R4_RESIDUE_COLLAPSE_CONTROL
(`research/autonomous-20260923/r4-residue-degree-max/`, IPWS).
**Controls tried:** C*xC (vacuous, mu=1); Danielewski A^2->Y_(l+1) (target
not A^2, Theorem R/Lemma J premises do not start); fold cusp W=(z^3+wz,w)
(e=2 not e=3, does not instantiate); Briancon (no mate, no rho); the 3D
control (no componentwise A^1 boundary polynomial R-H count, sec. "Scope
and limits" of the audit says this explicitly); RK maps (source not A^2).
**First gap:** no actual (or even finite-map-control-style) source
realizing the forced reducible split at mu=11 has been built or excluded.

## 1. Why mu=11 pins an exact split (re-derivation of the reviewed argument)

Theorem C3 (IPWS, PASS WITH SCOPE) gives, for the minimal case m=2 of the
e=3,f=2 component E: contribution 4m=8 exactly (sec. 6, "the contribution
of a single f=2 component is at least eight"), with equality at m=2 and no
other singular branch on the same image curve D (beta(q)=0 for q!=q0).
The global boundary-budget identity is
```
mu - 1 = sum_j e_j f_j + sum_z r_z ,        r_z = ell_j(z) - e_j k_j(z) >= 0.
```
At mu=11, the right side must equal exactly 10. The E-component alone
supplies exactly 8 (not less: sec. 7's sharp finite model shows 4m is
attained, and sec. 6 shows it is the *minimum* over all f=2 realisations
of the same image curve). The audit's own elimination of mu=9,10 (line
187 of the source doc) proceeds by showing that IF the total leftover
budget is <=1, the branch locus C is forced to a SOLE component, and IB
(no-injective-sole-branch) then forces >=12 sheets at a self-intersection,
contradicting mu<=10. At mu=11 the leftover is exactly 2, which is now
enough room for "a second distinct branch curve", whose own minimal
ramified contribution is stated in the same line to be at least 2 (e.g.
e=2, f=1, zero correction: a single boundary prime with X smooth along it
and no marked point, contributing exactly e*f=2). So:

* mu=11 is achievable in the budget **only** by C = D u D', D carrying the
  reviewed e=3,f=2 prime at its sharp minimum (m=2), and D' carrying a
  second, distinct, minimally ramified prime with contribution exactly 2
  and no further defect anywhere else on the boundary.
* Any other split (e.g. all the slack absorbed on D by a second singular
  branch of the SAME curve, sec. 6.1's `beta(q)` term) needs
  `2*sum_{q!=q0} beta(q) = 2`, i.e. one extra branch of the intrinsic type
  with first exponent `2m0-2` and beta=1 -- but beta in {0, 2m-2, 2m-3}
  per sec. 6 is >=2 for the `2m+1` branch (m>=2) and the `2m-2` branch
  needs m=... 2m-3=1 => m=2, giving beta=1, which is not of the forms 0 or
  listed even/odd cases cleanly; this second in-curve option is not ruled
  in or out here and is left as an alternative smallest configuration.
  Both options keep C's *complete* image reduced divisor irreducible only
  if D itself is allowed two singular branches over distinct points, which
  IB's own mu=9,10 argument already shows is compatible with budget (it is
  exactly what removes the sole-component contradiction) -- so this
  in-curve option does NOT actually require C reducible. **This weakens
  the reducibility claim above**: mu=11 requires either (a) C reducible
  with a second minimally-ramified component, or (b) C irreducible with D
  itself carrying a second singular branch of contribution exactly 2. Both
  remain open; this proof does not decide between them.

## 2. End type against Theorem R and its cable-end extension

Theorem R's hypothesis is explicit: "Assume the COMPLETE reduced nonproper
set C is irreducible, with a finite birational polynomial parametrization
of coprime degrees." Option (a) above (C reducible) falls **outside**
Theorem R's premise by hypothesis, not by a failure inside its argument --
it simply does not apply. Option (b) (C irreducible, two singular branches
on one component, presumably at a non-coprime or special end since a
coprime T(r,s) end has a single Puiseux pair at infinity per Theorem R's
own end-input) also may fall outside Theorem R's stated "coprime degrees"
premise if the two branches force a non-coprime or reducible-at-infinity
parametrization.

For the reducible option (a), the closest applicable machinery is w8r3's
Lemma J/J' (cable-end extension), which is stated "for irreducible C of
any end type" (w8r3 sec. 3, citing C/31 identity (1) for irreducible C).
It therefore also does not literally apply to reducible C without a
reducible-C version of identity (1) (frontier-index's R7/SP_k track
handles multi-component C, but via different product/shared-end theorems,
not Lemma J). So the "fails at cable ends because the knot group has no
centre" test named in the task is w8r3's own finding (Lemma J' bounds only
`<rho(h)> cap <rho(h')> = 1`, and the exhibited A_8 witness W has
`rho(h')` non-central and `f=2, e=3` with mu=8 sheets) -- consistent in
kind with what is wanted here, but at the WRONG mu (8, not 11) and
END-ONLY (w8r3 sec. 5 explicitly: "not shown to factor through
pi_1(A^2\C) for any actual curve").

## 3. Consistency / exclusion check on the only extant concrete witness

w8r3's witness W is the sole concrete (e,f)=(3,2) group-theoretic
configuration on file. Its permutation degree is mu=8 (orbits {1,5} size 2
retained, {2,3,4,6,7,8} size 6 missing, e=3,f=2 on the missing orbit). If
W ever were shown to factor through pi_1(A^2\C) of an actual Keller
source, that source would have mu=8, which **contradicts** the reviewed
C3 bound mu>=11 for any actual index-three f=2 component. This is a
genuine, checkable incompatibility: **W cannot be the monodromy of an
actual R4 f=2 source**, independent of the open realizability question in
w8r3 itself. (This does not retire W as a group-theoretic witness -- it
was never claimed to be a source -- it only forecloses reusing W's exact
mu=8 amalgam as the "smallest configuration" asked for here.)

## 4. Checkpoint verdict

Not built: no polynomial (or even non-Keller finite-map control, in the
style of `research/autonomous-20260923/r4-residue-degree-max/`) achieving
mu=11 with the forced split has been constructed in this session.
Not excluded: no named test in scope rules out mu=11 itself; C3 permits
it, and Theorem R/Lemma J are inapplicable by hypothesis to the reducible
case rather than refuting it.
**First gap:** either (i) build an actual finite-map control at mu=11 with
D u D' (contributions 8+2) and check whether it is Keller-admissible or
etale on an A^2 complement (as the mu=12/13 control in
r4-residue-degree-max was checked and failed the etale-locus test), or
(ii) decide whether w8r3's amalgam construction can be re-run at a
DIFFERENT cable-end index j producing mu=11 with a non-central rho(h'),
which would give a genuine END-ONLY witness at the correct mu (next
concrete, timeout-120 task: re-run w8r3's transitive-action search at
target degree 11 instead of 8, filtering for e=3,f=2 orbits, e.g. via
GAP transitive-group libraries).

No status change to any graph node. No file outside this directory was
written.

## Continuation (coordinator-resumed)

Base beb26c00; inputs frozen as cited above; new files `cusp_line_B.sage` (sha256 8fc50e55...) and `cusp_line_B.log`.

**R1. Budget pin at mu=11, section 1 corrected (AUTHOR-PROOF, unreviewed; arithmetic on C3 (IPWS) + (B1) + IB).**
Section 1's option (b) is impossible. By the C3 table, beta(q)=2m-2 needs m>=2 (beta>=2) and beta(q)=2m-3 needs
multiplicity m>=3 (beta>=3), so beta in {0} u [2,inf) and each counts twice: E costs 4m0+2*sum beta in {8} u [12,inf).
With mu-1=10 (B1): m0=2 (a (2,3) cusp at q0), beta=0 at every q!=q0, and a second e=3 component over D would add
>=4 by (6.1). Leftover 2. If every ramified component lies over D, IB forces q1!=q2 in D^nu with one image v, and the
fibre over v has length >=6+6=12>11. So a ramified E' over D'!=D exists; e'f'+sum b'<=2 forces (e',f')=(2,1), b'=0,
and nothing else: no unramified missing curve, no other component. Hence at mu=11 the boundary is exactly
E (3,2) over D plus E' (2,1) over D', C=D u D' is REDUCIBLE, and the ramified part is exactly D u D'. Original
claim (a) stands; the mu=11 R4 f=2 cell lies in R7, not R6.

**R2. Shape of D and D' (AUTHOR-PROOF; Palka/Lin-Zaidenberg Thm A QUOTED-CHECKED as used in IB).** Two branches of D
at one point cost >=12>11, so D^nu->D is injective, D is contractible with one (2,3) cusp, and after a target
automorphism (Keller-invariant) D={x^2=y^3}. D' has only smooth branches (b'=0, ZC) and may self-cross (cost 4).
At a mutual point the fibre costs 6+2b' (or 8+2 at the cusp), so at most two D' branches meet a smooth D point.

**R3. Monodromy (AUTHOR-PROOF, elementary).** The D'-meridian is a transposition (one 2-cycle). The orbits of its
normal closure N_2 in the transitive G are blocks, and 11 is prime, so N_2=S_11=G. N_1, which contains a 3^2 1^5
element, contains A_11. So [rho(N_1),rho(N_2)]!=1: Lemma G's hypothesis FAILS on the actual group. This is not a
contradiction; any exclusion must come through a transport (SP/SE), not from the actual group.

**R4. Separated ends: EXCLUDED (consumer of Theorem SP, IPWS; the premise check is R1).** SP needs exactly two
ramified components, any singularities, any normal Y and any missing curves. Since SP applies after any target
automorphism, the residual is the Aut-invariant condition I_aff(D,D') < min over phi of deg(phiD)*deg(phiD').
(Bezout: separated ends means all intersection is affine.)

**R5. Shared ends: OPEN in general.** Theorem SE (IPWS as a conditional theorem) applies once (A), (B) and one affine
mutual point are verified for the pair ({x^2=y^3}, D'). (B) is reviewed only for (2,3)/(2,5); this pair has not
been proved in general.
- Instance (EXACT-COMPUTATION-SCOPED + AUTHOR-PROOF): D' a line through [1:0:0], i.e. y=c, c!=0. Every translate is
  y=c', c'!=0, so (A) holds: 2 affine points, contact 1 at q for every c'. For (B), the y-projection is a locally
  trivial fibration over C-{0,c} whose loop around c has trivial braid, so the D'-meridian commutes with the fibre
  group; filling the fibre y=0 keeps this, and G=B_3 x Z. Sage ZVK (cusp_line_B.log) shows the literal cross relators
  [x2,x1], [x0,x2], with x2 the line meridian, for c=1,2 and a second projection (same engine; the fibration argument
  is the oracle). So SE excludes this instance, including c=0 (the contact at q is 1 for every c; (B) is generic in w).
- No-go, Theorem R: its premise "complete C irreducible" fails by R1. D itself has the coprime (2,3) end, so the
  f=2 prime sits on a COPRIME-end component. R cannot move it to a special or cabled end at mu=11; this is not a
  contradiction.
- No-go, Theorem K: it needs B to be the only ramified component and the missing primes to have residue one. Both fail.
- Open subcase: I_aff(D,D')=0, i.e. D' disjoint from the cusp cubic. SE and Lemma G need an affine mutual point, so
  neither starts.
- Next decisive test: prove (B) for {x^2=y^3} u D' with D' a smooth-branched A^1-curve through [1:0:0]. First the
  coordinate-fibre family y=p(x), then the leading-form classes of Lemma I (unreviewed in general); equal leading
  form (3k,2k) is the R7(ii) equal-kappa stratum.

**R6. mu>=11 is NOT uniform (AUTHOR-PROOF arithmetic).** At mu=12 a collision costs 6+6=12<=mu, so a sole ramified
D is budget-admissible, with leftover 3 (for example unramified missing curves over D, or E' with b'=1). Irreducible
C is then possible. It is excluded by Theorem R only at coprime ends, so it goes to R6 (special end). The reducible-C
and sole-ramified-D option is covered by neither R nor K (K needs residue one). What holds uniformly for every mu>=11
is that exactly two ramified components with separated ends (SP) and k>=3 with pairwise distinct ends (SP_k, bb5
review) are excluded. Shared ends and the sole-ramified-curve cases stay OPEN.

**Status.** mu=11: reducible split forced (R1); separated ends excluded; shared ends OPEN except the horizontal-line
instance. mu>=12: OPEN. No graph or status change.
