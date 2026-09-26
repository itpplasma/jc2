# C48c/d: a length-two chain still returns to the actual E1 edge

23 September 2026. AUTHOR-PROOF; fresh independent review pending. Owner:
campaign-d24-multichain. No authoritative status is changed.

## Exact implication and scope

Assume an actual plane Keller pair satisfies the exact original common TD/T
chart at d=24 and realizes either printed [ALG] cell

    C48c: A0=(12,36), A1=(21/4,9), A2=(19/4,8), (m,n)=(2,3),
    C48d: A0=(12,36), A1=(21/4,9), A2=(12/4,5), (m,n)=(2,3).

Then no such pair exists. The proof uses the actual E1 pole and the reviewed
original lower-edge denominator filter. It is conditional on the exact cell
and the common-chart contract; it does not use completeness of the [ALG]
enumeration to assert that these are the only remaining cells.

Carrier: the same original source C[f,u], actual output pair P,Q, constant
Jacobian, d=deg_u(P)=24, deg_u(Q)=36, ordinary degrees (96,144), and E1 chart

    f=z^-1,  u=z^3 L-z^5 beta(z^-1),  deg beta<=4,
    res(L) transcendental,  nu(P)=-2,  nu(Q)=-3.

The reviewed even-d common-chart corner adapter gives a polynomial
(2,3)-pair in `x=u,y=f` and uses GGV17 Proposition 5.20's source translation
`V=f+lambda` to standardize it. The translation is a polynomial automorphism
of the original source, keeps `U=u`, and is exactly the shift allowed by the
reviewed E1 filter. Thus the table frame `(U,V)=(u,f+lambda)` and the
filter frame `(X,Y)=(V,U)` refer to the same original plane pair. In
particular, the lower-edge calculation below is an edge of the actual source
outputs, not of a nonlinear predecessor or Laurent surrogate.

## Clause (13) at a length-two cell

The first edge has normal (rho_0,sigma_0)=(4,-1), since

    A0-A1=(27/4,27),   4(27/4)-(27)=0.

Here l_0=1 and m=2. If this were type II.a, Theorem 2.20(7) would give
l_1=l_0 and m A1=st_(rho_0,sigma_0)(P_0), whose coordinates must be integral
in the original polynomial source. But

    2 A1=(21/2,18)

is not integral. Thus this first corner is type II.b. Theorem 2.20(8) gives
l_1=lcm(rho_0,l_0)=4. Theorem 2.20(1) also gives a nondecreasing sequence
of the l_i, so no later index can return to 1. Consequently the greatest
index t with l_t=1 is t=0, even though the printed complete chain has length
two. Theorem 2.20(13) therefore says that A0' is the last lower corner of
the ORIGINAL pair.

The valid-edge lattice (the endpoints lie in N x N0 and the primitive
edge step is (1,4)) gives

    A0'=(12-k,36-4k),  k in Z.

