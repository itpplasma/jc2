# H2(ii) uniform in j

Reviewed 14 September (GPT Luna, max effort; log `controller-uniform/reviews/h2ii-uniform-fable.md`): CONDITIONAL-PASS under r-collapse, the audited inputs and (Res_j) for every j: sections 1-2 (tied form, torus grading, variation identity, columns) PROVED IN FULL, section 3 conditional on the corrected Proposition 3.3 of the equality-endgame note, section 4's norm identities and positivity inequalities PROVE (Piv_j) for every j >= 2 (not an extrapolation), section 6 the fixed j = 2, 3 systems; (Res_j) for all j UNSUPPORTED, smallest open case j = 4, (9,13) (the header's "j >= 4" is corrected to j >= 4 at integration). Status after review: (Piv_j) PROVED HERE for every j; A5 uniform = (Res_j).: (Piv_j) proved in closed form, (Res_j) the remaining gap

14 September 2026 (Fable worker, packet h2ii-family-uniform, last rung; branch off `chris`).
Status of the terminal claim: **CONDITIONAL on (Res_j)** for every j >= 2, with the first
gap named in section 7; **(Piv_j) is AUTHOR PROOF for every j >= 2 at both roots** (sections
2-4: the linearization of the next-order system at the tied configuration in closed form, the
pivot minors as explicit polynomials in x with coefficients in Q(j), their norms over the root
field factored in j and e, none vanishing). (Res_j) stays a fixed-j computation: verified here
with an own oracle at j = 2, 3 (both roots); at j = 4 the elimination and the free set are
verified but the residue decision did not finish inside the 10-minute tier (section 6); no
closed form, no uniform argument. Nothing is promoted; r-collapse, B>20 and JC2 stay OPEN. Checker
`check_h2ii_family_uniform_fable.py` (own construction from the definitions, 41 checks, 5.6 s).

```
TERMINAL CLAIM: for every j >= 2, at both roots x of c_4(nu;1,x), nu = (3j+1)/(2j+1): (Piv_j) and
  (Res_j) of h2ii-family-equality-endgame-opus-20260914.md Theorem 4.3 hold; hence under r-collapse
  the residual system at (2j+1, 3j+1) has no solution with kappa != 0.
ESTABLISHED (cited with section): h2ii-general-m-endgame-opus-20260914.md (reviewed) secs 3, 4, 6
  (rows (3.1)-(3.2), Lemma 4.2, Key Lemma 4.5, integrality bridge, Theorem 6.2: theta = 0,
  T_0 = N, lambda = 1/j, tie {1, j+1}, x a root of c_4); h2ii-family-equality-endgame-opus-
  20260914.md (reviewed CONDITIONAL-PASS, integrated) secs 1-4: Lemma 2.1 (D_i in C[1/v]), the
  scaled grading and Proposition 3.3 (the degree bookkeeping), Definition (Res_j) over every
  surviving post-pivot constraint, Theorem 4.3 (reduction to (Piv_j) + (Res_j));
  finite-moment-coordinates-all-m.md sec. 2 ((3)-(5)). r-collapse is a hypothesis throughout.
FIRST GAP: (Res_j) for j >= 4: the 2j-1 homogeneous constraints R_e (one per scaled degree
  e = 2j+2..4j, weighted homogeneous of weight e in the free modes c_(3j), .., c_(2j+2), c_(2j) of
  weights 1, .., j-1, j+1) have no common zero off {P_1 = 0}. No closed form of the R_e exists
  here; they are dense (section 6), their lowest-order terms are quadratic, no triangular
  structure. Smallest j at which the gap bites: j = 4, (m,n) = (9,13) ((Res_4) undecided here).
FALSIFIER: a j with a common zero of the R_e and P_1 != 0 (a candidate residual solution under
  r-collapse; none at j = 2, 3; j = 4 undecided); a pivot norm N(j,e) of section 4 vanishing at an admissible
  (j,e) (none: every factor is listed); the controls of section 9.
FORBIDDEN INFERENCES: "(Res_j) verified for j <= 4" as the proof (it is a fixed-j computation);
  dropping a lower mode, an integration constant or a root; Groebner bases over Q; any Laurent-in-s
  step; using r-collapse as proved; the cascade stalls as anything but controls; a perfect-power
  step without J = -kappa(r+w), F_m = M^m, gcd(m,n) = 1 (none is taken here).
CHECK: check_h2ii_family_uniform_fable.py: P1 construction and leading order; P2 the closed-form
  linearization against every linear coefficient of the direct system (generic x, j = 2, 3;
  tier 2: 4); P3 the constant-translation kernel identity symbolic in j; P4 the pivot norms
  (numeric j = 2..8 in tier 1, symbolic in j and e in tier 2); P5 own graded elimination and
  residue decision at j = 2, 3 (tier 2: j = 4), both roots, the contradiction; P6 controls.
```

