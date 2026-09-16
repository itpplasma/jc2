# R12-08: escape different, exact deck descent, and a source-intersection exclusion

2026-09-16. Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Branch: `worker/r12-08-escape-ramification-mu-20260916`.

**Evidence: AUTHOR PROOF, independent review and repository promotion pending.**
The quantified arguments below are mathematical proofs at their stated interfaces;
the accompanying checker checks identities and controls, not universal JC2.
No universal bound `mu <= 2`, H9 closure, H10 closure, or unrestricted JC2 is claimed.

## 0. Exact interfaces and notation

Let `Phi=(P,Q):A^2_C -> A^2_C` have `J(P,Q)=kappa in C*`, and put

    L=C(x,y), K=C(P,Q), mu=[L:K].

A **primitive** source divisorial valuation has value group `Z`. A valuation
on an auxiliary root cover need not restrict primitively. A dominant escape
divisor maps onto an affine target curve; a terminal contact divisor below
maps to target infinity. They are different divisors, and their ramification
budgets cannot be identified.

For the terminal statements assume precisely the supplied polynomial-source
interface, after a constant target translation `P0=P-alpha, Q0=Q-beta`:

    x=A(t)+z t^R, y=t^(-H), A in C[t,t^(-1)],
    H,D,E positive integers, 1<m<n, gcd(m,n)=1,
    R-H=(m+n)D,
    P0=h(z)t^(mD)+lower_t, Q0=k(z)t^(nD)+lower_t,
    deg h=mE, deg k=nE,
    W=n h' k-m h k' in C*, D W=-H kappa.                    (T)

These are explicit hypotheses, not an assertion that arbitrary polynomial
pairs admit this interface. The source-intersection theorem additionally uses

    deg_x P=mU, deg_x Q=nU,
    lc_x(P)=a0 H0(y)^m, lc_x(Q)=b0 H0(y)^n,
    a0,b0 in C*, deg H0=V, gamma=ord_(y=0) H0.             (S)

For Keller pairs with the indicated x-degrees, the common-power statement in
(S) follows from the highest x-row of the Jacobian, as in Sol R11-10.

Define

    N=mnE, J=(m+n)E-1, I=N-J=(mn-m-n)E+1,
    s=gcd(H, {j>R : [t^j]A != 0}),
    i=gcd(s,R), q=s/i, o=H/s, delta=D/i.                   (D)

An empty set of high exponents initially means `s=H`; Theorem 5.1 proves that
the set is nonempty under (T). The integer `i` is inertia, `q` is the residue
cover degree, `s` is the decomposition-group order, and `o` is its orbit size.
The symbol `delta` here is the *primitive radial ramification*, not `mu`.

## 1. No target curve is entirely omitted

**Theorem 1.1.** Every irreducible affine target curve is met over a dense open
subset by `Phi`. Consequently every nonproperness component `Gamma` has at
least one surviving generic affine sheet.

**Proof.** If `F(r,s)` defines the curve, `F(P,Q)` is nonconstant: otherwise
algebraic independence of `P,Q` would be violated by `F-constant`. A nonconstant
polynomial on `A^2_C` has a nonempty zero set, and each irreducible component of
that zero set is a curve. Since an etale map is quasi-finite, no such curve
can map to a point. Its image is therefore dense in `Gamma` and contains a
dense open subset by constructibility. This proves the assertion. QED.

For a primitive escape divisor `B` dominating `Gamma`, let

    e_B=ord_B(F_Gamma(P,Q)), f_B=[C(B):C(Gamma)].

Let `b_Gamma` be the number of affine sheets over a generic complex point of
`Gamma`, and `lambda_Gamma=mu-b_Gamma`.

**Corollary 1.2 (unconditional sheet-loss bound).**

    sum_(B -> Gamma, boundary) e_B f_B=lambda_Gamma <= mu-1.       (1)

**Proof.** Normalize the target affine plane in `L`. This normalization is
finite, and the original source is an open subset of it: its map to the
normalization is birational and quasi-finite, so Zariski's Main Theorem applies.
At the target DVR of `Gamma`, its finite integral closure is a finite torsion-free
module of rank `mu`. Reduction by a uniformizer gives the exact degree identity
`sum e f=mu`. Affine source components have `e=1` by etaleness, and their residue
degrees sum to `b_Gamma`. The other primes are exactly the boundary valuations
dominating `Gamma`. Subtract the affine contribution and apply Theorem 1.1. QED.

