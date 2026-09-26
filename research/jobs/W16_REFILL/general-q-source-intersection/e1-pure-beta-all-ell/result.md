# Pure-beta q=2, e=1 for all ell: the residual is exactly a Keller map on a Danielewski surface

26 September 2026. Producer result. It has not been independently reviewed. Consumer: W16_SCOPE_ASSEMBLY
(pure-beta q=2,e=1,beta=w^2 residual, starting from W16_Q2_PURE_BETA_EULER_BARRIER, ell>=4).
**Status: narrowing plus precise block.** No exclusion is claimed for any ell.
Shared docs were not edited.

## 1. Exact claim and scope

Hypotheses. There is one polynomial pair P,Q in S=C[x,y] with J(P,Q)=kappa in C*. The chart is the
actual pure-beta q=2,e=1 chart x=u^-2, y=u^3c-u, with P,Q in C[u,c] after substitution.
K_source=C(x,y) is a degree-two subfield of K_cover=C(u,c) and is never identified with it.

Let D={(Y,Z,B): Y^2 B = Z(Z-1)}. This is a smooth Danielewski surface with O(D)=C[Y,Z,B]
= I_2 = C[x,y] intersect C[u,c]. The ring equality is the reviewed B2 intersection; the q=2 case
of the ring computation in e1-pure-beta-ring gives the same presentation with sigma=+1.
Put omega = dY^dZ/Y^2, a nowhere-vanishing regular 2-form on D.

**Theorem A (exact reformulation, uniform in ell and all degrees).** The following are equivalent.
(i) A Keller pair (P,Q) admits the pure-beta q=2,e=1 chart.
(ii) (P,Q) extends to a polynomial map F: D -> C^2 with J_omega(F) a nonzero constant, so F is étale.
Moreover, for every such F:
(a) D is the union of U1 = A^2_{x,y} and U2 = A^2_{x',y}, glued along y!=0 by
x' = x - y^-2 = (Z-1)/Y^2. Membership is exactly this: F(x'+y^-2, y) is polynomial in x',y.
The complement of U1 in D is the line L1={Y=0,Z=1}, with coordinate B. It is the image of u=0
under the chart, via B=-2c.
(b) f = F|U1 = (P,Q) is NOT injective. Hence every admitted pure-beta q=2,e=1 chart already
carries a genuine counterexample. Proving that the chart is never admitted is exactly the
nonexistence of étale polynomial maps D -> C^2.
(c) F(L1) is a polynomial curve, parametrized by c -> (P,Q)(u=0,c). It is contained in the
nonproperness set S_f, and above each of its points f has at most mu-1 preimages.
(d) The Euler field V of (2) in pure-beta-euler-frontier.md equals F^*(h p d_p + k q d_q). So it
extends regularly to D for EVERY Keller pair with the chart, and it has the same structure for
every ell.

**Proposition B (ell-free graded system).** The C*-action t.(Y,Z,B)=(t^-1 Y, Z, t^2 B) grades
O(D). Here omega has weight 1, and x has weight 2 and y weight -1 on U1. In the coordinates (y,z):
- I_nu = y^-nu C[z] for nu<=0;
- I_nu = y^-nu (z(z-1))^ceil(nu/2) C[z] for nu>0.
Only the (z-1) factor is added to C[x,y]_nu. Write P=sum y^-a p_a(z) and Q=sum y^-b q_b(z).
Then J_omega(P,Q)=const is equivalent, uniformly in all degrees and ell, to

    sum_{a+b=s} ( b p_a' q_b - a p_a q_b' ) = kappa' delta_{s,1},   for every s.   (R_s)

with kappa' = -kappa. Consequences:
- No single pair (a,b) with a+b=1 and a component of positive weight solves R_1. From
  (p^b q^-a)' = p^(b-1) q^(-a-1)(b p'q - a p q'), the case (a,b)=(-1,2) gives
  (p^2 q)' = kappa' p, and the degree count 2m+n-1=m is impossible with n>=2.
- Evaluating R_1 at z=0 and z=1 leaves only the (2,-1) and (-1,2) pairs:
  kappa' = p_{-1}(z0) q_2'(z0) - p_2'(z0) q_{-1}(z0) for z0 in {0,1}.

These are necessary rows, not a contradiction.

## 2. Proofs

Smoothness. The gradient of Y^2B-Z(Z-1) is (2YB, 1-2Z, Y^2). It vanishes only at Y=0, Z=1/2,
and that point is not on D. omega is the Poincaré residue form, so it is regular and nonvanishing.

A(i)=>(ii). P,Q lie in C[x,y] intersect C[u,c] = O(D). The x,y-plane is the open set U1: the map
(x,y) -> (y, xy^2, x(xy^2-1)) is inverted on the image by x=Z/Y^2 when Y!=0, and by x=-B at
Y=0, Z=0. A second chart has x'=(Z-1)/Y^2, with inverse x'=-B at Y=0, Z=1. On U1,
dx^dy = -omega (script check 11), so J_omega(F) is a regular function on D. It equals -kappa on the
dense set U1, hence everywhere.

(ii)=>(i). Restricting to U1 gives P,Q in C[x,y] with constant Jacobian. The inclusion
O(D) in C[u,c] is the reviewed intersection.

