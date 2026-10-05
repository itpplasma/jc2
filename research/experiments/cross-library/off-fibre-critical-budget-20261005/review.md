# Independent audit of the finite off-fibre critical budget

2026-10-05. Fresh independent Codex reviewer; candidate unchanged and no
authoritative mathematical state promoted.

VERDICT: **PASS**

REVIEWED SCOPE: the frozen construction over `C`, its actual full smooth finite
normalization, complete retained-etale centre and clean cusp contacts, every
finite nonzero missing branch and its total plane conductor, the entire finite
critical scheme with multiplicities, and the resulting refutation of

    D_fin <= (s-2)*(mu-1)+M_off

under the stated polynomial RNS hypotheses without the Keller or minimum-source
premise. This positive verdict does not establish or refute the Keller estimate.

FIRST BAD BRIDGE: none in the refutation. The displayed proposed producer is
the failed implication; its right-hand side is four below the actual defect.

## Frozen evidence and independent method

Read base: `e67aeef48bde8d3c359a44572355a68515beaf49`.
Ordered concatenated binary new-file patch SHA-256:

`5c16c1de8b909dcebf99664c43a23232ed5fd30145f587b7418bd49eae2529fa`.

I independently recomputed all three candidate-file hashes and this patch
digest. All six source receipts match both current bytes and `git show` at the
exact base. The initial `freeze.json` SHA-256 is
`5380b1638f3ece35472aaa6fd20c28162db801588b0546b35c89332593d3556e`.
The mathematical argument below does not use the author's checker as a proof.
Separate bounded local scripts over `Q` reconstructed the exceptional-contact
gcds, critical quotient, and unit tests. No remote computation was used.

The nearest reviewed conductor failure does not settle this corrected bound:
its marked Jacobian poles and omitted off-fibre critical contribution must be
distinguished. The first source adapter checked here was whether the claimed
two-chart surface really supplies the full normalization and complete boundary.
No passage to a local Laurent carrier replaces the original whole plane.

## Whole source and full finite normalization

Use `A` for the polynomial `U=x+(y^3-1)*x^7`, put `f=y^3-1`, and write
`R0=C[y,A]`, `R=C[P,Q]`, `P=A^2`, `Q=A^3+y`. The surface in `P1` over `R0`
has equation `f*xi^7+xi*upsilon^6-A*upsilon^7=0`.
Its `upsilon=1` chart is exactly `Spec C[x,y]`; its `xi=1` chart is

    f(y)=A*u^7-u^6,       u=1/x.

These are both charts of the specified closed surface. The latter is smooth:
for `u!=0` its derivative in `A` is a unit, and for `u=0` its derivative in
`y` is `3*zeta^2!=0`, where `zeta^3=1`. The first chart is the smooth plane.
Every boundary point is in the closure of the plane chart; hence the surface
is an integral smooth surface, with fraction field `C(x,y)`.