Thus Fable R11-08/R11-15's exception for an entirely omitted component is not
needed for a polynomial Keller map. This does not provide an upper bound on mu.

## 2. Exact deep escape and the different, without a Taylor-series shortcut

We first justify the connected generic fibre used in Riemann--Hurwitz.

**Lemma 2.1.** A polynomial `P` occurring in a Keller pair has geometrically
irreducible generic fibre over `C(P)`.

**Proof.** Let `F` be the relative algebraic closure of `C(P)` in `L`, and let
`A` be the integral closure of `C[P]` in `F`. It is a finite normal affine curve
algebra. Every element of `A` is integral over `C[x,y]` and lies in its fraction
field, so `A` embeds in `C[x,y]`. A general affine line on which a nonconstant
element of `A` remains nonconstant gives a nonconstant map to this curve. Its
extension to smooth projective models is a map from `P^1`, so Riemann--Hurwitz
forces the projective model of `F` to have genus zero. Moreover `A*` has only
constant units because `A` embeds in `C[x,y]`. An affine normal rational curve
with two or more points removed from `P^1` has a nonconstant unit; with none
removed it is not affine of dimension one. Hence exactly one point is removed,
`A=C[H1]`, and `P=g(H1)` for a polynomial `H1` in `x,y`. If `deg g>1`, a root
of `g'` has a nonempty fibre under `H1`, and `dP` vanishes there. This contradicts
the Keller equation. Thus `F=C(P)`. In characteristic zero this is the asserted
geometric irreducibility. QED.

For a generic fibre `C_p={P=p}`, let `Cbar_p` be its smooth projective model,
`g` its genus, and `r_infty` the number of poles of `Q` on it. The degree of
`Q:Cbar_p -> P^1` is `mu`. Write `B_fin` for its ramification degree over finite
values; etaleness makes every affine source point unramified.

**Theorem 2.2.** For primitive dominant escape divisors with nonconstant `P|B`,
put `a_B=deg(P|B)`. Then

    ord_B(dx wedge dy)=e_B-1,
    B_fin=sum_B a_B(e_B-1)=2g-2+mu+r_infty.                       (2)

If `mu>1`, some such divisor has `e_B>=2`. At that divisor,

    2 <= e_B <= lambda_Gamma <= mu-1,
    f_B <= floor((mu-1)/2).                                     (3)

In particular a Keller nonautomorphism has `mu>=3`, and

    mu <= 1+B_fin.                                             (4)

**Proof.** At a general point of `B`, choose a primitive local parameter `u`
normal to `B` and a tangential coordinate `z`. At its smooth target image choose
coordinates `(rho,sigma)` with `Gamma={sigma=0}`. Then

    Phi* sigma=u^(e_B) v(z,u), v(z,0)!=0,
    Phi* rho=rho0(z)+O(u), rho0'(z)!=0.

The pulled-back target volume form has exact order `e_B-1`; the equality
`dP wedge dQ=kappa dx wedge dy` gives the first identity. At a general point
where `P|B` is nonconstant, solve `P(z(u),u)=p`. Along that fibre,

    d(Q|C_p)/du = (P_z Q_u-P_u Q_z)/P_z.

The denominator is a unit. The numerator has exact order `e_B-1` with nonzero
leading coefficient. Integration in characteristic zero shows that
`Q-Q(z(0),0)` has exact order `e_B`. This proves the ramification index for
*every* e, without asserting an incorrect formula for all later Taylor
coefficients. For generic p, the fibre meets B in a_B distinct points. All
finite-value punctures occur this way on a simultaneous resolution of P,Q.

The ramification over infinity has degree `mu-r_infty`. Riemann--Hurwitz gives
`2g-2=-2mu+(mu-r_infty)+B_fin`, proving (2). If `B_fin=0`, positivity of
`mu,r_infty` and `g>=0` forces `g=0,mu=1,r_infty=1`. A birational Keller map is
an open immersion by Zariski's Main Theorem; Theorem 1.1 and normality then
force that immersion to be an isomorphism (regular functions extend over a
codimension-two complement). Thus a nonautomorphism has `B_fin>0`, and some
e_B is at least two. Formula (1) gives (3), and (2) gives (4). QED.