At the terminal type-II.b corner v_(1,-1)(A0')>0, so

    -24+3k>0, hence k>8.

Nonnegativity of the second coordinate gives 36-4k>=0, hence k<=9. Thus

    A0'=(3,0).

This is the source-faithful use of clause (13): the chain length alone does
not prevent its application; its index t is determined by the l_i sequence.

The same first-corner data determine the full P lower face. In formula (2.5)
of Theorem 2.20(8), with `m=2`, `l_0=1`, and `-sigma_0/rho_0=1/4`,

    A1=(k0/(m*l0),0)+(m_lambda/m)(-sigma0/rho0,1).

The second coordinate gives `m_lambda=18`; the first gives `k0=6`. In the
table frame `(U,V)=(u,f+lambda)`, the actual P edge endpoints are therefore
`(24,72)` and `(6,0)`. Writing its face as `U^6 p(z)` with
`z=U^(1/4)V`, the primitive edge lattice forces `p` to be a polynomial in
`z^4`, of degree 72. If `p(z)=r(z^4)`, then `deg r=18`. The theorem supplies
a nonzero root `lambda` of multiplicity 18 in `p`; hence `lambda^4` has
multiplicity 18 in `r`, exhausting its degree. Thus, for some nonzero
constant `c` and `alpha=lambda^4 != 0`,

    ell_(4,-1)(P) = c U^6 (U V^4 - alpha)^18.

This records that the selected root is compatible with the complete original
edge, rather than inferring the edge from the root alone.

## Original-frame starts and E1 contradiction

In the table frame (u,V), the normalized starts are A0=(12,36) and the
original last lower corner is A0'=(3,0). Scaling by the pair degrees m=2,
n=3 and swapping to (X,Y)=(V,U) gives the genuine edge eta=(-1,4) with

    P: st_eta(P)=(72,24),  other endpoint (0,6),
    Q: st_eta(Q)=(108,36).

The P endpoints have equal eta-weight 24, and its strict X-Y maximum is at
the displayed start. The displayed Q start is aligned with the common
normalized corner. The degree/index data align exactly with g=d/2=12:

    (72,24)=(6g,2g),   (108,36)=(9g,3g),
    deg(P),deg(Q)=(8g,12g)=(96,144).

The edge is genuine and belongs to the actual original plane after the
standardizing source translation. For the E1 valuation the exact chart
contract above is the reviewed one; in (X,Y)=(f+lambda,u), it has
nu(X)=-1 and the filter's actual poles nu(P)=-2, nu(Q)=-3. The reviewed
original lower-edge denominator theorem applies because eta=(-a,b)=(-1,4)
has b>3a and the starts are aligned. It requires

    tau=(b-a)/(b-3a)=(4-1)/(4-3)=3 in Z, and g | tau.

Since 12 does not divide 3, this contradicts the existence of either C48c
or C48d. No upper-face shape, beta_4=0 assumption, reciprocal polynomiality,
auxiliary coefficient search, or transfer from G44 is used.

## Inputs, controls, and limits

The rows are from Jorge A. Guccione, Juan J. Guccione, Rodrigo Horruitiner,
and Christian Valqui, *Some algorithms related to the Jacobian conjecture*,
arXiv:1708.07936v1, printed p.28 (PDF p.28), SHA-256
`e04e3bfd88c62346c467ec7c32f5bb236cdcb2ee4796525408c0c8d68632fcdb`.
The exact pinned section 6 text extraction, including the complete p.28
table, is
`research/coord-20260922/bm2-r8c-b2-d10-corner-transfer/alg-sec6-pp26-29.txt`,
SHA-256 `6a2fac40cd2b756bbacce964b1816bd5cc1cb47d7742cf46069e1653d3b05abc`.
Theorem 2.20(7),(8),(13) is in the same GGHV PDF, printed pp.12-14; the
root-multiplicity formula used above is its equation (2.5). It is used only
as the necessary chain theorem for an actual standard pair. The source
translation is GGV, *Some algorithms related to the Jacobian conjecture*,
arXiv:1401.1784v3, Proposition 5.20, printed p.29, SHA-256
`8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60`.

The reviewed common-chart adapter is
`research/autonomous-20260923/row8c-d22-corner-low/proof.md`
(SHA-256 `d43e37bf7d3040db16ab1eecb33f3cd0efab956eb19b072e2d3126f818c5c38b`)
with fresh Luna review (SHA-256
`29f348462481b2122af3308a12fb97cbf0188b16f1b5b83a1311d8e9a208d87f`). The
exact d=24 cell list is
`research/coord-20260922/bn1-chart-d24-cell-list-pole-return/proof.md`
(SHA-256 `24a04bbab8c1a6784fadb5c2145d7edf481cb15b3b31237f70beacc66cd51f91`);
its table-completeness input remains imported [ALG], while this proof is
conditional on the named C48c/d rows.

The denominator filter is the reviewed conditional theorem
`C_20260923_ROW8C_ORIGINAL_LOWER_EDGE_DENOMINATOR_FILTER`, in
`research/autonomous-20260923/common-chart-lower-power-pole-low/proof.md`
(SHA-256 `8f166014e25e21e3fa365d67729c0ab16dc097b080979c2b31bfdbc25930c850`)
and its Luna review (SHA-256
`8e2fa7412b8802d2f3b9f4787c9fe206bb6bdb5cfdf9b7676dfb806493e44c17`). That
review inspected GGV, arXiv:1401.1784v3, SHA-256
`8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60`,
including Theorem 2.6 and Corollary 7.4.

The closest boundary control is the separately reviewed C45 return at
`research/coord-20260922/bn2-chart-c45-e1-return/proof.md` (SHA-256
`84fe170623500eec6a3fb77cc5008ba619ec175aec2faadd13aeb14e625465f9`): its
edge has b=3a, so the strict lower-edge denominator theorem does not apply
there and a separate positive-interval argument is needed. Here b=4a, and
the reviewed filter applies directly. The closest pole-only control is the filter's
explicit non-Keller toy with
the E1 pole and a numerical edge but no constant-Jacobian mate; it fails at
the polynomial Keller auxiliary/edge-propagation premise. The actual 3D
control in `docs/control-normalization.md` also fails at the two-variable
Newton-pair and E1 source contract. These delimiting controls do not meet the
plane Keller premises used here.

This removes only C48c and C48d conditional on those exact admitted table
rows. It does not remove C42, C48a, C48b, or C48e, and proves no arbitrary
row-8c admission or unrestricted JC2 result. The first checkpoint was the
exact printed-row replay and the rational clause/source-frame arithmetic;
both are in `check_c48cd.py` and `cells_oracle.py`.