The projection is projective. Over every residue field its homogeneous
degree-seven equation is nonzero because the `xi*upsilon^6` coefficient is
one, so every fibre is finite. This is exactly the proper-with-finite-fibres
hypothesis of [Stacks Lemma 37.44.1](https://stacks.math.columbia.edu/tag/02LS),
whose full statement and proof I checked. Thus the surface is finite and
affine over `R0`. Calling its ring `N`, normality and integrality over `R0`
show that `N` is the full integral closure in `C(x,y)`.

The hypersurface sequence on this relative `P1` gives
`0 -> R0 -> N -> R0^6 -> 0`: `H^0(O(-7))=H^1(O)=0`, and
`H^1(O(-7))=R0^6`, with the six usual Laurent Cech classes. The sequence
splits as modules because its quotient is free. Thus `N` is free of rank
seven. Independently, `f*x^7+x-A` is irreducible over `C(y,A)`, being primitive
and linear in `A` over `C(y)[x]`, so the field degree is seven.

The identity `R0=R[A]/(A^2-P)`, with `y=Q-A^3`, makes `R0` free of rank two
over `R`. Hence the same normal ring `N` is finite free of rank fourteen
over `R`, and is its full integral closure. In particular `mu=14`; the
restriction to the actual plane is quasi-finite. Direct expansion gives the
literal RNS rectangles `(14,6)` and `(21,9)`, with corner coefficients one,
so `(r,s,u,v,beta)=(2,3,7,3,1)`. Minimum-source status is not used.

The entire finite-normalizer complement is exactly the three disjoint lines
`M_zeta={u=0,y=zeta}`, each with unrestricted coordinate `A`. There is no
additional finite boundary component or deleted part of the original plane.

## Centre, all finite marks, and clean support

Above `(P,Q)=(1,3)` the intermediate values are `(A,y)=(1,2),(-1,4)`.
Their degree-seven source equations have distinct nonzero roots. Indeed a
multiple root would force `x=7*A/6` and
`f=-6^6/(7^7*A^6)`, whereas these two values of `f` are `7,63`. None is
missing, and both the old map and the degree-two target change are etale.
Thus all fourteen centre sheets are retained and etale.

Put `H(A,y)=(A^3+y-3)^2-(A^2-1)^3`. On `M_zeta`, its equation is the quartic
`h_zeta=3*A^4+2*(zeta-3)*A^3-3*A^2+(zeta-3)^2+1`. My exact resultant is

    Res_A(H,H_A)=-1296*(y-4)^3*(y-2)^3*(y^2-6*y+10).

It is coprime to `f`. The resultants with `A`, `A^2-1`, and `A^3+y-3` are
also coprime to `f`. Therefore each missing line has precisely four simple
contacts, all with finite nonzero cusp parameter
`z=(A^3+zeta-3)/(A^2-1)`. At each mark `H_A!=0`, so the curve on the
normalizer is smooth and transverse to that boundary line.

Completeness follows from the full normalization: at a curve valuation where
`P,Q` are finite, every element integral over `R` has nonnegative valuation.
The place extends to `Spec N`; a missing place must therefore land on one of
the three complete lines above. Their twelve smooth contacts exhaust `B_fin`.

The complete finite branch support is `P=0`, the three missing cusps, and the
image of `C={1+7*x^6*f=0}`. This follows from the differential on both source
charts: near the second chart's boundary its determinant is, up to a unit,
`A*u^5*(7*A*u-6)`. There is no other component of the finite branch support.
The missing cusps' singular points have `A=0` and miss `H=0`.

For distinct missing images, their intersections satisfy
`Q=-zeta/2`, `4*P^3+3*zeta^2=0`, `zeta^3=1`. Independently the ideal obtained
by adjoining `(Q-3)^2-(P-1)^3` is the unit ideal. A missing mark can meet
the retained image only through its target partner `(-A,y+2*A^3)`, requiring

    K=7^7*A^6*((y+2*A^3)^3-1)+6^6=0.

I obtained `gcd(f,Res_A(H,K))=1`. The critical-curve checks below exclude
both tangencies and self-crossings of the retained image on the target cusp.
`P=0` has no finite intersection with the retained image because `A!=0`
on `C`; its intersections with missing images were already excluded.

## Complete source infinity and total marked conductors

The expansion `T=3*A^4+2*A^3*(y-3)+(y-3)^2-3*A^2+1` has degree forty and
unique top term `3*x^28*y^12`. At `[1:0:0]`, in `u=1/x,V=y/x`, the
homogenized equation restricts to `3*V^12`. At a mark `(zeta,A_i)`, the
chart equation and `H_A!=0` give

    V_i(u)=zeta*u-u^7/f'(zeta)+A_i*u^8/f'(zeta)+O(u^13).

All twelve are smooth graphs with infinity-line order one. Within each
four-branch group their pairwise intersection orders are eight; between
different groups they are one. The local Weierstrass degree is twelve, so
these are all branches at this projective point, including all global factors.
For smooth graphs, the conductor on branch `i` is generated by
`product_(j!=i)(V_i-V_j)`: the other principal branch ideals intersect in
their product in `C[[u,V]]`. Thus the TOTAL conductor on every mark is

    c_i=3*8+8*1=32,       sum c_i=384,       D_fin=12*(37-32)=60.

To check the rest of source infinity explicitly, normalize `H=0` using
`t=A+z`, where `z^2=A^2-1`. Then

    A=(t+t^(-1))/2,       y=3-3*t/4-t^(-3)/4.

The original source is obtained from `f(y)*x^7+x=A`. At `t=0`, the Newton
edge has `ord_t(x)=8/7`; its coprime numerator and denominator yield one
place with orders `(x,y)=(8,-21)`. At `t=infinity` the corresponding orders
are `(2,-7)`, again one place. Both land at `[0:1:0]`, with orders of local
coordinates `(x/y,1/y)` equal to `(29,21)` and `(9,7)`. Their infinity-line
orders are twenty-one and seven. At finite nonzero `t`, the only possible
source poles are the already counted roots of `f(y)`. Hence all source
infinity places have been included; `12+21+7=40`. The two unmarked places
are at a different projective point and add no contact to a marked conductor.

The volume identity supplies an independent local calculation:

    dx wedge dy = -u^5/f'(y) * du wedge dA.

On the pulled-back cusp, the chart partial derivative in `A` is a unit at
each mark. Thus the affine residue `dx/T_y` has order five, agreeing with
`(d-3)*ell-c=37-32`. Also `J(P,Q)=2*A*(1+7*x^6*f)` becomes
`2*A*(7*A*u-6)`: it has order zero at every mark. Since `y-zeta` has order
six and `y` is a local coordinate of `H=0` there, the missing ramification
index is six. Consequently `R_fin=12*(6-1)=60` independently as well.

## Entire finite critical scheme and multiplicities

Off `C`, the old map `(x,y)->(A,y)` is etale. Its cusp-gradient equations
are `H_y=2*(A^3+y-3)` and, after imposing `H_y=0`,
`H_A=-6*A*(A^2-1)^2`. Thus all critical points off `C` are either the
fourteen centre cusps or `A=0,y=3`. The latter equation is
`x*(1+26*x^6)=0`, with seven distinct roots. The old map is etale at each
(`1+7*x^6*f` equals one or minus six). The Hessian of `H` at `(0,3)` has
determinant minus twelve, so all seven are simple critical points, with
critical value one. The centre cusps have local critical length two each.

On `C`, `x,f` are units, `C_x=-6/x!=0`, and `A=q*x`, `q=6/7!=0`.
Thus `y` is a local coordinate, and `C` is disjoint from `A=0`. Put

    phi=3*q^4*x^4+2*q^3*x^3*(y-3)+(y-3)^2-3*q^2*x^2+1,
    G=6*f*phi_y-x*f'*phi_x.

Differentiating `C` gives `x'=-x*f'/(6*f)`, so
`dphi/dy=G/(6*f)=T_y|_C`, while `T_x=H_A*C`.
At a critical point on `C`, `H_A` cannot vanish: otherwise `H_y=0` too,
forcing `A=0` or a centre point, both already excluded from `C`.
Accordingly the local gradient ideal is exactly `(C,G)`, up to units.
This directly identifies its scheme length, without merely counting support.

My independently computed rational lexicographic Groebner basis of `(C,G)`
has leading monomials `x,y^36`. Its monic last polynomial is squarefree and
coprime to `f`; its SHA-256 as a SymPy expanded expression is
`b112cf2071b82937bfe62b0d5f2cd4ba7d78fc8294784a06141a8bdfcf85416e`.
The raw `Res_x(C,G)` has degree thirty-six and agrees with it after making
both monic. Reducing `phi`, `det d(C,G)/d(x,y)`, and `H_A(q*x,y)` modulo
the basis gives polynomials coprime to that last polynomial. Therefore
the quotient has length thirty-six, is reduced, and every point is off
`T=0`, with nonzero normal fold coefficient. Each source critical point
on `C` has multiplicity one.

The same exact elimination gives `Res_x(C,phi)` of degree twenty-four,
squarefree, and coprime to `Res_x(C,G)`. All twenty-four zero-fibre contacts
are therefore transverse. The retained image can self-intersect only if
`3*y^2+6*y*(q*x)^3+4*(q*x)^6=0`, since its other target partner has
intermediate coordinates `(-A,y+2*A^3)`. Its resultant with `C` is coprime
to `Res_x(C,phi)`, excluding these intersections on the chosen cusp.

A separate divisor argument confirms the critical count. The smooth curve
`x^6*(y^3-1)=-1/7` is irreducible: a simple valuation of `f` gives degree
six for its Kummer extension. Its smooth completion has one puncture over
each cube root of one, with `ord(x)=-1`, `ord(y-zeta)=6`, and three over
`y=infinity`, with `ord(x)=1`, `ord(y)=-2`. These exhaust its punctures.
At each of the first three, the unique leading pole term of `phi` is
`3*q^4*x^4`; at each of the last three it is `y^2`. Hence `phi` has pole
order four and `dphi` order minus five at all six. The orders of `dy` are
five and minus three respectively. Thus `dphi/dy` has pole orders ten
at the first three and two at the last three. It has no affine pole because
`dy` never vanishes there. Its principal divisor has exactly
`3*10+3*2=36` finite zeros, counted with multiplicity, independently of
the quotient computation.

This exhausts the gradient scheme: off `C` all possibilities were solved,
and on `C` the local ideal and complete quotient were counted. All affine
zero-fibre singularities are exactly the fourteen ordinary centre cusps,
so `T` is reduced. The total critical length is `14*2+7+36=71`; saturation
by `T` removes precisely the centre contribution. Therefore `M_off=43`.

## Verdict, surviving suffix, and limits

The independently reconstructed numbers give

    D_fin=60 > (3-2)*(14-1)+43=56.

REPLACEMENT ARGUMENT: none required. No omitted finite critical multiplicity,
unmarked branch at the marked infinity point, or missing-normalizer component
can repair this four-unit violation of the coefficient-one producer.

CONDITIONAL SUFFIX THAT SURVIVES: for an actual Keller source, the invertible
constant Jacobian matrix gives the exact affine gradient ideal
`((P-a)^(s-1),(Q-b)^(r-1))`; all finite critical points lie on the zero fibre,
so `M_off=0`. The residue identity with `ord J=0` identifies `D_fin=R_fin`.
If the upper estimate were proved using the full Keller hypothesis at the
same clean centre and complete marks as the reviewed lower bound, it would
still contradict `R_fin>=(s-1)*(mu-1)` when `mu>1`. That missing upper
estimate is not supplied by the affine critical identity or by this packet.

UNNECESSARY DEPENDENCIES: a minimum-source premise, global factorization,
global genus or polar formulas, and a new representation of the derivative
module are not needed. The puncture count and quotient independently check
one another; quotient squarefreeness also makes the determinant unit test
redundant for the thirty-six local lengths.

NON-CLAIMS: no Keller counterexample, minimum-source construction, universal
Keller upper bound, JC2 result, historical-priority claim, or theorem promotion.
The source Jacobian is nonconstant and has retained zero divisors even though
it has order zero at every mark. The two unmarked infinity branches are not
finite critical points and were not placed into `M_off`.

REOPENING CONDITION: an independently derived estimate that accounts for
the omitted infinity contribution, or a substantive additional use of the
constant-Jacobian source hypothesis. A larger guessed coefficient alone is
not an established replacement theorem.

Final integrity check: the three candidate files, six source files, and
`freeze.json` remained byte-for-byte unchanged. This review alone was written;
no candidate edit, staging, commit, push, or shared-state change was made.
