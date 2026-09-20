# Independent review: positive-essential and SC4 transfer interfaces

20 September 2026. **PASS WITH SCOPE.** This is a fresh Luna Max proof audit
of the positive-essential/Y5 interfaces. It is not a JC2 proof, an SC4
closure, or a source-uniform trace theorem. No PLAN, proof-graph, ledger, or
frozen-registry file was edited.

## Frozen packet

The review started at main
8cd043d16fd36d5f44071b292bcc6deb8c36f0c9. The principal inputs and hashes
were:

    07-astra-multiboundary-positive-control.md
      87765dfc52d7519a3d66578cbeac4e98bad0214108b8aa968a92c4169c895d28
    nonmonic-odd-pole-family-and-explicit-moment-functional.md
      416ea39e3ac663fe06aa4e485c94e54b1677086e45c1493d2854f59046aa4194
    check_nonmonic_valuation_algebra.py
      de737ca4af0b49e62e3f95379eb3929a632db56d418830d6f7e73e63034b6145
    07-all-branch-weighted-periods-and-blind-endpoint.md
      19027c98ca5b5f1a3b15076cdb133cb497bdf158e0d080e524bc4c6e910996db
    check_all_branch_periods.py
      26d9859a25cea9351f84574063e104bffcf19cb841de61724bde8876af2730cd
    157-sc4-source-labelled-transfer.md
      6cfd5c774009855362610aa1442d2f15d47ed433b7daa45e549b7ba881346134
    check_sc4_source_labelled_transfer.py
      a2202b2460bce3da007cb0491b8d7624854ce09818ea45e976c39aec6b1e6cc4
    sc4-source-labelled-transfer.json
      72fdbad0f2b51331442c0f8c921407c22508f37a3580c58f7a4b7c8a0cdb5d7a
    158-sc4-source-labelled-transfer-review.md
      9790c60f6386ad59ece52e810f8612a10df70efcc1ffbb216ee3e32dea8b909e

## Exact replays

The supplied controls were rerun at the frozen checkout:

    PYTHONDONTWRITEBYTECODE=1 python3 \
      frontier-essential-jets-20260920/check_nonmonic_valuation_algebra.py
    PASS; exact_relations=7; h=1,...,6 parameter checks

    PYTHONDONTWRITEBYTECODE=1 python3 \
      frontier-essential-jets-20260920/check_all_branch_periods.py
    PASS_SCOPED_EXACT_IDENTITIES_ONLY 60 checks

    PYTHONDONTWRITEBYTECODE=1 python3 \
      frontier-survivor-gluing-20260919/157-sc4-source-labelled-transfer/\
      check_sc4_source_labelled_transfer.py
    PASS_EXACT_CONDITIONAL_SOURCE_LABELLED_ADAPTER_SCREEN

    PYTHONDONTWRITEBYTECODE=1 python3 \
      frontier-survivor-gluing-20260919/149-sc4-source-transfer-screen/\
      check_sc4_source_transfer_controls.py
    PASS_EXACT_SC4_TRANSFER_CONTROLS

I also independently checked the polynomial Jacobian factor and the three
displayed chart identities for the degree-12 positive-essential control. For
the nonmonic family, direct exact substitutions at
(n,r)=(3,1),(5,1),(5,3),(7,3) and nonzero c,d reproduced the stated orders
v(H)=2r, v(K)=h, and the exceptional period formula for the first allowed k.
These extra checks were ephemeral and did not alter a receipt.

## 1. Positive-essential three-divisor control

The displayed pair

    P=x^3y-x,    Q=y^4P-y

has the asserted elementary identities. The tower equations

    P y^4-y-Q=0,    yx^3-x-P=0

give the stated generic degree 4*3=12, subject to the written
irreducibility argument. Direct differentiation gives

    J(P,Q)=(1-3x^2y)(1-4y^3P),

so this is deliberately a non-Keller control: J(0,0)=1, but J is not
constant.

The charts E_A,E_B,E_C reproduce the target coordinates modulo the displayed
implicit equations. At the node their local target lengths are respectively
2,3,6, and the affine source point contributes length one; this is
consistent with field degree twelve. The boundary Jacobian values -2,-3,6
are also obtained by direct substitution. The identity that one source
polynomial 2xy cancels the finite polar principal parts is valid at the
displayed charts. The rational nonexactness calculation on y^3P=1 is a
legitimate conditional obstruction: the Kummer equation x^5=a^3(a-1)
leads to

    b'-(1/5)(3/a+1/(a-1))b=1,

and the pole/degree argument rules out b in C(a).

The conclusion is therefore a useful countercontrol: simultaneous
polynomial membership and finite-boundary polar cancellation do not imply
a Keller pair, nor do they imply whole-fiber exactness. The note itself
correctly records that it has not shown the Keller specialization
contraction.

First bad bridge for this lane:

    arbitrary nonproper polynomial Keller source with the full endpoint record
      -> some missing divisor has surjective specialization
         rho_{0,E}(C[P,Q]) = C.

