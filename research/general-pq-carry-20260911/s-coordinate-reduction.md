# The s-coordinate reduction: under r-collapse the residual system is m-1 equations in w

14 September 2026, controller. **PROVED HERE (elementary) for the reduction
itself, the integrability of the collapsed rows for m<=6, and the triple-root
consequence; checker `controller-uniform/check_s_coordinate_reduction.py`
(15 blocks, SymPy, symbolic D_j(w)).** The hypothesis "r-collapse" is stated
in section 1; it is proved for m=2 by the audited uniform proof and is OPEN
for m>=3. Nothing here changes a status; JC2 remains OPEN.

## 1. Setting and the hypothesis

Shifted d=4 chart (`chart-system-m3-reduction.md`, w_old=w+r): F,G in
C[r,w], total degrees 4m, 4n, gcd(m,n)=1, top forms (-rw^3)^m, (-rw^3)^n,
J_{r,w}(F,G) = -kappa(r+w), kappa!=0. Write F=sum_k F_k(w) r^k.

**Hypothesis (r-collapse).** deg_r F = m.

For m=2 this is the theorem "A linear in r, F quadratic in r" of
`uniform-two-n-emptiness-author-proof.md` (Lemma S and Lemma T at the
weights (3,2), (2,1), (3,1) and Lemma S at (1,0)); for m>=3 it is the
first half of H2 (section 4).

**Consequences of the hypothesis (proved here).** (a) F_m = M(w)^m with M a
cubic, M = -w^3+lower, and deg_r G = n with [r^n]G = c M^n: the top r-row of
the Jacobian is m F_m G_q' - q F_m' G_q = 0 for q=deg_r G, so G_q^m is a
constant multiple of F_m^q; every root multiplicity mu of F_m satisfies
m | q mu, hence, since deg G_q = 3q <= 4n-q gives q<=n and the top form
gives q>=n, q=n, gcd(m,n)=1 and m | mu; so F_m is an m-th power of a cubic
(deg F_m=3m from the top form) and G_n a multiple of its n-th power.
(b) With s = M r + T_0, T_0 = F_{m-1}/(m M^{m-1}) in C(w), the Tschirnhausen
form F = s^m + sum_{j<=m-2} D_j(w) s^j holds with D_j in C[w,1/M], and
G in C(w)[s] is a polynomial of degree n in s. (c) J_{r,w} = M J_{s,w}, and
-kappa(r+w) = -kappa((s-T_0)/M + w), so the required J_{s,w}(F,G) is
-kappa s/M^2 - kappa(w/M - T_0/M^2): only the s^1 and s^0 rows are nonzero.

## 2. The reduction (checked, block (1))

Expand F^{k/m} = s^k (1 + sum_j D_j s^{j-m})^{k/m} in C(w)((s^{-1})) and let
P_k = [F^{k/m}]_+ be its polynomial part in s, T = sum_{l>=1} t_l s^{-l} the
tail of S = sum_k c_k F^{k/m}.

**Lemma (high rows).** The s^i rows of J_{s,w}(F,G) with i>=m-1 vanish iff
G = sum_{k=0}^n c_k P_k with constants c_k in C. Proof: the s^{k+m-1} row of
J(F,G) for a G of s-degree k is m g_k' (no D_j term reaches it), so the top
coefficient is constant; subtract c_k P_k (which has all rows i>=m-1 zero,
since J(F,F^{k/m})=0 and the tail contributes only to rows i<=m-2, see
below) and descend. For m=2 the row s^1 is i=m-1 and receives the
inhomogeneity -kappa/M^2; there the s^0 coefficient g_0 is the rational
function H_0 with 2H_0' = -kappa/M^2 of the audited proof. For m>=3 both
inhomogeneous rows lie below m-1 and the lemma applies verbatim.

