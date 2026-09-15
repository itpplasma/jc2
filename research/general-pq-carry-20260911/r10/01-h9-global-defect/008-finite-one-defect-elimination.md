# Exact finite elimination to ONE global defect, with the assembly boundary

Status: AUTHOR PROOF, independent review pending. Universal H9 remains OPEN.
Decision: FOLLOW THROUGH; no generic-rank argument or unbounded jet truncation.
Main re-read: 2eee20e8262c66033c8242ba76061f175d71436d.
R9-02 remains 7faefa21ac7f823ac82b38911da2a33fc925cd85.
New sibling state inspected: R10-02 c176c8d870db018d5383649353a59bb5aec950bf,
including its exact full-source system and regular-centre exclusion;
R10-03 radial replacement read at 604fa5ca2634324abeee36179b1d14049e54ae65.
The new R10-07 full-source-incidence branch at a46d047e46bf99c6b438d131b218fe34a28954a6
had only its working packet when compared with main. This note supplies an
alternative defect-coordinate presentation, not a duplicate 197-coordinate
finite-family source solve.

## 1. Finite support bounds are proved, not inferred from stabilization

Fix a contact as in 002 and a radial exact polynomial-center adapter.
Let the transported source supports impose finite radial and angular bounds

    F=sum_(r=0)^NF f_r(z)*t^(mD-r), deg_z F<=KF,
    G=sum_(r=0)^NG g_r(z)*t^(nD-r), deg_z G<=KG,
    f_0=h, g_0=k,

with NF,NG>=0, KF>=mE, KG>=nE. Overestimates are allowed, provided every
actual transported source polynomial lies in the windows. They can be
computed by expanding each of the finitely many original monomials through
X=A0(t)+L0*z*t^R0,Y=C0*t^-H0. No root-specialization or rank assumption is
needed to overestimate the finite support. Extra zero rows remain variables
until the original inverse marks set them to zero.

Define

    N=max(n*NF,m*NG,NF+NG,S),
    KDelta=max(n*KF,m*KG),
    M=mnD, S=(m+n)D.

Then every binomial defect has only rows t^(M-r), 0<=r<=N, with angular
degree at most KDelta. The source has only rows t^(S-r-1), 0<=r<=N:
products of component rows have r=i+j<=NF+NG. The added S ensures that
the global residue mark of 006 is included even if it is vacuous because
the component windows have already ended.

Thus agreement through N, together with the PROVED component bounds, is
agreement of the entire polynomial identities. Without those bounds, the
same finite-prefix inference would be false.

## 2. Explicit elimination, valid on nonreduced coefficient rings

Over the contact coefficient algebra A of 002 introduce variables e_rj for
1<=r<=N, 0<=j<=KDelta and form

    Delta(e)=B*t^M+sum_(r=1)^N e_r(z)*t^(M-r),
    e_r(z)=sum_j e_rj*z^j.

This is a candidate for the SAME globally transported binomial defect,
not a collection of independent contact-local binomials. At present it
ranges over a finite ambient space; its actual global marks will be
imposed below. The prescribed complete radial source is C*t^(S-1).

Starting with h,k, perform 002 (12)--(14) successively for r=1,...,N.
At each step use the explicit power Bezout splitting and the canonical
T_r division. Record

    O_r=rem_r(s_r-Src_r(f0,g0)),

and construct f_r,g_r from its computed quotient. Each O_r has degree
less than LE. This construction is performed whether or not O_r vanishes;
its zero coefficients are equations of the resulting scheme.

Every constructed coefficient is a polynomial in the e variables and the
contact coefficients after localizing ONLY the unit scalars of 002. To
avoid a degree-dependent branch in symbolic code, use any recursively
proved polynomial degree overestimate and run (11) of 002 down from that
fixed degree, allowing a zero leading coefficient. All divisors are
lc(B) times strictly positive integers. Hence no free e coefficient is
inverted and no rank-drop stratum is omitted.

Add the following finite coefficient equations:

    O_r=0 for 1<=r<=N;
    f_r=0 for NF<r<=N, g_r=0 for NG<r<=N;
    every angular coefficient of f_r above KF and g_r above KG is zero.

Write F_rec,G_rec for the reconstructed bounded pair. They are explicit
polynomial functions of e, modulo these equations.

## 3. ALL original marks are imposed on the reconstructed pair

Let I_mark be the COMPLETE original source system other than the constant
Jacobian equation, including the chosen starting-corner label, support,
rectangle, upper and lower faces, source normalization, every coefficient
zero, complete inverse binomial image, deck characters, U1 endpoint
reconstruction and whole-G membership as appropriate. Any auxiliary
variables remain part of A with their full equations. One must not replace
this system by a more convenient necessary subset and still call the
result equivalent.

Impose I_mark on F_rec,G_rec through the exact inverse source map. This
is finite at the radial polynomial-center scope: substitute

    z=(x-A0(t))/(L0*t^R0)

in each bounded Laurent polynomial and retain every resulting coefficient.
Only exponents -H0*j with j>=0 are permitted in each polynomial x row;
recover the original source coefficients by their exact powers C0^j and
impose all their marks. There is a finite overestimated support after this
inverse as well. This is the elementary inverse underlying R10-02's split
image, and is independently described here so that no unreviewed rank
statement is required.

Also impose the known global defect endpoint relations on the SAME e,
not on an unrelated copy. In the notation of the R8 passport, retain both
strata beta=0 and beta!=0 of

    beta=tau_n^m-Lambda*tau_m^n.