**Normalization warning.** If a covered radial valuation w restricts as
`w|L=i nu_B`, the order of a pulled-back volume form is

    ord_w(dx wedge dy)=i ord_B(dx wedge dy)+(i-1).

The `i-1` is the tame different of the auxiliary cover. Therefore, in a radial
escape chart with volume order `H-R-1`, the correct identity is

    H-R=i e_B, not e_B unless i=1.                              (5)

The first sourced row of that covered escape chart is `i e_B`. This repair
keeps primitive ramification, chart row number and canonical order distinct.

## 3. Exact descent of the terminal valuation

**Theorem 3.1 (decomposition and inertia).** Under (T), the data (D) satisfy

    [C(z,t):L]=H,
    |decomposition group at t=infinity|=s,
    |inertia group|=i, residue degree=q=s/i,
    i divides D,
    kappa(nu)=C((z+A_R)^q), A_R=[t^R]A,
    nu(y)=H/i,                                                   (6)

where w(t)=-1, nu is its primitive restriction to L and `w|L=i nu`.

**Proof.** We have `C(z,t)=L(t)` and `t^H=y^(-1)`. This polynomial has degree H
over `L=C(x,y)` (use the y-adic valuation, or Eisenstein for t^(-1)). The
extension is cyclic Galois, with, for `zeta^H=1`,

    t |-> zeta t,
    z |-> zeta^(-R) z + [A(t)-A(zeta t)]/(zeta^R t^R).           (7)

This preserves w exactly when every term of exponent j>R in the numerator
vanishes, equivalently `zeta^j=1` for each such j. Indeed a surviving such term
makes z have negative value; if none survives, the residue of z is an affine
linear coordinate and the valuation is preserved. Thus the stabilizer has
order s. Its residue action is

    z+A_R |-> zeta^(-R)(z+A_R),

which has kernel of order i and image of order q. In characteristic zero,
residue fields have no inseparable defect: the inertia order is the ramification
index and the residue field downstairs is the invariant field of this cyclic
action. This proves (6), except the assertion about D. Since w(P0)=-mD and
w(Q0)=-nD both lie in iZ and gcd(m,n)=1, i divides D. QED.

Choose integers a,b with am+bn=1 and put

    zeta_target=Q0^m/P0^n, r=P0^a Q0^b.

The exponent matrix is unimodular, so `K=C(zeta_target,r)`. The restriction of
w to K is the radial infinity place of r over C(zeta_target): its value group
in w-normalization is DZ and its residue field is C(psi), where psi=k^m/h^n.
No leading coefficient can vanish accidentally: psi is transcendental over C.

**Corollary 3.2 (sharpened Sol inequality).** With `delta=D/i`,

    e(nu/v)=delta, f(nu/v)=N/q,
    mu >= delta N/q = DmnE/s.                                  (8)

The original Sol inequality `DmnE<=Hmu` follows, but loses the factor `o=H/s`.
The contribution in (8) is that of ONE original source valuation. Contributions
from other original valuations can be added only after proving they are distinct,
not by counting different auxiliary chart roots as different source divisors.

**Proof.** On the covered place the ramification and residue degrees over the
target radial place are D and N. Divide by the exact auxiliary indices i,q
from Theorem 3.1, and apply the finite-extension degree identity/inequality.
Equivalently, the H/s conjugates of w already contribute `(H/s)DN` to the
covered degree Hmu. QED.

The relation R-H=(m+n)D gives additionally

    gcd(q,(m+n)delta)=1, hence gcd(q,delta)=1.                   (9)

Indeed gcd(s/i,R/i)=1, H/i is a multiple of q, and
`R/i=H/i+(m+n)delta`.

## 4. The exact cyclic quotient of the mixed passport

The constant Wronskian in (T) implies that h,k are coprime and squarefree.
A common root, or a multiple root of either polynomial, would make W vanish.
Since

    psi'/psi=-W/(hk),

the finite ramification points of psi are exactly the roots of k, with indices
m, and the roots of h, with indices n. The degree is N. At infinity the
logarithmic derivative has order z^(-(m+n)E), so psi has value lambda in C*
there and index J=(m+n)E-1. Its remaining fibre over lambda has I simple points.
Thus the covered passport is

    0: m^(nE), infinity: n^(mE), lambda: J,1^I.                 (10)

