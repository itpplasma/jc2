# The d=4 polygon in the cubic chart: a finite row system with known leading forms

13 September 2026. **AUTHOR PROOF (controller), review pending: it uses the literal-chart
corner theorem `ggv-literal-chart-corner-theorem.md` (now independently
audited PASS) and the audited descent theorem (P,Q lie in
A=C[x,y] intersect C[r,w]). Companion checker
`check_chart_polygon_consequences.py` (247 exact checks on the general
monomial identities and on the (32,48) control, which has both GGV faces).
No cusp exclusion is asserted. JC2 remains OPEN.**

Reader: the cusp lanes. Purpose: the corner theorem gives the full Newton
polygon of P and Q at d=4; transported to the cubic chart r=xy^3-cy,
w=1/y, x=w^2(c+rw) it turns the cusp problem into a FINITE polynomial
system with explicitly known leading forms at the opposite end, so that
the finite-row hostile controls of the max branch (arbitrary depth) no
longer bound the problem: the depth is 3m for F and 3n for G.

## 1. Total degree in the chart is the (4,-1)-weight (PROVED HERE)

For a monomial x^a y^b the chart image is w^(2a-b)(c+rw)^a, a Laurent
polynomial in w whose top total-degree part is r^a w^(3a-b), of total
degree 4a-b=v_(4,-1)(x^a y^b) (checker Part A, grid a<=6). Hence for
P in A the chart polynomial F(r,w) has total degree v_(4,-1)(P) and its
leading homogeneous form is the chart image of the (4,-1)-face, computed
term by term from the top parts r^a w^(3a-b). (The negative w-powers of
the individual images cancel in F because P is in A; the top-degree parts
never involve negative powers.)

## 2. Leading forms, w-degrees and row degrees at d=4 (CONDITIONAL, from the corner theorem)

With p=4m, q=4n and ell_(4,-1)(P)=x^m(xy^4-lambda_0)^(3m),
ell_(4,-1)(Q)=x^n(xy^4-lambda_0)^(3n):

    deg_total F = p,   F^top(r,w) = r^m (r-lambda_0 w)^(3m) = H^m,
    deg_total G = q,   G^top(r,w) = r^n (r-lambda_0 w)^(3n) = H^n,
    H := r (r-lambda_0 w)^3.

Proof: x^(m+k)y^(4k) has top part r^(m+k) w^(3m-k), so the face maps to
sum_k C(3m,k)(-lambda_0)^(3m-k) r^(m+k) w^(3m-k) = r^m (r-lambda_0 w)^(3m)
(checker Part A for m=1,2,3 with symbolic lambda_0, c). Consequences for
the rows F=sum_(j>=0) F_j(r) w^j (every monomial x^a y^b of P satisfies
4a-b<=4m, i.e. a<=m+b/4, and its image has w-exponents 2a-b+i, 0<=i<=a):

    deg_w F = 3m,   deg_w G = 3n,
    F_(3m) = (-lambda_0)^(3m) r^m,   G_(3n) = (-lambda_0)^(3n) r^n,
    deg_r F_j <= p-j,   deg_r G_j <= q-j   (all j>=0).

Indeed a monomial r^i w^j of F has i+j<=p, and the top w-row of F^top is
the k=0 term. So the chart determinant identity J_(r,w)(F,G)=-kappa*w is a
FINITE system of 3m+3n rows w^0,...,w^(3m+3n-1), each a polynomial identity
in r of degree at most p+q-2-(row index). The (32,48) control (m=2, n=3,
lambda_0=c=1) has exactly these data: total degrees 8 and 12, leading forms
r^2(r-w)^6 and r^3(r-w)^9, w-degrees 6 and 9, top rows r^2 and -r^3, and
deg_r F_j<=8-j, deg_r G_j<=12-j (checker Part B). Its literal F_1 has
degree 7=p-1; the depression bound p-2 of the cusp lemma refers to the
depressed chart after r -> r-a(w)/p, which is not a literal-descent
statement.

In the Laurent coordinates (r,X), X=xy^2 (x=X(X-c)^2/r^2, y=r/(X-c)), the
pair has J_(r,X)(P,Q)=-kappa(X-c)/r^2, P is a polynomial in X and Laurent
in r with r-degree p and r-pole order exactly p/2=2m, every monomial r^e
X^a satisfies e+2a<=p, and the weighted-top form (wt r=1, wt X=2) is

    P^top_(r,X) = (r^2-lambda_0 X)^(3m) / r^(2m),   Q^top_(r,X) = (r^2-lambda_0 X)^(3n) / r^(2n)