The displayed control cannot test that implication because it fails the
constant-Jacobian premise. Completeness of the three missing divisors also
depends on the stated finite-normalizer/open-factorization input; it is not
an independent source theorem.

## 2. Odd nonmonic source-algebra family

For odd n>=r>=1, c,d nonzero, and h>=1, the note works in the single
original source ring B=C[x,y] under

    x=z^(-2),    y=c z^(-n)+d z^r+z^(n+2r+h)w.

The normal relations
H=y^2-c^2 x^n-2cd x^((n-r)/2) and K=x^rH-d^2 give the claimed standard
monomials. Oddness makes the leading z-valuation distinguish the y-parity;
the free w-powers then prevent cancellation between different K-powers.
Subject to these explicit hypotheses, the termwise description of
A_v={F:v(F)>=0} and the finite-generator argument are sound.

The period calculation is also correct at this scope. For a normal monomial
x^i y H^l K^k, the upper endpoint contributes only when
i=r(l+1)-1; the standard-monomial restriction leaves precisely l=0,i=r-1,
giving

    Lambda(x^(r-1)yK^k)=(-1)^k d^(2k+2)/(k+1).

The lower endpoint contributes no x^(-1) term. The Keller-specific consumer

    J(P,Q)=kappa, P,Q in A_v
      -> Lambda(P^a Q^b)=0

follows from the polynomial exact form and is correctly kept separate from
non-Keller controls. This is a family-level theorem about one explicitly
constructed valuation algebra; the finite checker exercises only the
n=3,r=1,c=d=1 specialization and h=1,...,6, while the all-odd claim rests
on the written proof.

First bad bridge for this lane:

    membership in this A_v, or vanishing of all target moments Lambda(P^aQ^b)
      -> no polynomial Keller pair / source-uniform exclusion.

No such implication is proved. The functional is linear rather than an
ideal, and no argument shows that every actual minimal Keller source has
this odd nonmonic form. The note correctly leaves both issues open.

## 3. All-branch weighted-period interface

The signed-face Theorem A/B in the companion note is stronger than a mere
finite control, but only under explicit weighted-face hypotheses. The residue
identity is valid for an actual Keller pair, and the critical-value argument
gives a genuine restricted obstruction when d divides (b-a), with the
stated nonmonomial face assumptions. The semigroup-gap warning is important:
the note does not replace a missing nonnegative multiplier by a Bezout
expression with negative exponents.

The 60-check replay validates the listed factorization, selected periods,
coherent finite-depth identities, and arithmetic witness/gap examples. It
does not prove Newton-Puiseux branch coverage or the all-parameter theorem.
Thus this lane contains a restricted source-uniform face theorem, not a
source-uniform transfer from arbitrary Keller maps.

## 4. SC4 source-labelled transfer adapter

The conditional pushforward statement is correct. If all complete
source-labelled closed lifts C_j -> tau, their positive degrees, the
full-source extension of the target class, and the independent nonbounding
certificate are supplied, then

    F_* sum_j [C_j] = (sum_j m_j)[tau],
    integral_(sum C_j) F^*eta = (sum_j m_j) integral_tau eta != 0.

The A2 contradiction is then immediate from H_2(A2;C)=0. The replayed
controls correctly separate complement transfer from a full-source
obstruction: the triangular Keller map and finite-sheet map transfer
complement data only; the localized map fails the proper closed-tube gate;
the abstract positive contract is not a realized Keller source.

First bad bridge for SC4:

    arbitrary Keller source
      -> proper closed tube + complete source-labelled lifts
         + extended full-source class + nonbounding certificate.

The current SC-3 target periods and SG07 source cohomology are not identified
for the same actual source. Therefore the adapter is conditional only.

## Overall verdict

**PASS WITH SCOPE.** The packet establishes:

1. a restricted signed-face obstruction for the explicitly stated weighted
   hypotheses;
2. a family-uniform odd nonmonic valuation algebra and moment formula;
3. a concrete non-Keller positive-essential countercontrol; and
4. a correct SC4 conditional adapter with exact behavioral controls.

It establishes no source-uniform transfer theorem for arbitrary Keller maps.
The first global unresolved implication is the arbitrary-source construction
of the boundary/source-labelled data, or an alternative Keller-specific
restriction strong enough to replace it.

## Conditional suffix and nonclaims

The restricted weighted-face theorem, the odd-family algebra/moment formula,
the displayed non-Keller control, and the conditional SC4 pushforward lemma
remain usable at their written scopes. None implies a uniform obstruction for
all minimal Keller sources. No claim is made about arbitrary normalizer
disjointness, all missing-prime records, endpoint trace survival, unrestricted
JC2, or a polynomial Keller counterexample.

Reopening condition: a fresh source-level lemma must identify the actual
Keller source with the relevant valuation algebra or source-labelled
compactification, and must cover the semigroup-gap, exceptional, and
nonbounding cases rather than only the displayed controls.
