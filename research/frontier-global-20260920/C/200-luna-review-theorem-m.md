# Independent proof audit — torsion/36 Theorem M

## VERDICT

**REPAIR.**  The interpolation assertion is correct (and is stronger than
the repaired pair-plus-triple line criterion).  The universal conclusion
`pi_1(Y_L)=Z` needs two arguments not written in Theorem M: the corrected
base-line/fibre-surjection lemma and `H_1(Y_L)=Z` from irreducible resultant
support.  The member-level consequence is not established for the stated
arbitrary jet conditions: Lemma L needs target-translation/shear directions,
an explicit exceptional locus, and an actual generic-direction/profile
argument.  Coprimality only supplies birationality.

## REVIEWED SCOPE

I froze and read, with `git show`, source HEAD
`d2a1f20c3f8511f538c3c4c9e21bf158384bd9dd`; the shared checkout also had
unrelated dirty/untracked files, which do not affect these immutable blobs.

| input | SHA-256 |
|---|---|
| `torsion/36-interpolation-theorem-any-configuration.md` | `f42aec65b2cbf9f894ba01841789c22fa7cb7ccb0d958f74331d9544cc22f6eb` |
| `torsion/34-exact-criterion-and-single-point-strata-theorem.md` | `64ae3b019aa4e65f56034c200d0d3391be6da4c6e06b927391742ae1cb048918` |
| `torsion/25-universal-space-surjection-and-scoped-a-prime.md` | `8cd837763507fc207d702c6ca85617cbd0cf89cc42277a19eda5df7beb607d56` |
| `torsion/26-generic-member-identification-for-linear-strata.md` | `9291be186ca50f04385eeb2949bfb47dc570f9f7ddc386c4204bb0dc4df7eb37` |
| C/119 universal-group review | `0a7c87c2655b1f074308e8ca36dcafaf1a84d1a6fdc64c541658703dad494f2a` |
| C/120 member-adapter review | `6a9306787918fd5cb1bfb6c84bbab8559933df137723c40738a1d5d92ae17d9d` |
| C/123 directional-member review | `3eaf42c4038bf71df9661e0b1a9cf1bf5e99ae4c54f8efca2dc063aa9a619345` |

The prior independent audit of note 34's line criterion is
`/home/ert/proj/jc2-scratch.WuqWEE/luna-review-line-slice-criterion.md`,
SHA-256 `07d7341739c1bee37abdf67acc1447646f01da3eca2ec0fe53cbd910026108b9`.

## FIRST BAD BRIDGE

The first literal imported assertion is “the exact criterion of note 34
holds.”  Note 34's triple-rank-only iff is false: triple determinants control
concurrence but not equal slopes.  The exact repair is to require, for every
root pair, a direction in `L_0` separating the two evaluations, in addition
to full evaluation rank on every triple.

This defect does **not** obstruct Theorem M's interpolation range.  The
construction below gives `ev(L_0)=C^r`, hence both repaired conditions.  The
first remaining load-bearing gap is the next sentence, “Lemma S and Hattori
give `pi_1(Y_L)=Z`”: those inputs give only a quotient of `Z^r`, hence
abelianity, unless the missing `H_1(Y_L)=Z` calculation is supplied.

## EVIDENCE — INTERPOLATION AND THE REPAIRED CRITERION

Let

    h(x)=prod_a (x-xi_a)^(K_a+1),       deg(h)=D,
    I=h*Poly_(<=s-1-D) subset L_0.

The inclusion is valid for every displayed homogeneous jet condition,
including cross-point equalities: all derivatives through `K_a` vanish at
each constrained point.  Choose `u_0` outside the finitely many values
`p(xi_a)` and the critical values of `p`.  If `xi_1,...,xi_r` are the
distinct roots of `p-u_0`, then `h(xi_j)!=0` and

    ev(I)=diag(h(xi_j))*ev(Poly_(<=s-1-D)).

When `s>=r+D`, `s-1-D>=r-1`; ordinary Vandermonde/Lagrange interpolation
therefore gives `ev(I)=C^r`, and hence `ev(L_0)=C^r`.  There is no off-by-one:
the degrees `0,...,r-1` occur after multiplication by `h`.

Consequently every pair is separated and every triple has rank three.  Pick
distinct slope values in `ev(L_0)=C^r`; since `ev(L)=C^r` as well, choose
intercepts outside the finitely many triple-concurrence hyperplanes.  The
resulting `r` affine lines are in Hattori general position.  This is the
direct repaired pair-plus-triple argument; it does not need `1` or `p` in
`L_0`.

## EVIDENCE — WHAT IS NEEDED FOR THE UNIVERSAL `Z`

Put `B=L x C_u` and

    f(q,u,v)=Res_x(p(x)-u,q(x)-v).

This is monic of degree `r` in `v`.  The general-position line above contains
a whole fibre over a point where the discriminant is nonzero, so the
corrected base-line/fibre lemma from C/119/C/125 applies: its hypotheses are
the reduced discriminant support, no whole base line in that support, and a
connected vertical divisor over each base component.  Monicity gives the
last two properties in this explicit affine base.  The Hattori slice gives

    Z^r ->> pi_1(Y_L),

so `pi_1(Y_L)` is abelian.

The missing cyclicity argument is elementary and should be written.  The
incidence variety

    J=L x A^1_x -> L x C_u x C_v,
    (q,x) |-> (q,p(x),q(x))