(checker Part C on the control: weighted degree 8, top form (r^2-X)^6/r^4,
pole order 4). The face alone is not a Laurent polynomial in (r,X); the
descent cancellation is needed, so this statement is about P in A, not
about the face.

## 3. Descent pins the top rows (PROVED HERE, elementary)

The weight -h part of F is w^h phi_h(rw) with phi_h divisible by (t+c)^ceil(h/2)
(descent). The top row F_(3m) w^(3m) has weight m-3m=-2m. The weight -2m
slice is phi_(2m)(t)=sum_(i<=m) [r^i w^(i+2m)]F t^i, a polynomial of degree
m with leading coefficient (-lambda_0)^(3m), divisible by (t+c)^m; hence
phi_(2m)(t)=(-lambda_0)^(3m)(t+c)^m, and the coefficients [r^i]F_(i+2m) are
FORCED for all i<=m:

    [r^i] F_(2m+i) = (-lambda_0)^(3m) C(m,i) c^(m-i),   0<=i<=m.

In particular F_(2m)(0)=(-lambda_0)^(3m) c^m != 0 and [r^(m-1)]F_(3m-1)=(-lambda_0)^(3m) m c.
The control shows the m=2 instance (checker Part B, weight -4 slice
divisible by (t+1)^2). The same holds for G with n.

## 4. Top-down proportionality of rows (PROVED HERE)

With F_(3m)=alpha r^m, G_(3n)=beta r^n (alpha=(-lambda_0)^(3m),
beta=(-lambda_0)^(3n)), the row w^(3m+3n-1) of the determinant vanishes
identically, and the row w^(3m+3n-2) reads

    (3n-1)F_(3m)' G_(3n-1) - 3m F_(3m) G_(3n-1)' + 3n F_(3m-1)' G_(3n) - (3m-1) F_(3m-1) G_(3n)' = 0.

Since deg_r F_(3m-1)<=m+1 and deg_r G_(3n-1)<=n+1 (section 2), and the
weight bounds allow only r^(m-1), r^m, r^(m+1) in F_(3m-1) (weights
-2m,-2m+1,-2m+2; lower powers would have weight below -2m, impossible
because the monomials of P have 2a-b>=-2m... precisely, b<=3p... the
minimal weight of F is -2m, the weight of the top row), the row forces

    G_(3n-1) = (n beta/(m alpha)) r^(n-m) F_(3m-1)

and this is the unique solution (checker Part D for (m,n)=(2,3),(2,7),(3,5)).
Descending row by row, each G_(3n-k) is determined by F_(3m-k) and the
earlier rows up to the kernel of the operator 3m alpha r^m d/dr - j alpha m r^(m-1)
on polynomials, i.e. up to a multiple of r^(j/3) when 3 divides j. This is
the top-down (opposite-end) recursion; the cusp lives in the bottom rows
w^0, w^1. The complete system couples both ends through finitely many
rows: 3m+3n rows, with F_0 monic of degree p, F_1,...,F_(3m) of degrees
<=p-j, the forced top slice of section 3, and the descent conditions (D)
of descent-versus-boundary-cusp.md on every negative-weight slice.

## 5. Critical points of F are Case-B cusps (PROVED HERE)