**Lemma (residual rows).** For G = sum_k c_k P_k, J_{s,w}(F,G) = -J_{s,w}(F,T)
and its rows are, for i = 0,...,m-2,

    [s^i] J_{s,w}(F,G) = -( m t'_{m-1-i} + sum_{j<=m-2, l=j-1-i>=1} ( j D_j t'_l + l D'_j t_l ) ),

all higher rows vanish (checked for (m,n) = (2,3), (2,5), (3,4), (3,5),
(3,7), (4,5), (4,7), (5,6) with the D_j symbolic functions). The residual
system is therefore the m-1 equations

    row i=m-2..2:  m t'_{m-1-i} + ... = 0,
    row i=1:       m t'_{m-2} + ... = kappa/M^2          (m>=3; for m=2 this is the H_0 row),
    row i=0:       m t'_{m-1} + ... = kappa (w/M - T_0/M^2),

in the m-1 tail coefficients t_1..t_{m-1}, which are explicit
weighted-homogeneous polynomials in the D_j (weights m-j) with constant
coefficients, plus the lower modes c_k. Compared with the 3m-1 w-rows of
`uniform-chart-reduction-and-n5-witness.md` this is the same system in the
s-adic instead of the w-adic filtration; the resonances at 3,6,..,3m-3
become the integration constants of the m-1 first-order equations, and the
57 coefficients of F at m=3 become the two rational functions D_1, D_0.

## 3. Integrability and the triple root (checked, blocks (2), (2b))

Solving the rows top-down, every row is a total w-derivative of a
polynomial in the D_j and the earlier integration constants a_l: for
m=3 the rows are simply 3t_1' = kappa/M^2, 3t_2' = kappa(w/M - T_0/M^2); for
m=4,5,6 the checker solves rows m-2..1 by the homotopy formula and finds
row 0 to be (m t_{m-1} + Phi_0)' = kappa(w/M - T_0/M^2) with
Phi_0 = a_1 D_2 (m=4), a_1 D_2 + 2a_2 D_3 (m=5),
(12a_1 D_2 - 7a_1 D_4^2 + 24a_2 D_3 + 36a_3 D_4)/12 (m=6), and row 1
likewise a total derivative equal to kappa/M^2. (General m: not proved;
the m<=6 pattern is a conjecture recorded here, not used below beyond
m=3.)

**Corollary (triple root).** For m=2 and m=3 (and for 4<=m<=6 by the checked
integrability), under r-collapse the row i=1 says that kappa/M^2 (m>=3) or
kappa/(2M^2) (m=2) has a rational primitive, since the t_l and the D_j lie
in C(w); with kappa!=0 every residue of 1/M^2 vanishes, and for a cubic M
this forces a triple root: M = -(w-alpha)^3 (simple root alpha:
residue -M''(alpha)/M'(alpha)^3 with M'' a nonzero linear form, which
cannot vanish at three distinct roots; double root alpha with simple root
beta: M''(beta) = -4(beta-alpha) != 0; triple root: primitive
-(w-alpha)^{-5}/5). This is the m=2 argument of the audited proof, now
valid for every m under r-collapse. The row i=0 then additionally needs a
rational primitive of w/M - T_0/M^2 at the triple root.

## 4. What H2 becomes

(i) **r-collapse for m>=3**: deg_r F = m in the shifted chart. The m=2
proof does it by Lemma S (faces are m-th powers; proved for all m) and
Lemma T (a squarefree leading cubic excludes a nonconstant remainder) at
the weights (3,2), (2,1), (3,1), where the support pins the leading cubic
to -v^3+e, -v^3+bv, -v^3+f. At m=3 the first-order Lemma T gives only
M | V (the remainder's face may have degree >= 3), so the step must be
iterated (the face-absorption induction); the branch-and-reduce on (3,4)
in `one-problem-newton-polygon-statement.md` section 6b shows exactly
this pattern of forced vanishings. This is the hard half.

(ii) **The endgame**: with M = -(w-alpha)^3 and v = w-alpha, D_j in
C[v,1/v], the m-1 equations are Laurent-polynomial identities in v. For
m=3 and n=4 (block (3), lower modes c_2, c_1 retained):

    t_1 = (4/9) D_0 D_1 + (2/3) c_2 D_0 + (1/3) c_1 D_1,
    t_2 = (2/9) D_0^2 - (4/81) D_1^3 - (1/9) c_2 D_1^2 + (1/3) c_1 D_0,

and for n=5

    t_1 = (5/9) D_0^2 - (5/81) D_1^3 + (2/3) c_2 D_0 + (1/3) c_1 D_1,
    t_2 = -(5/27) D_0 D_1^2 - (1/9) c_2 D_1^2 + (1/3) c_1 D_0,

with 3t_1' = kappa v^{-6}, i.e. t_1 = a_1 - kappa v^{-5}/15 (pole order
exactly 5 on the right), and 3t_2' = kappa(-w v^{-3} - T_0 v^{-6}). The
m=2 proof finishes by comparing exact pole orders; at m=3 the monomials
D_1^3 and D_0^2 can cancel at leading order (3 ord D_1 = 2 ord D_0), so the
pole comparison needs the Puiseux-type case split. Not done here.

(iii) **The Laurent case (H5)** has the same shape: G in C(w)[s] with
poles at w=0 allowed; the residue conditions at the roots of M are
unchanged, so the triple-root step survives once the collapse is known
at the d=6 corner.

## 5. What was learned

The whole residual problem, once F has r-degree m, is m-1 first-order
equations whose inhomogeneities are kappa/M^2 and kappa(w/M - T_0/M^2);
the "hidden reason" is the rational-primitive (residue) condition at the
roots of M in the row i=1, which is m-independent, followed by a
pole-order comparison at the triple root. The general-m difficulty is
entirely in proving r-collapse.

## 6. The collapsed family at m=3 and the endgame computation (14 September, 02:20)

**The collapsed family.** Under r-collapse at m=3, Lemma S at weight (1,0)
reads [r^3]F = M^3 + M B_2 + C_3 = (cube), and since deg(M B_2 + C_3) <= 5
< 6 this forces B_2 = C_3 = 0 (B_2 = 0 because deg M B_2 = 3 + deg B_2 > 2
>= deg C_3 unless both vanish). With the triple root translated to v = 0
(M = -v^3, so a = 3 alpha, d = -3 alpha^2, g = alpha^3 in the lane's
parametrization) the family is

    A = rM + N,            N = -v^2 + alpha v + H,
    B = r B_1 + B_0,       B_1 = z v^2 + p_1 v + p_0,   B_0 = z v + c_0,
    C = r^2 C_2 + r C_1 + C_0,  C_2, C_1 general quadratics, C_0 = z_0 v + e_0
        (with the coupling [v^2]C_1 = [v]C_0 = z_0 from L = rX - A_2 Z),

thirteen parameters plus alpha, the lower modes c_k (k < n, 3 not | k),
the constants a_1, a_2 and kappa. Then F_2 = 3M^2 N + M B_1 + C_2,
F_1 = 3MN^2 + MB_0 + NB_1 + C_1, F_0 = N^3 + NB_0 + C_0 and

    D_1 = -F_1 v^-3 - F_2^2 v^-12 / 3,     D_0 = F_0 + F_1 F_2 v^-9 / 3 + 2 F_2^3 v^-18 / 27,
    3 t_1' = kappa v^-6,   3 t_2' = kappa ( -(v+alpha) v^-3 - F_2 v^-12 / 3 ),

so t_1 = a_1 - kappa v^-5/15 and t_2 = a_2 + (kappa/3)(v^-1 + alpha v^-2/2
- (1/3) sum_j f_j v^(j-11)/(j-11)) with F_2 = sum f_j v^j (deg F_2 <= 8, so
no logarithm). `controller-uniform/collapsed_endgame_m3.py n` builds the
Laurent-coefficient system in ring arithmetic (0.5 s at n=4) and writes
msolve inputs.

**Result at n=4.** 68 equations in 18 unknowns (with eta kappa = 1):
msolve returns [-1] (no solution over the algebraic closure) both over
F_32003 and over Q, in under a second. So (3,4) is empty under r-collapse;
the unconditional (3,4) system (84 equations, 32 variables) is running in
msolve separately. Runs for n=5,7,8,10,11 are prepared (80 to 152
equations); n=5 is running.

**The leading-pole cascade, uniform in n (proved here as far as stated).**
Let rho = ord_v F_2. At leading order D_1 = -3 phi^2, D_0 = 2 phi^3 with
phi = F_2/(3v^6), so 1 + D_1 u^2 + D_0 u^3 = (1 - phi u)^2 (1 + 2 phi u)
and the top pole of t_l for the pure mode is phi_0^(n+l) g_(n+l)
v^(-(n+l)(6-rho)), where g_k are the coefficients of
(1-u)^(2n/3)(1+2u)^(n/3), which satisfy (k+1)g_(k+1) = -k g_k + (2k-2-2n)
g_(k-1); g_(n+1) and g_(n+2) are nonzero for every n < 400 with 3 not | n
(checked; a proof for all n is still to be written). The lower modes have
strictly smaller top poles ((k+l)(6-rho) < (n+l)(6-rho)). This tied regime
is valid while the F_2-driven terms dominate, i.e. rho <= 4, and there the
pole (n+1)(6-rho) >= 2(n+1) >= 10 exceeds the right side's 5, so rho <= 4
is impossible: C_2 = 0 and p_0 = p_1 = 0 for every n. After that
F_2 = -z v^5 + 3 v^6 N, and

    D_1 = -r_0 v^-3 - (r_1 + z^2/3) v^-2 + (zH - z_0) v^-1 + (z alpha + c_0),

a Laurent polynomial with no positive powers, D_0 has pole order <= 4
with leading coefficient -z r_0/3; the top pole of t_1 is then
3(n+1)/2 (n odd, coefficient binom(n/3,(n+1)/2)(-r_0)^((n+1)/2)) or
(3n+2)/2 (n even, coefficient proportional to z r_0^(n/2)), both above 5
for n >= 3, so r_0 = 0 or (n even) z r_0 = 0, and the cascade continues
with a finite case split on (z, r_0, ...) whose end is kappa = 0. The n=4
computation is the complete version of this cascade for one n; the
uniform write-up of the remaining steps is the open half (ii) of H2.

## 7. Automatic top-weight tables for n=4 and n=5 (14 September, 05:10)

`controller-uniform/m3-weight-tables/auto_table_ring.py n` computes the
full Jacobian identity J(F,P_n+lower modes)+kappa(r+w) in ring arithmetic
from the 57-coefficient form (167 coefficient equations at n=4, 196 at
n=5) and walks the weights of the table of
`m3-weighted-collapse-and-pole-endgame.md` section 3, forcing a
coefficient to zero whenever the top-weight equation is a nonzero constant
times a power of it. Both n give the same first six forced zeros in the
same order, v11, x9, z8, u7, y5, v10 (exponents differ: v11^2, x9^2,
z8^2 or z8^3, u7^3, y5^3 or y5^4, v10^2), and then stop at the pair
w4, x8, where two equations are needed: at n=4 the top equations are
5w4^4+36w4^2x8+54x8^2 and w4 x8(w4^2+9x8), at n=5 they are
w4^4+9w4^2x8+27x8^2 and w4 x8(w4^2+18x8); in both cases the only common
zero is w4=x8=0, as the cube-face lemma at (4,3) states. This is the
T10 evidence that the ordinary cube cuts are n-independent in their
conclusions while their equations are not; logs in the same directory.
The n=3 exclusions here are equations of the actual identity, so they
hold for the lower modes as well.