is irreducible.  Its map to the image is finite because `x` satisfies the
monic equation `p(x)-u=0`; its image is exactly the resultant support and is
an irreducible hypersurface.  The complement of an irreducible affine
hypersurface has `H_1=Z` (one meridian; multiplicities of the resultant
equation do not change the complement).  Thus abelianity plus this
calculation gives `pi_1(Y_L)=H_1(Y_L)=Z` (with the one-line `r=1` case
handled separately if it is allowed).

Theorem M currently supplies neither this incidence/H1 paragraph nor an
explicit replacement of the old Lemma S.  C/119 and C/125 certify the
repaired universal mechanism only in their scoped affine-incidence setting;
their member-level nonclaims must not be silently imported as a theorem for
Theorem M.

## FIRST MEMBER-LEVEL GAP: `1,p` AND THE EXCEPTIONAL LOCUS

Theorem M permits arbitrary homogeneous linear conditions on `q`-jets.  Such
conditions do **not** by themselves imply

    1 in L_0 and p in L_0.

For example an absolute condition `q(xi)=0` is homogeneous and excludes the
constant direction.  A condition `q'(xi)=0` excludes the shear direction
unless the corresponding `p'(xi)=0`; genuine singularity equations often
have the needed invariance, but the source does not state it.  Note 34 and
Lemma L use these directions to quotient by target translations and the
shear `q -> q+beta*p`.  Interpolation does not repair this missing
hypothesis: the ideal `I` need not contain either `1` or `p`.

Even after adding `1,p in L_0`, the consequence does not follow merely from
“exact singular configuration plus ordinary nodes.”  Lemma L compares the
plane member slice with the universal space only off a defined `Sigma`,
where the quotient-line discriminant has the generic number of distinct
simple singular-fibre values and no degree drop/escape.  Exact singularities
can have tied values for the fixed `u` projection, and the proof must show
that a permitted generic target direction separates them and preserves the
same profile in the whole stratum.  This requires local charts for every
prescribed nonordinary type, an infinity/no-escape count, and the reduced
discriminant degree argument.

C/120 explicitly leaves the nonordinary member adapter conditional; C/123's
PASS is only for ordinary coprime cusp cells and its repaired directional
lemma.  Neither is a proof of the arbitrary-jet/nonordinary assertion in
Theorem M.  Coprimality rules out non-birational parametrizations, but it
does not put a member off `Sigma` and does not identify its group with the
universal group.  On `Sigma`, the available fibre argument is at most a
surjection from the member group, so a larger/nonabelian member group is not
excluded.

## REPLACEMENT ARGUMENT / SUFFICIENT REPAIR

1. Replace note 34's triple-only criterion by pair separation plus triple
   rank.  The interpolation calculation above proves both conditions for
   every admissible `p`, points, and `s>=r+D`.
2. Add the explicit incidence-support/H1 paragraph and state the corrected
   base-line/fibre-surjection lemma (monic resultant, reduced support,
   non-bifurcation whole fibre).  This proves the universal theorem
   `pi_1(Y_L)=Z` for the actual affine open `Y_L`.
3. For the member claim, add as hypotheses that the jet stratum is invariant
   under `q -> q+c+beta*p` (`1,p in L_0`), and supply a stratum-specific
   generic-direction Lemma L: define the quotient and `Sigma`, prove no
   whole quotient line/degree drop/escape, and prove the given member has the
   generic distinct-fibre count.  Alternatively restrict the claim to
   members explicitly verified off this repaired `Sigma`.
4. Require the conditions to encode the stated exact local analytic types,
   not merely a possibly weaker list of homogeneous equations.  State that
   infinity conditions are excluded or separately controlled, as in Theorem
   M's setup.

## CONDITIONAL SUFFIX THAT SURVIVES

After repairs (1)--(2), the universal statement is valid for the literal
affine open `Y_L`, including arbitrary positions and cross-point homogeneous
conditions, in the interpolation range.  After repair (3) it transfers to
the verified off-`Sigma` member class.  The line-slice result itself is
independent of any member-group identification.

## CONSEQUENCE FOR `D > s-r`

The claimed necessary condition is justified only conditionally: for a
nonabelian member lying in a jet stratum satisfying (1)--(4), with its exact
profile and repaired member adapter, `D<=s-r` would force `pi_1=Z`; hence
that covered member must have `D>s-r`.

It cannot be promoted from this note to “every nonabelian irreducible curve.”
The stated source leaves out moving/nonlinear strata, infinity jet data,
missing `1,p` invariance, nonordinary generic-profile proofs, and members on
`Sigma`. Moreover `D` is attached to a chosen jet presentation and needs a
canonical/minimal convention before being called an intrinsic singularity
weight.  No universal necessary condition for the full irreducible sector
follows yet.

## UNNECESSARY DEPENDENCIES / NON-CLAIMS

No Sage check or formal-repository result is needed for the interpolation or
incidence-support repair.  This report does not certify Hattori beyond the
stated imported theorem, does not prove the arbitrary nonordinary Lemma L,
and does not promote any all-member or global classification claim.

## REOPENING CONDITION

Reopen for PASS only after the source contains the repaired pair-plus-triple
criterion, the universal fibre/H1 proof, and either (i) a proved generic
direction/off-`Sigma` adapter with `1,p in L_0` and exact local-profile/
infinity hypotheses, or (ii) an explicitly restricted member statement.