grad F=0 at (r0,w0) forces J=-kappa w0=0, so w0=0, and then
F_r(r0,0)=f'(r0)=0, F_w(r0,0)=F_1(r0)=0. By the local cusp lemma
(F_1=LU with L(a)!=0 at a root a of d) this happens exactly at the cusps
with h_1=h+1>h_2=h (Case B). There the fibre F=f(a) has an ordinary node
at (a,0) (quadratic part c_2 t w + c_3 w^2 with c_2=F_1'(a)!=0), while at a
Case-A cusp (h_1=h) the fibre is smooth and tangent to E with contact
order h+1, and G restricted to it has ramification index h+2 there. On
every fibre F=s, the critical points of G|_(F=s) are exactly the points of
E on the fibre, with ramification index equal to the local degree of
(F,G) there (2 at fold points, h+2 at a cusp of order h). This is the
fibrewise form of the cusp problem: for generic s the p points of E on the
fibre are simple critical points of G|_(F=s); at s=f(a) the E-ramification
of G|_(F=s) totals p+h-h_1 in {p, p-1}.

## 6. What is new for the cusp problem and what is not

New: finite depth (3m, 3n), the leading forms H^m, H^n with H=r(r-lambda_0 w)^3,
the forced top slice, the row degree bounds p-j, and the top-down
recursion, all conditional on the corner theorem. The finite-row hostile
family of the max branch needs depth N+2 with N<=(p-3)/2 to respect
deg_r F_(N+2)<=p-N-2, so it still exists inside these bounds and still
shows that rows w^0..w^(N+1) alone do not kill L; a proof must use the
full finite system including the forced top rows. Not new and not
claimed: any exclusion of cusps. The smallest d=4 case not covered by
the published degree bounds (Nguyen 2025: no counterexample of degree at
most 104) is (m,n)=(2,7), degrees (32,112): F has w-degree 6 and G
w-degree 21, so the cusp question there is a finite algebraic system in
the coefficients of F_0..F_6 and G_0..G_21.

## 7. The system covers both surviving d=4 charts (PROVED HERE, elementary)

The g=2 Type I model with a=0 (`g2-delta2-higher-root-reduction.md`
section 4 and `type-one-pole-exclusion-moving-chart.md`, the latter now
audited) uses the identical chart r=xy^3-cy, w=1/y, x=cw^2+rw^3 with
c!=0, and its literal transforms F,G lie in C[r,w], are monic in r of
degrees p,q and satisfy J_(r,w)(F,G)=-kappa*w; the a!=0 stratum is
excluded. The descent ring is the same A, and the corner theorem applies
to any actual Keller pair in the (1,3) chart at d=4 regardless of the
active gcd (for Type I, [x^p]P=y^(3p) holds automatically). Hence the
finite row system of section 2, and any inconsistency proof for it, apply
verbatim to the g=2 Type I chart: emptiness of the d=4 chart system for all
(m,n) would exclude gcd(deg P,deg Q)=16 for the degree-sum-minimal
counterexample in both surviving strata, without any cusp analysis. The
g=2 structure P=R^(p/2)+lower is additional information the system does
not need.

## 8. Controller working note: the square-root normal form (PROVED HERE, elementary)

For the certified m=2 shape A=-rw^3+A_2 w^2+A_1 w+A_0, B=U+Kw+rWw^2 one has
identically

    F = A^2+B = (A - W/(2w))^2 + E,   E = E_1 w + E_0 + W A_0 w^(-1) - (W^2/4) w^(-2),
    E_1 = K + W A_2,   E_0 = U + W A_1,

so F is the square of a Laurent polynomial with a single negative term up
to a remainder of w-degree at most one. Reading the two audited endgames
in these variables: the (2,3) certificate ends with W=z constant, E_1=0,
A_0=0 (after the shift v=w-L) and A=-rv^3-v^2+Tv, B=z(rv^2+v-T/2), where
the last row says 3T^2-2zr is constant, an ODE on T whose solutions are
square roots, never polynomials; the (2,5) certificate ends with W=z
constant, E_1=0 (K=-A_2 z after its shift) and A_0 a nonzero constant,
the last identities again being ODE-type constraints on the coefficient
functions with no polynomial solution. So in both cases the obstruction is
polynomiality in r of one forced coefficient function, and the endgame is
"W constant and E_1=0". The tail coefficients tau_1, tau_2, tau_3 of
{F^(n/2)}_- for n=3,5,7 are computed in `check_square_root_normal_form.py`
in the variables (W,E_1,E_0,A_2,A_1,A_0): they are polynomials of degree
n-2 (n=3: 2; n=5: 3; n=7: 4) in E_1, with E_1-free parts such as
tau_1^(3) = 3Wr^3(A_1W-2E_0)/8 and tau_2^(3) = -3A_0W^2r^3/8. The uniform
target for (2,n) is therefore the pair of conjectures (i) rows 4..0 force
W constant and E_1=0 for every n, and (ii) the residual constraints on
(A_2,A_1,A_0,E_0) then have no polynomial solution for kappa!=0, uniformly
in n. Neither is proved here.

*Correction (14 September, from the review of the uniform (2,n) proof):
E_1=K+WA_2=rY identically, before and after the shift w_old=w+r. The
uniform proof (`uniform-two-n-emptiness-author-proof.md`, now audited)
establishes conjecture (i)'s "W constant" half for every odd n and does
NOT establish "E_1=0": Y_0 remains free to the end, and no shift
w->w+mu r removes rY_0. "E_1=0" holds in the fixed-n certificates only in
their own r-dependent coordinates. The uniform mechanism is instead: A
linear in r, F quadratic in r, the rational completion F=s^2+D with
s=Mr+T, the residue condition on 1/M^2 forcing a triple root, and pole
orders. H2 and H3 should generalize that shape (see
`s-coordinate-reduction.md`), not "W constant and E_1=0".*

