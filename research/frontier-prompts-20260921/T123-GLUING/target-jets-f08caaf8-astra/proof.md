# Global polynomial jets obstruct the fixed growing-loss branch

21 September 2026. AUTHOR-PROOF; independent review PENDING.
Initial source pin: f08caaf84a996abe37684d92c5462ccab5109f7c.
Dependencies and ownership refreshed through 49ff682e0113f5e8b0d069fbe4cd67f7def06977.
Write scope: this new directory only. The existing polar-tail and primary-lane
owners retain their files. No authoritative status is promoted.

## EXACT TARGET

Theorem J18. No birational polynomial normalization

    t -> (u(t),v(t)), deg u=p<q=deg v, gcd(p,q)=1, p+q=18,

has a finite normalization branch with Puiseux characteristic (4,14,d),
where d is odd and d>=19. Other finite singularities, collisions and analytic
coefficients are arbitrary. This is a theorem about the actual polynomial
target normalization, not a classification inferred from a genus budget.

The downstream consumer is the actual-source application of
polar-tail-ea118a91-astra/growing-loss-control.md, Section 5: its fixed branch
(4,14,19), index e=18H-1, actual quotient order H, and scalar cap A=1,L=18.
The local finite germs in that packet remain valid. J18 excludes their
proposed GLOBAL target realization at those coprime normalization degrees.

FIRST UNSUPPORTED BRIDGE in the preceding mechanism: numerical genus room
at nominal (7,11) did not construct a global polynomial curve. This note
attacks that exact missing arrow and proves that it fails for the displayed
branch. It does not assume a global Keller source or a source reconstruction.

## 1. Characteristic convention and exhaustive degree split

At a chosen normalization parameter translate t0 to zero and translate the
target point to zero. These operations preserve both polynomial degrees.
A primitive characteristic (4,14,d), d>=19 odd, means that in any local
coordinate transverse to the branch tangent, normalized as u=tau^4, the
first exponent not divisible by 4 is 14, and the first subsequent odd
exponent is d. In particular coefficients of tau^13,tau^15,tau^17 vanish,
and that of tau^14 is nonzero. Terms at multiples of 4 and at even exponents
above 14 are allowed; no analytic monomial normal form is assumed.

The multiplicity is four, so p>=4. The only coprime p<q with p+q=18 and
p>=4 are (5,13) and (7,11). In either case deg u<=7, so u cannot be tangent:
a tangent linear form has order at least eight for this characteristic.
Thus ord u=4. Scale u so its leading coefficient is one. The original
normalization parameter is primitive on this branch.

We prove a degree-rectangle statement for each of these two pairs. The
proof uses the finite degree restrictions, not the number of other branches.

## 2. Coefficients under the normalized parameter

For u=t^4 phi(t), phi(0)=1, choose tau=t phi(t)^(1/4). This is an invertible
convergent parameter change. For every j>0 and polynomial v,

    [tau^j] v(t(tau)) = (1/j)[t^(j-1)] v'(t) phi(t)^(-j/4).       (1)