The equality stratum means cancellation of the entire specified highest-y
face, not that every lower defect row vanishes. The nonzero stratum may
be localized only by adjoining its actual nonzero witness. No assumption
of an unprovided scalar chain from the upper source vertex to H6 is added.

Finally include the explicit global residue equation of 006, equivalently
at r=S

    B divides C*d_S+B'*R_old

for the actual radial charts. It is a proved consequence of full source
plus polynomial descent and is therefore redundant in the COMPLETE
system, but can be useful as an elimination equation. Calling it an
additional independent contradiction without checking its value would
be false.

## 4. Exact scheme equivalence and uniqueness of the complete pair

**Theorem 11 (finite one-defect presentation).** The finite coefficient
scheme of complete bounded marked pairs with the given contact and source
is isomorphic to the e-scheme defined in sections 2--3. The map from pairs
to e is their actual binomial G^m-Lambda*F^n; its inverse is the explicit
reconstruction above. In particular this binomial map is a closed immersion
into the finite ambient defect coefficient space. The assertion commutes
with arbitrary base change in the prescribed contact coefficient algebra.

Proof. Given an actual marked pair, its defect defines e in the indicated
finite window. At r=1, its two rows satisfy the exact linearized system;
002 Theorem 3 recovers them uniquely and gives O_1=0. Induction using the
previous actual rows does the same for every r<=N. Its stated radial and
angular bounds give all cap equations, and its exact source inverse gives
I_mark. The global residue equations hold by 006. Thus pair->e->pair is
the identity over ANY test coefficient algebra, including nonreduced ones.

Conversely take e satisfying the displayed equations. In the quotient
coefficient algebra, induction on r proves that the reconstructed pair
has defect Delta(e) and source C*t^(S-1) through N: at each row its
remainder O_r vanishes. The cap equations make both components finite
with the prescribed bounds. Section 1 proves that their defect and source
have no further possible rows, so the identities hold completely. The
inverse marking equations recover actual original polynomial components
with every stipulated original equation, not just local regularity. This
gives e->pair->e equal to the identity. Both constructions are polynomial
after the same prescribed unit localizations, proving the algebra/scheme
isomorphism and base-change assertion. QED.

This theorem is uniform in every finite support and actual radial adapter,
in m,n,D,E, in the number and multiplicity of incoming roots, and in every
coefficient stratum. It does NOT assert that the number N is bounded by
one absolute constant for all possible corners. Such a bound is unnecessary
for the symbolic all-parameter theorem just proved.

## 5. What this does and does not import from sibling work

R10-02 008-full-source-system.md at c176c8 records 1012 full source equations
in a 197-coordinate affine fibre for one symbolic quadratic contact family;
no finite-family emptiness is claimed there. We do not rerun that system
or report it as our result. Theorem 11 instead eliminates the pair rows
uniformly in favour of ONE global defect and a fixed-rank row obstruction.

R10-02's regular-centre theorem separately excludes charts with no positive
center powers, or marks forcing both terminal angular constants to vanish.
That theorem is not enough for the actual positive polynomial-center
sector and is not assumed to be universal. Our new global residue test
likewise excludes its explicitly stated nonzero-residue completions, not
every contact.

R10-03's radial replacement changes the actual continuation to repair the
angular/radial interface gap. It is an author proof awaiting independent
review; the new R10-08 reviewer branch was observed at
bbbca640c4306e66f0abcec7b7c0c5860f098f39, but its verdict is not imported here.
Theorem 11 itself assumes an actual radial chart and does not require a
boundary-termination theorem to prove its algebraic statement.

## 6. Exact downstream sufficient proposition and conditional composition

Define GD-EMPTY to be the following still-unproved universal assertion:

    For every actually entered marked radial H9 contact allowed by the
    valid boundary continuation, the COMPLETE finite e-scheme of Theorem
    11, localized at the original kappa, is empty.

This includes ALL original marks. Showing one selected O_r or the marked
residue is nonzero for every such candidate would suffice; showing a
nonzero value on one test defect or on an open generic subset would not.
An alternative exact certificate is 1 in its defining ideal after adjoining
v*kappa-1. Neither certificate has been supplied universally by this lane.

**Conditional composition.** Assume the radial boundary theorem in precisely
its actual-complete-H6/U1 scope, and GD-EMPTY. If a complete marked U_tr
solution with kappa!=0 existed, the boundary theorem would produce a finite
radial entered contact on the SAME pair. Its binomial would define a point
of the complete e-scheme by Theorem 11, contradicting GD-EMPTY. Hence no
such complete marked U_tr solution exists. This is stronger than supplying
an adapted alternative for every such point: UniversalCollapse holds on
that domain vacuously. Composed with the reviewed/quoted front end in
`docs/jc2-assembly.md`, it excludes a B-attaining counterexample and proves
unrestricted JC2. Alternatively an H9 alternative plus the assembly's
separate H10 consumer may be used. The stronger direct exclusion here
would bypass H10, but only AFTER GD-EMPTY is actually proved. QED.

This paragraph is a proved conditional implication, NOT a proof of its
GD-EMPTY premise, nor a promotion of the boundary repair. It states
exactly why the requested endgame would suffice and exactly where the
current branch still stops mathematically.

## NEXT ACTION

Use the one-defect coefficient presentation to search for a universal
nonzero remainder/global marked moment, or a symbolic support/cap certificate
covering all entered contacts. Preserve zero strata and both beta cases.
The fixed-defect exclusion of 004 and the global nonzero-residue exclusion
of 006 are valid controls for this search, not proofs of GD-EMPTY.