Notation as in the two reviewed notes: m = 2j+1, n = 3j+1, nu = n/m, v = w - alpha, u = 1/s,
F = s^m + sum_(i<=m-2) D_i s^i, Phi(u) = 1 + sum_i D_i u^(m-i) = u^m F, I_i = Res_s(G F_s F^(-i/m))
:= [s^-1] (G F_s F^(-i/m)) with everything expanded in u, G = sum_k c_k [F^(k/m)]_+ (all k < n
with m not | k, c_n = 1). After Theorem 6.2 and Lemma 2.1 the unknowns are the Laurent
coefficients d_(i,p) of section 2 of the equality-endgame note, alpha, H, kappa, the modes, the
constants a_i, and delta := d_(j+1,-1) != 0, x := d_(1,-2)/delta^2 a root of c_4(nu; 1, x).

## 1. The tied configuration and the torus action

The tied configuration is F_0 = s^m + delta v^-1 s^(j+1) + x delta^2 v^-2 s, i.e.

    Phi_0(u) = 1 + t + x t^2,   t := delta u^j / v,

a polynomial in the single variable t. Write b_r(a) := [t^r] (1 + t + x t^2)^a, so that

    b_r(a) = sum_(p=0)^(floor r/2) C(a, r-p) C(r-p, p) x^p,      b_0 = 1, b_1(a) = a,
    b_2(a) = C(a,2) + a x,   b_3(a) = C(a,3) + a(a-1) x,   b_4(a) = C(a,4) + 3 C(a,3) x + C(a,2) x^2.

In particular c_4(nu; 1, x) = b_4(nu) (the leading equation of Theorem 6.2), and for any exponent
a, F_0^a = s^(ma) sum_r b_r(a) delta^r v^-r s^(-jr): the u-exponents of F_0^a are multiples of j.

**Lemma 1.1 (the scaled degree is a torus weight).** Under s -> lambda s, v -> lambda^-j v,
d_(i,p) -> lambda^((m-i)+jp) d_(i,p), c_k -> lambda^(n-k) c_k, H -> lambda H, alpha -> lambda^(j+1)
alpha, a_i -> lambda^(n+m-i) a_i, delta, x, kappa fixed: F -> lambda^m F, G -> lambda^n G,
I_i -> lambda^(n+m-i) I_i, and [v^-q] I_i -> lambda^((n+m-i)-jq) [v^-q] I_i. The rows and the
descent condition are homogeneous except for the three source terms kappa/3 (at [v^-3] I_1,
degree 0 in an equation of degree 2j+1), -alpha kappa/2 ([v^-2] I_1, degree j+1 in degree 3j+1)
and -kappa ([v^-1] I_1, degree 0 in degree 4j+1).

Proof. F_0 is invariant up to lambda^m by inspection (s^m, v^-1 s^(j+1), v^-2 s all scale as
lambda^m), and d_(i,p) v^p s^i scales as lambda^(m) iff d_(i,p) has weight (m-i)+jp; the rest is
the reviewed Lemma 3.1 of the equality-endgame note in this language, with the review's third
source term. QED