(a) The chart formulas give x' = (u^2c^2-2c)/(u^2c-1)^2, which is regular at u=0 (check 4-5).
O(D) = C[x,y] intersect C[x',y] inside C[x,y,y^-1].

(b) Suppose f is injective. By Ax-Grothendieck, f is an automorphism, so F: D -> C^2 is birational.
F is étale, hence quasi-finite and separated, and C^2 is normal. Zariski's Main Theorem then makes
F an open immersion. But F(U1) = C^2 already, while L1 is nonempty and disjoint from U1. This
contradicts injectivity.

(c) F is étale, quasi-finite and dominant of degree mu onto the normal plane, so every fibre has at
most mu points. Take p=F(l) with l in L1. The fibre contains l, which is not in U1, so f^-1(p) has
at most mu-1 points. Off S_f, f is finite étale of degree mu and has exactly mu preimages, so
p is in S_f. dF is injective, so F|L1 is nonconstant.

(d) Formula (2) gives V(P)=hP and V(Q)=kQ for ANY constant-J pair (check 14-15). So V and
F^*(Euler) agree on U1. Because F is étale, F^*(Euler) is regular on D.

Proposition B. Each weight part is y^-nu m(z). In C[x,y] the monomial x^a y^j equals z^a y^(j-2a).
Divisibility by (z-1)^ceil(nu/2) comes from the reviewed q=2 weight-class criterion
(z+1)^ceil(nu/2) | C_nu, rewritten with Z=z. The row formula
J_omega(y^-a p, y^-b q) = y^(1-a-b)(b p'q - a p q') is script check 12.
At z0 in {0,1}:
- pairs with a>=3 vanish, because p_a vanishes to order at least 2;
- (1,0) and (0,1) vanish, because the weight-0 partner is multiplied by the zero weight coefficient;
- only (2,-1) and (-1,2) survive.

## 3. Why the requested mechanisms cannot close the residual by themselves (scoped)

- **Euler eigenvalue / equilibrium arguments.** By (d), V is the pullback of the target Euler field
  for every admitted F and every ell. At its zeros, dV is similar to diag(h,k) automatically.
  The data {membership, V(P)=hP, V(Q)=kQ, equilibrium similarity} are therefore equivalent to
  "F étale on D". The ell>=4 barrier used the degree cap deg_y H<4 to reach the explicit strip.
  No such cap exists once ell is unbounded, and the next-strip field with a rational first integral
  (frontier section 7) remains a valid field-level control.
- **Weight/valuation arguments.** The grading of Proposition B is the only C*-grading used here.
  Its top and bottom rows are the usual Newton-polygon conditions. Top forms are algebraically
  dependent when a_max+b_max>1, and bottom forms when a_min+b_min<1. These conditions are
  necessary but not contradictory. Excluding them uniformly would amount to a JC-type theorem for
  étale maps D -> C^2.
- **Invariant line and Gwozdziewicz.** Gwozdziewicz needs f to be injective on some line.
  The natural line here is L1, which lies outside U1. The lines {y=0} in U1 and U2 are not known
  to be mapped injectively. No invariant-line producer was found. By (c), F(L1) lies in S_f, which
  is consistent with Jelonek's C-uniruledness of S_f and so gives no contradiction.

This is a block, not a no-go theorem. No fully compatible array exists here, because such an array
would be a JC2 counterexample.

## 4. Controls (script section 8 and others)

- (x,y) has J=1 but fails membership: x(x'+y^-2) is not polynomial. So membership is load-bearing.
- (Y,B) is in O(D) with J_omega = 2z-1, which is not constant. So constant J is load-bearing.
  Row R_1 fails as predicted.
- The automorphism pair (x+y^3, y+(x+y^3)^2) satisfies the Euler identities identically. This shows
  that (d) carries no information specific to charts.
- The involution z -> 1-z of D swaps U1 and U2, and L1 with {Y=0,Z=0}. Any obstruction has to be
  symmetric under this swap.

## 5. Scripts

`check_all_ell.py` (sympy, about 1 minute) prints `20 True []`. It checks:
- generator regularity and the relation;
- the second Danielewski chart and the membership criterion;
- J_xy = -J_omega and the graded row formula;
- the chart Jacobian -2 and the Euler identities;
- the single-pair derivative identity;
- the controls.
The universal statements rest on the proofs in section 2, not on the script.

## 6. Status and next step

This is a narrowing. The pure-beta q=2,e=1 residual, both R<d0 and R=d0 even, is reduced exactly
and uniformly in ell to one statement: there is no polynomial map F: D -> C^2, with
D = {Y^2B=Z(Z-1)}, whose omega-Jacobian is constant. By (b), that statement is a JC-strength
assertion restricted to Keller maps that extend over the Danielewski gluing. It is **not closed**.
The missing bridge (block) is a global producer that uses the second chart U2 and the line L1.
Candidates are a proof that F|L1 is injective together with a D-version of Gwozdziewicz, or an
Euler-characteristic count for the étale map D -> C^2 with chi(D)=2.
Independent review is required for Theorem A, especially the ZMT step and the claim O(D)=I_2.