**Theorem 4.1 (arithmetic restriction).** The actual q from (D) necessarily
satisfies

    q | gcd(m,nE-1)  OR  q | gcd(n,mE-1).                       (11)

In particular q<=n. If q>1, the original residue map has one of the following
EXACT quotient passports, of degree N/q:

    q|m case:
      0: (m/q), m^((nE-1)/q)
      infinity: n^(mE/q)
      lambda: (J/q),1^(I/q);

    q|n case:
      0: m^(nE/q)
      infinity: (n/q), n^((mE-1)/q)
      lambda: (J/q),1^(I/q).                                (12)

For q=1 use (10), without asserting that the finite fixed point is a root.

**Proof.** The quotient map z -> (z+A_R)^q is totally ramified precisely at
z=-A_R and infinity. The invariant psi factors through it. For q>1, its finite
fixed point must therefore have ramification divisible by q. By (10), this
point must be a root of k or h, giving q|m or q|n. At infinity, q|J. In the
first case q|m and q|J are equivalent to q|m and q|(nE-1); in the second case
they are equivalent to q|n and q|(mE-1). Every other point is in a free q-orbit.
Counting these orbits and dividing the indices at the two fixed points proves
(12). QED.

The quotient passports satisfy Riemann--Hurwitz exactly: their ramification
sum is `2N/q-2`. This is a realizability restriction, not a contradiction for
all parameters. The full Belyi cover is NOT assumed Galois. Only the auxiliary
cyclic deck quotient has been used.

## 5. Coupling the passport to two local source intersections

**Theorem 5.1 (nontrivial centre).** Under the polynomial-source interface (T),
`L_A=max{j:[t^j]A !=0}` exists and is strictly greater than R.

**Proof.** Otherwise absorb A_R into z. Then
`x=t^R(z+terms of negative t-degree)` and y=t^(-H). Each source monomial
x^a y^b has leading form z^a t^(aR-bH). Terms of equal radial weight have
different z-powers unless they are the same monomial; hence the leading form
of a polynomial cannot cancel identically. A monomial contributing to the
positive leading degree mD of P0 must have a>=1. Consequently h is divisible
by z. The same reasoning makes k divisible by z, contradicting W!=0. QED.

Since s divides L_A, define the positive integer `rho=L_A/s`. Then

    rho > R/s = o+(m+n)delta/q.                              (13)

Translate the target generically so that the restrictions P0(x,0),Q0(x,0)
have no common root. This is possible by avoiding the closure of the image of
y=0. Let

    d_y=max(m deg_x Q(x,0), n deg_x P(x,0)).

Generic translations preserve these positive degrees. Keller unramifiedness
implies that the restrictions P(x,0),Q(x,0) cannot both be constant; otherwise
P_x=Q_x=0 on that line. Thus d_y>0 (indeed d_y>=m).

**Theorem 5.2 (source-intersection exclusion).** Assume (T),(S). Then

    o mnE <= mnU-d_y,
    rho E <= gamma,
    oE <= U-1,
    gamma >= E[ o+floor((m+n)delta/q)+1 ].                    (14)

In particular

    gamma >= 3E.                                           (15)

For q=1 the stronger statement is

    gamma >= (o+(m+n)delta+1)E >= (m+n+2)E.                  (16)

For q>1 in the q|m case, (14) implies gamma>=4E.

**Proof.** Take a generic member

    C_c: Q0^m-cP0^n=0

and its closure in `P^1_x x P^1_y`. Its x-degree is mnU because its leading
coefficient is `(b0^m-c a0^n)H0(y)^(mn)`, nonzero for generic c. Near
`(x=infinity,y=0)`, put X=1/x and use the local equation

    G_c(X,y)=X^(mnU)[Q0(1/X,y)^m-cP0(1/X,y)^n].

There are two independent local intersection counts at this SAME source point:

    I(C_c,{y=0}) = mnU-d_y,
    I(C_c,{X=0}) = mn gamma.                               (17)