Consequently the coefficient of a new unknown of degree e in an equation of degree e is of degree
0: a function of (delta, x) alone, i.e. the linearization of the system at the tied configuration
with G_0 = [F_0^(n/m)]_+ (all lower modes vanish at degree 0). By weight homogeneity in delta,
delta = 1 is taken in every closed form below and restored by wt(d_(i,p)) = m-i, wt(c_k) = n-k.

## 2. The linearization at the tied configuration in closed form (all j)

**Lemma 2.1 (variation of a moment).** For any F (monic of degree m in s, no s^(m-1) term) and
G, and any variation (dF, dG) with dF a polynomial in s of degree <= m-2 and dG = [dS]_+,

    dI_i = Res_s(dG F_s F^(-i/m)) - Res_s(dF G_s F^(-i/m)).

Proof. dI_i = Res(dG F_s F^(-i/m)) + Res(G dF_s F^(-i/m)) - (i/m) Res(G F_s F^(-i/m-1) dF). In the
middle term integrate by parts in s (the integrand G dF F^(-i/m) is a Laurent series in u with
integer exponents, so the residue of its s-derivative is zero): Res(G dF_s F^(-i/m)) =
-Res(dF (G_s F^(-i/m) - (i/m) G F_s F^(-i/m-1))); the last terms cancel. QED

**Proposition 2.2 (the mode columns).** At the tied configuration (delta = 1) the coefficient of
c_k (k < n, m not | k) in [v^-q] I_i is nonzero only for q = (k+m-i)/j an integer, and then

    C(k,i) = (m/(m-i)) sum_(r=0)^(floor k/j) (jr - k) b_r(k/m) b_(q-r)((m-i)/m).