For completeness, coefficient extraction by residues gives
[tau^j]v = Res(v tau^(-j-1) d tau). Integration by parts makes this
(1/j) Res(v' tau^(-j) dt), proving (1). Thus the finite coefficient
calculations below do not require a formal inverse to be guessed.

## 3. Degree rectangle (5,13)

Write u=t^4(1+a t). Since every Puiseux coefficient below 14 outside
multiples of four vanishes, v agrees modulo t^14 with

    c1*u+c2*u^2+c3*u^3.

As deg v<=13, this determines v exactly by truncation. Remove c1*u and
c2*u^2 by polynomial target shears; these have degree at most ten in t.
If c3=0, v is a polynomial in u and the branch is smooth, contrary to
multiplicity four. Otherwise scale v and obtain

    v=t^12+3a t^13.

Formula (1) gives

    [tau^14]v=-3a^2,   [tau^15]v=(19/2)a^3.

A nonzero coefficient at 14 requires a!=0, which forces a nonzero odd
coefficient already at 15. Thus the desired characteristic is impossible.
This also handles a=0: then the coefficient at 14 is zero.

## 4. Degree rectangle (7,11)

Write

    u=t^4(1+a t+b t^2+c t^3).

The same below-14 condition gives v=c1*u+c2*u^2+c3*u^3 modulo t^14.
Because deg v<=11, the u^3 term contributes nothing to v itself. If c2=0,
then v=c1*u exactly and the branch is smooth. Otherwise remove c1*u and
scale c2 to one. We obtain the exact polynomial

    v=t^8+2a t^9+(a^2+2b)t^10+(2c+2ab)t^11.               (2)

Write C_j for the coefficient in (1). Direct binomial extraction gives

    C13=6a^2 c+3ab^2-2bc,
    C14=-(54a^3c+27a^2b^2-50abc-12b^3+4c^2)/4,
    C15=(19/32)(46a^4c+23a^3b^2-74a^2bc-24ab^3
                       +16ac^2+16b^2c),
    C17=(7/2048)(28710a^6c+14355a^5b^2-88450a^4bc
        -34800a^3b^3+34400a^3c^2+74400a^2b^2c
        +14400ab^4-24576abc^2-9600b^3c+1024c^3).         (3)

These are necessary actual jets of the same two global polynomials.
The required characteristic has C13=C15=C17=0 and C14!=0.

If a=0, C13=-2bc. When c!=0 this forces b=0, and then
C17=(7/2)c^3!=0. When c=0 both polynomials (u,v) are polynomials in t^2.
Their map germ is not primitive in t; equivalently its Puiseux series has
no odd exponent at all. It cannot have the stipulated second gcd drop.
This deals with all zero-leading-parameter strata, not just generic a.

If a!=0, rescale the source parameter and the two target coordinates to
replace (a,b,c) by (1,b/a^2,c/a^3). Keep the names b,c. The equation C13=0
is

    (6-2b)c+3b^2=0.

The value b=3 is impossible; otherwise c=3b^2/[2(b-3)]. Substitution in
C15 gives exactly

    C15 = 19 b^3(5b+12)/[8(b-3)^2].                    (4)

Thus b=0 or b=-12/5. In the first case c=0 and C14=0. In the second case
c=-8/5 and formula (3) gives

    C14=-1664/125,   C17=-616/25!=0.

Neither alternative has the required characteristic. This proves J18.
The binomial identities are finite exact algebra; the universal parameter
case split is in the proof and not inferred from a numerical search.

## 5. Same-prime cap consumer: terminate this growing-loss mechanism

Consider an actual source in the coprime degree-one-missing-normalization
cap category used by the polar-tail packet. Suppose a missing germ belongs
to its fixed growing-loss class, or otherwise has the SAME local data

    H>=2, e=18H-1, branch characteristic (4,14,d), d>=19 odd.

Let L=p+q and A>=1 be the actual cap order of that same prime, and assume
its correctly marked canonical equation eA=HL-1. Reducing modulo H gives
A=1 modulo H. Write A=1+Hk. Positivity of A implies k>=0. Substitution gives

    L=18+(18H-1)k.                                     (5)

If k=0 then A=1,L=18, impossible by J18 on the actual complete target's
polynomial normalization. Hence k>=1 and

    L>=18H+17,  H<=floor((L-17)/18).                    (6)

This eliminates unbounded H in this entire fixed-branch growing-loss
mechanism at every fixed coprime (p,q), although its actual polar loss
16H-7 grows. It uses GLOBAL polynomial jets, not a proposed uniform local
Milnor bound. It does not assume the signed filling determinant, T1, or a
sphere filling of our choice.

If every nonempty tail in an actual coprime whole-Seifert source has these
local data, (6) gives e=18H-1<=L-18. Empty tails satisfy eA=L-1 and hence
e<=L-1. With c<=C=floor((L+2)/2), the existing actual orbifold equation

    mu L/(pq)=sum_j e_j-c+2-t+sum_i 1/B_i, B_i>=2,

gives the original field-degree bound

    mu <= (pq/L)[C(L-2)+2].                             (7)

The cap/orbifold interfaces are AUTHOR dependencies, not independently
reviewed here. J18 itself is independent of them. This is termination of
the displayed unbounded-loss class, not emptiness of every bounded record.

## 6. Decisive boundary controls and scope

The polynomial pair u=t^4+t^7, v=t^8+2t^11 has degrees (7,11), and its
first new Puiseux terms have exponents 14 and 17. It is a positive boundary
control: d>=19 is essential. The pair u=t^4, v=t^14+t^19 realizes the
desired branch when the degree sum is 23, not 18. Thus this proof does not
forbid that branch in arbitrary polynomial curves.

At a=c=0 the even-polynomial control must be rejected for nonprimitivity,
not mistaken for a target of multiplicity four with a delayed odd exponent.
All finite polynomial germs in the earlier growing-loss packet remain
valid local controls; their numerical genus room never asserted the
polynomial realization refuted here.

RESIDUAL: arbitrary actual growing-polar-loss germs not of the specified
index/branch class, other local characteristics, bounded remaining records,
nonprimitive or multi-piece infinity, and reducible complete divisors.
No source-universal contradiction and none of the four unrestricted inverse
identities is proved. C_20260921_T123_GLUING_RESIDUAL remains OPEN.

CHECKPOINT: preliminary exact SymPy 1.14.0 calculations under Python 3.13.5
verified (3),(4) and the two nonzero constants. The formal checker and a
second coefficient-extraction implementation will be frozen separately.
This is author mathematics, not its own independent review. Novelty is
unresolved; no external classification theorem is imported by J18.