The first follows by restricting G_c to y=0: the univariate polynomial in x
has degree d_y for generic c. The second follows by restricting G_c to X=0,
where the equation is a nonzero constant times H0(y)^(mn). Neither coordinate
axis is a component locally; generic c avoids cancellation. We do not need
irreducibility of C_c: use the disjoint normalizations of its reduced components.

Resolve the pencil and the source boundary simultaneously. The original
terminal divisor has y-order H/i and X-order L_A/i, and maps to the point in
(17). The generic fibre meets it transversally at N/q distinct points, since
its residue map has degree N/q and characteristic is zero. Generic c avoids
its ramification values and boundary intersections. On each of these branches
the orders of y and X are respectively H/i and L_A/i. The other branches have
nonnegative contributions to (17). Thus

    (H/i)(N/q)=o mnE <= mnU-d_y,
    (L_A/i)(N/q)=rho mnE <= mn gamma.

These identities use the primitive orders and the descended residue degree;
there is no uncorrected counting of covered roots. Dividing and using d_y>0
and integrality gives the first three claims in (14). Formula (13) and the
integrality of rho imply its final claim. Because o,delta>=1 and q<=n<m+n,
the bracket in (14) is at least three, proving (15). If q=1, (16) follows
without rounding. If q|m, (m+n)/q>2, giving the final sharpening. QED.

This uses more than a single divisorial degree budget: cyclic inertia, the
location of the two fixed points in the passport, and two local intersection
multiplicities at one marked SOURCE point all enter the proof.

## 6. Exact consequences and the remaining terminal obligation

For every supplied terminal state, the following are simultaneous necessities:

    q satisfies (11), gcd(q,delta)=1,
    mu >= delta mnE/q,
    oE <= U-1,
    gamma >= E[ o+floor((m+n)delta/q)+1 ].                    (18)

Each violation is an ALL-DEGREE exclusion theorem. In particular gamma<3E
excludes a contact, and q=1 permits the much sharper exclusion (16).

The original source/key relations are retained, not replaced: if s_key is the
x-degree of Sol's key potential, then

    U divides s_key*gamma,
    U/gcd(U,V) divides s_key,
    s_key*gamma/U >= floor((s_key-1)R/H)+2.

Their proofs are Sol R11-10; they are not consequences of a fraction-field
replacement. They are additional lower/multiplicity restrictions, not the
missing universal upper bound on gamma or mu.

Neither (18) nor escape formulas (1)--(4) exclude all possibilities. U,V,gamma
remain unbounded. The generic-P different counts escape divisors, while (8)
and (17) constrain a distinct polar contact divisor. No injection matching
these contributions, canonical-class torsion theorem, or global intersection
inequality that forces the opposite strict bound has been proved here.

A sufficient next theorem at this exact interface would be, uniformly on
actual marked Keller states, at least one of

    gamma < E[ o+floor((m+n)delta/q)+1 ],
    oE >= U,
    mu < delta mnE/q,

or an independent exclusion of every q allowed by (11). Alternatively a
universal B_fin<=1 would give mu<=2 via (4), hence degree one by Theorem 2.2.
None of these sufficient missing inequalities is assumed or claimed.

## 7. Sources and verification contract

Pinned repository sources, relative to the R11 directory:
- Fable 03,05,08,11,12,15,16,17: source intersections, escape different,
  sheet loss, deep escape and degree bounds.
- Sol 06,07,07a,10,11: terminal passport, explicit cover warning, source key
  arithmetic and DmnE<=Hmu.
- `docs/r11-integration-20260916.md`: evidence status and existing no-go controls.

Standard foundations used at explicit scope: normalization finiteness and
Zariski's Main Theorem; characteristic-zero valuation decomposition/inertia
and the different; Riemann--Hurwitz; local intersection multiplicity as the
sum of orders on normalized branches. For the valuation and curve statements,
see Stacks Project, Ramification theory (tag 0BSD), and Riemann--Hurwitz
(tag 0C1B): https://stacks.math.columbia.edu/tag/0BSD and
https://stacks.math.columbia.edu/tag/0C1B.

Run `python3 check_escape_ramification.py` in this directory. It checks exact
symbolic identities, both quotient passports and a deliberately non-Keller
sharpness control. Independent mathematical review and the full repository
freeze/promotion gate remain required; no machine certificate of JC2 is supplied.