Proof. dG = [F_0^(k/m)]_+ = sum_(r <= k/j) b_r(k/m) v^-r s^(k-jr), and F_(0,s) F_0^(-i/m) =
(m/(m-i)) d/ds F_0^((m-i)/m) = (m/(m-i)) sum_(r') (m-i-jr') b_(r')((m-i)/m) v^(-r') s^(m-i-jr'-1);
the product has [s^-1] exactly when j(r+r') = k+m-i, and m-i-jr' = jr-k there. The second term
of Lemma 2.1 is absent (dF = 0). The sum is finite: on the family k <= 3j, so r <= 3. QED

(The complementary tail sum over r > k/j equals minus the same quantity, since
sum_r (jr-k) b_r(k/m) t^r = -k Lambda(t) Phi_0^(k/m-1) with Lambda := Phi_0 - (j/m) t Phi_0',
and [t^q] Lambda Phi_0^(jq/m - 1) = b_q(jq/m)(1 - jq/(jq)) = 0: this is Res_s of an exact
derivative, the identity behind (5) of finite-moment-coordinates-all-m.md.)

**Proposition 2.3 (the Laurent-coefficient columns).** At the tied configuration the coefficient
of d_(i',p') in [v^-q] I_i is nonzero only for q = q_0 - p' with q_0 := (n+i'-i)/j an integer
(i.e. i = i'+1 mod j), and then it is independent of p':

    D(i',i) = sum_(r=4)^(q_0) (n-jr) b_r(nu) b_(q_0-r)(-i/m)
              - (n/(m-i)) sum_(r=r_0)^(q_0) (j(r-1)-i') b_r(nu-1) b_(q_0-r)((m-i)/m),
    r_0 := 2 + floor((i'-1)/j)   (r_0 = 1 for i' = 0, 2 for 1 <= i' <= j, 3 for j+1 <= i' <= 2j).

Proof. Take dF = v^(p') s^(i'), the top mode only (c_k = 0 at degree 0), so with T_0 :=
F_0^(nu) - G_0 (the tail, r >= 4 since n/j = 3 + 1/j), G_0 = F_0^nu - T_0, G_(0,s) = nu F_0^(nu-1)
F_(0,s) - T_(0,s), and dG = nu F_0^(nu-1) dF - dT with dT the tail of nu F_0^(nu-1) dF. Lemma 2.1
gives dI_i = -Res(dT F_(0,s) F_0^(-i/m)) + Res(dF T_(0,s) F_0^(-i/m)) (the two nu-terms cancel).
Second term: T_(0,s) = sum_(r>=4) (n-jr) b_r(nu) v^-r s^(n-jr-1) and F_0^(-i/m) = s^-i sum b_(r'')
(-i/m) v^(-r'') s^(-jr''); [s^-1] needs j(r+r'') = n+i'-i. First term: dT = nu v^(p') sum_(r: jr >
j+i'-1) b_r(nu-1) v^-r s^(j+i'-jr) (n - m = j), F_(0,s) F_0^(-i/m) as in 2.2; [s^-1] needs
j(r+r') = n+i'-i and then m-i-jr' = j(r-1)-i'; nu m = n. Both terms carry v^(p'-q_0). QED

**Consequences used below.** (a) On the family q_0 in {2,3,4,5} and q in {1,..,5}: every column
is a polynomial in x of degree <= 2 with coefficients in Q(j) (through nu, k/m, i/m), computed by
finitely many b_r with r <= 5. (b) The H column is -kappa/5 at [v^-5] I_1 and the alpha column
-kappa/4 at [v^-4] I_1 (from the right-hand side b), with kappa = kappa_0 delta^5, kappa_0 :=
5 [v^-5] I_2 = 5 C(n,2) (Proposition 2.2 with k = n, q = 5, r <= 3); the descent columns are
[v^-2] F_0: d_(0,-2) + x H, [v^-1] F_0: d_(0,-1) + x alpha (from D_1 N = (x v^-2 + ..)(-v^2 +
alpha v + H)). (c) Constant translation: F -> F + eps, S unchanged, requires c_j -> c_j - nu eps
(the reviewed note's transformation read in the other direction), so (d_(0,0), c_j) = (1, -nu) is
in the kernel of every linearized row: D(0,i) = nu C(j,i) for i = 1 (q_0 = 3) and i = j+1
(q_0 = 2), an identity in j and x (P3); the d_(0,0) column is D(0,i) by the p'-independence.

Checker P2: the closed forms equal every linear coefficient of the system built from the
definitions, for generic x, at all 264 pairs (j = 2) and 558 pairs (j = 3); tier 2 adds j = 4.

## 3. The degree blocks

The equations of scaled degree e are [v^-q] I_i with (n+m-i) - jq = e, 1 <= i <= 2j, q >= 1
(q = 0 rows carry the a_i and are pivots for them; positive powers are absent by Lemma 2.1),
i.e. i = 2 - e mod j, two rows i_1 in [1, j], i_2 = i_1 + j with q_2 = q_1 - 1, plus the descent
rows at e = 1, j+1. The new unknowns of degree e (Proposition 3.3 of the equality-endgame note,
re-derived from the weights of Lemma 1.1): d_(j+1-e,-1) (1 <= e <= j+1; d_(0,-2) at e = 1),
d_(2j+1-e,0) (2 <= e <= 2j), c_(n-e) (1 <= e <= 3j, e != j), H (e = 1), alpha (e = j+1),
a_(5j+2-e) (e >= 3j+2). With Propositions 2.2-2.3 the linear parts are (delta = 1, rows in the
order [v^-q] I_(i_1), [v^-q+1] I_(i_2), descent):

    e = 1      cols (d_(0,-2), d_(j,-1), H | c_(3j)):  [D(0,1) D(j,1) -kappa_0/5 | C(3j,1)],
               [D(0,j+1) D(j,j+1) 0 | C(3j,j+1)], [1 0 x | 0]                (3 rows, 4 cols)
    2<=e<=j-1  cols (d_(j+1-e,-1), d_(2j+1-e,0) | c_(n-e)), rows I_(j+2-e), I_(2j+2-e)  (2, 3)
    e = j      cols (d_(1,-1), d_(j+1,0)), rows [v^-4] I_2, [v^-3] I_(j+2)               (2, 2)
    e = j+1    cols (d_(0,-1), d_(j,0), alpha | c_(2j)): as e = 1 with -kappa_0/4         (3, 4)
    j+2<=e<=2j cols (d_(2j+1-e,0), c_(n-e)), rows I_(2j+2-e), I_(3j+2-e)                (2, 2)
    e = 2j+1   cols (c_j), rows [v^-3] I_1 (inhomogeneous, never a pivot), [v^-2] I_(j+1) (2, 1)
    2j+2<=e<=3j cols (c_(n-e)), rows [v^-2] I_(3j+2-e), [v^-1] I_(4j+2-e)                (2, 1)
    e = 3j+1   no unknown; rows [v^-1] I_(j+1), [v^-2] I_1 (the -alpha kappa/2 row)     (2, 0)
    3j+2<=e<=4j+1  cols (a_(5j+2-e)), rows [v^0] I_(5j+2-e) (pivot, coefficient -1), [v^-1] I_(4j+2-e)
    e >= 4j+2  cols (a_(5j+2-e)), one row each.

(Piv_j) is the statement that in every block the columns other than the mode column marked
"| c" are linearly independent (so that exactly c_(3j), .., c_(2j+2), c_(2j) are free and every
other unknown is solved), and that in the blocks 2j+2 <= e <= 3j the single column is nonzero.
The constraint at degree e is the cokernel of the block (the left-kernel combination of the
rows' remainders); at 2j+2 <= e <= 3j it is a combination of BOTH rows in general (the review's
correction to (Res_j): at (j,x) = (2,1/5) the [v^-2] I_2 coefficient vanishes and the
combination is that row alone).

## 4. (Piv_j) for every j >= 2: the norms of the pivot minors

Let M_e be the square minor named in section 3 (columns without the free mode), a polynomial in
x with coefficients in Q(j) (and Q(j,e) in the two e-dependent blocks). Reduce modulo the
quadratic c_4 = c_2 x^2 + c_1 x + c_0 (coefficients in Q(j), taken as the numerator of b_4(nu)):
M_e = A x + B mod c_4, and put N_e := c_2 B^2 - c_1 A B + c_0 A^2 = A^2 c_4(-B/A). Then M_e
vanishes at a root of c_4 iff N_e = 0 (the two roots are distinct: disc c_4 != 0 by the reviewed
Theorem 6.2). Computed from Propositions 2.2-2.3 by exact rational arithmetic in x, j, e (P4,
tier 2 symbolic; tier 1 exact at j = 2..8 for every admissible e up to the normalization):

    e = 1:          N = -(49/4) j^5 (j+1)^4 (2j+1)^2 (3j+1)^5 (3j+2)^2 (4j+1)
    2 <= e <= j:    N = -3 j^5 (j+1)^3 (2j+1)^2 (3j+1)^5 (3j+2) (4j+1)   (M_e is independent of e)
    e = j+1:        N = -9 j^5 (j+1)^4 (2j+1)^2 (3j+1)^5 (3j+2)^2 (4j+1)
    j+2 <= e <= 2j: N = -4 j^3 (j+1) (2j+1)^2 (3j+1)^3 (e-3j-1)^2 (e-2j-1)^2 ((e-4j-4)^2 - 12(j+1))
    e = 2j+1:       N = -4 j^3 (j+1) (2j+1)^6 (3j+1)     (M = C(j,j+1) = -j((4j+2)x - j - 1)/(2(2j+1)))
    2j+2 <= e <= 3j: the column is (C(n-e, i_1), C(n-e, i_2)) with
                    C(n-e, i_2) = -(n-e) = e - 3j - 1 != 0   (in [v^-1] I_(i_2)),
                    C(n-e, i_1) = (e-3j-1)(e + (4j+2) x - 3j - 2)/(2(2j+1))   (in [v^-2] I_(i_1)).

**Theorem 4.1 ((Piv_j), AUTHOR PROOF).** For every j >= 2 and both roots x of c_4(nu; 1, x),
every pivot minor of section 3 is nonzero; the free parameters of the graded elimination are
exactly c_(3j), ..., c_(2j+2), c_(2j), and every solved unknown is a weighted homogeneous
polynomial in them vanishing at c = 0.

Proof. The factors j, j+1, 2j+1, 3j+1, 3j+2, 4j+1 are positive for j >= 2. In the block
j+2 <= e <= 2j: e - 3j - 1 <= -j - 1 < 0 and e - 2j - 1 <= -1 < 0; and (4j+4-e)^2 >= (2j+4)^2 =
4j^2 + 16j + 16 > 12j + 12, so (e-4j-4)^2 - 12(j+1) > 0. In the block 2j+2 <= e <= 3j:
e - 3j - 1 <= -1. Hence every N_e != 0 and every column is nonzero, so the minors are
invertible over the root field Q(x). The rest (the free set, homogeneity, vanishing at c = 0)
is Proposition 3.3(a) of the equality-endgame note, whose only hypothesis was these
nonvanishings. QED

Remarks. (i) The minor at 2 <= e <= j-1 equals the minor at e = j: the two rows I_(j+2-e),
I_(2j+2-e) and the columns d_(j+1-e,-1), d_(2j+1-e,0) shift together (i' - i = -1 and j-1 in
both rows), and Propositions 2.2-2.3 depend on (i', i) only through q_0 and r_0, which are
constant along the block. (ii) At 2j+2 <= e <= 3j the natural pivot is the residue row
[v^-1] I_(i_2) (coefficient -(n-e), the polynomial part [F_0^((n-e)/m)]_+ being the single
monomial s^(n-e)); the reviewed anomaly at (2, 1/5), where [v^-1] I_4 became the pivot and
[v^-2] I_2 the constraint, is the zero x = (3j+2-e)/(4j+2) of the other column at (j,e) = (2,6).
For j >= 3 that zero is a rational number in (0, 1/2), and whether it is a root of c_4 is
irrelevant: the rank is 1 in every case because C(n-e, i_2) != 0.
(iii) No perfect-power step occurs in this section: it is linear algebra over Q(x).

## 5. What is proved, and the reduction

**Theorem 5.1 (CONDITIONAL on (Res_j)).** Let j >= 2 and assume r-collapse and the audited
inputs. If (Res_j) holds at both roots of c_4(nu; 1, x), then the residual system at (2j+1, 3j+1)
has no solution with kappa != 0.

Proof. Theorem 4.3 of the equality-endgame note needs (Piv_j) and (Res_j); Theorem 4.1
supplies (Piv_j) for every j. QED

So the uniform terminal claim is reduced to a single fixed-j property, and the shape of the
remaining problem is exact: for each j, the j free modes gamma = (c_(3j), .., c_(2j+2), c_(2j))
with weights (1, .., j-1, j+1), the 2j-1 weighted homogeneous constraints R_e of weights
e = 2j+2, .., 4j (one per degree, the cokernels of section 3), the extra constraint [v^-2] I_1
(weight 3j+1 plus the -alpha kappa/2 source, unused), and the source row [v^-3] I_1: P_1(gamma)
delta^(1/j) = kappa/3 with P_1 of weight 2j+1. (Res_j): V(R_(2j+2), .., R_(4j)) is contained in
V(P_1). All R_e and P_1 are explicit polynomials with coefficients in Q(x); they are the
remainders of the rows after the substitution of the solved unknowns, and every solved unknown
is itself an explicit polynomial in gamma by Theorem 4.1. What is missing is only a closed
form in j of these nonlinear remainders, or an argument that avoids it.

## 6. (Res_j) at j = 2, 3, 4 with an own oracle, and the structure of the R_e

Own elimination (checker P5: linear pivots over Q(sqrt disc), delta = 1): at j = 2 the reviewed
(5,7) forms are reproduced exactly at both roots (e.g. [v^-2] I_2 = 16 c_6^3 (539 c_4 -
338 c_6^3)/84035 and [v^-1] I_3 = -32 c_6^4 (343 c_4 - 230 c_6^3)/117649 at x = 1/5), with the
surviving locus {c_6 = 0} at x = 1/5 and only the trivial zero at x = 2/5; at j = 3 (x =
(6 +- sqrt 3)/21) the free set is (c_9, c_8, c_6), 23 unknowns solved, the five forms of weights
8..12 plus [v^-2] I_1, and the weighted chart split (c_9 = 1; c_9 = 0, c_8 = 1; c_9 = c_8 = 0,
c_6 = 1) gives gcd 1, gcd 1, nonzero constant: only gamma = 0, where [v^-3] I_1 - kappa/3 =
-kappa/3. At j = 4 (x = 5/18 -+ sqrt 15/54, kappa = (715 -+ 325 sqrt 15 /3)/19683 delta^5) the
elimination gives the free set (c_12, c_11, c_10, c_8) and 30 solved unknowns as Theorem 4.1
predicts (11 s per root); the residue decision (4 modes, 7 forms over Q(sqrt 15)) did not
finish by the resultant chain within the 10-minute tier in two runs (the full pairwise chain and
a chain keeping the three shortest polynomials per stage); (Res_4) is therefore NOT verified
here. The checker's tier 2 runs the j = 4 elimination and attempts the decision only with
`--decide4`; a cluster run or a different elimination order is the next step, evidence only.

Structure (P5 data, j = 3): the R_e are dense. R_8 ([v^-1] I_6) has all 8 monomials of weight 8
except c_6^2; R_9 ([v^-1] I_5) is divisible by c_9 (parity: weights 2 and 4 are even, so odd
weight forces an odd power of c_9), and otherwise every monomial of weight 9 appears; R_10, R_11,
R_12 likewise (12, 12, 16 monomials). There is no linear term (the smallest constraint weight
2j+2 exceeds every mode weight), no c_(3j)-adic filtration beyond parity, and the c_6-factors of
the (5,7) forms at x = 1/5 are a feature of that point (the zero of C(1, 2) at x = 1/5,
Remark (ii)), not of the family. The lowest-order part of R_(2j+2) is quadratic (c_(2j)^2 and
c_(2j) c_(3j) c_(2j+2)-type terms); a triangular induction in the style of the Key Lemma, as
hoped in section 8 of the equality-endgame note, is not available: the R_e have no linear part
in the modes at all.

## 7. First gap

(Res_j) for j >= 4, i.e. the smallest open member is (9, 13): the 2j-1 constraints R_e of
section 5 have no common zero off {P_1 = 0}. It is a statement about explicit polynomials whose
coefficients are computable for each j by the closed forms of section 2 and the elimination of
section 3, but for which no formula in j is known here. A uniform proof would need either a
closed form of the nonlinear remainders (second- and higher-order perturbation theory of the
moments at the tied configuration, organized by the torus weights of Lemma 1.1), or an
argument that a solution of the homogeneous system (all rows except the three source
coefficients of I_1) is forced to be the tied configuration itself, e.g. through a symmetry of
the residual system that accounts for the free modes (no such symmetry was found: the only
one used is the constant translation, which is what removes d_(0,0)). Not attempted beyond
j = 3: the first unsupported inference for general j is exactly "V(R_(2j+2), .., R_(4j)) is
contained in V(P_1)". Everything before it is proved above for every j >= 2.

## 8. Predictions and results

Stated before each computation and matched unless noted: the construction reproduces kappa =
7 delta^5/625, 42 delta^5/625 and [v^-4] I_(j+2) = -m delta^4 c_4 (matched, the factor -m was
not predicted); the closed forms of Propositions 2.2-2.3 match every linear coefficient of the
direct system for generic x (matched, 264 + 558 pairs, first run); the resultants of the pivot
minors with c_4 factor into linear factors in j with no admissible zero (matched; the
e-independence of the 2 <= e <= j block and the quadratic factor (e-4j-4)^2 - 12(j+1) were not
predicted); the constant-translation direction is (d_(0,0), c_j) = (1, +nu) (WRONG: the identity
failed symbolically; the correct direction is (1, -nu), since S' = S requires c_j' = c_j - nu eps;
with the sign corrected the identity holds in j and x); the j = 4 build takes under 30 s (0.8 s);
the own elimination reproduces the (5,7) and (7,10) results (matched); the residue decision at
j = 4 finishes in the 10-minute tier (WRONG: it did not, in two attempts; (Res_4) is open here); a tier-1 checker under one
minute (5.5 s after moving the symbolic minors to tier 2: the symbolic e-dependent determinant
takes 62 s). Not predicted: the pivot in the block 2j+2 <= e <= 3j is always the residue row
[v^-1] I_(i_2) with the coefficient -(n-e), and the reviewed anomaly at (2, 1/5) is the zero
x = (3j+2-e)/(4j+2) of the other column.

## 9. Controls

- Abhyankar (1,0), C = x^2 y (y+1)^3, D = x y (y+1), J(C,D) = C (P6): no perfect-power step is
  taken in this note (sections 2-4 are residue calculus and linear algebra over Q(x)); the only
  such steps upstream (Lemma 4.4 inside Key Lemma 4.5, used by Theorem 6.2 and Lemma 2.1 of the
  reviewed notes) use J = -kappa(r+w), F_m = M^m and gcd(m,n) = 1 visibly. The control never
  reaches the shifted chart.
- Jacobian-zero composition (kappa = 0): the leading row [v^-5] I_2 = kappa/5 forces delta = 0
  (P6), no tied configuration exists, Theorems 4.1 and 5.1 assert nothing; the pivots of
  section 4 are kappa-independent except the H and alpha columns (-kappa_0/5, -kappa_0/4), and
  the norms at e = 1, j+1 contain kappa_0 through them, so at kappa = 0 the H and alpha pivots
  would be lost, as they must be (H, alpha are then free): the argument depends on kappa != 0
  exactly there and at the source row.
- Both roots: every norm is a norm over Q(x), so (Piv_j) holds at both roots simultaneously;
  the j = 2, 3 decisions are run at both roots. Lower modes: they are the free parameters (Lemma
  3.3 of the equality-endgame note); all are retained. Integration constants: the a_i are
  pivots of the q = 0 rows (coefficient -1), retained. The three cases H != 0, H = 0 != alpha,
  H = alpha = 0 are not split: H and alpha are solved unknowns (degrees 1 and j+1), and the
  argument does not use their values; ord I_1 is whatever the solved values give.
- Completion control f + alpha w, max's finite-row family, the (32,48) near-Keller control, the
  extreme-row control, the automorphisms P = x + y^n, Q = y + P^k: excluded before the residual
  system as in section 10 of the reviewed general-m note; nothing here changes their status.
- Cascade supersystems (Sonnet): not used, not even as a control here; the kappa/5 stall is the
  degree-0 row of section 3.

## 10. Checker

`check_h2ii_family_uniform_fable.py`, SymPy only, 41 checks, 5.5 s (tier 1). Own construction
of the next-order system from the definitions (moments as u-series with every mode, rows
integrated termwise, descent condition, pole caps, d_(0,0) = 0); P1 leading order against the
reviewed values; P2 the closed forms of section 2 against every linear coefficient of that
system for generic x; P3 the translation kernel identity symbolic in j; P4 the norms of
section 4 at j = 2..8 for every admissible e (exact rational arithmetic, up to the
normalization of c_4), the two symbolic column identities and the elementary inequality;
P5 own elimination and decision at j = 2, 3, both roots, the (5,7) forms reproduced, the
contradiction on every surviving locus; P6 controls. Tier 2 (`--full`, minutes): the five norm
identities symbolic in j and e (the author's run: e = 1, 2 <= e <= j, e = j+1 verified in the
checker; all five in the same code path in the exploratory run), P2 at j = 4, the j = 4
elimination and free set; `--decide4` attempts the (Res_4) decision (did not finish in 10
minutes in the author's runs). No Groebner basis, no msolve, no Laurent-in-s step.

Upstream: h2ii-general-m-endgame-opus-20260914.md (reviewed) secs 3, 4, 6;
h2ii-family-equality-endgame-opus-20260914.md (reviewed) secs 1-4, 8; finite-moment-
coordinates-all-m.md sec. 2. No claim on r-collapse, H2(i), B>20 or JC2.
