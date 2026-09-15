# R8-4 continuation: two rational maps and exact ramification budgets

**Hypotheses and scope.** Characteristic zero over C. Work in the full corrected
normalized GGV system with m=mu3=0, d>=4, q monic, q(0)=q'(0)=0,
deg A=2d, b=A'(0)!=0, c=[y^2]A!=0, and BOTH leading roots of
F_d(a)=(6-8d)a^2-3a+3/8. All results below are **AUTHOR PROOF,
unreviewed**. They are necessary conditions; they do not close the unrestricted
bc!=0 sector.

Branch: `worker/r8-bc-many-point-gpt-6-astra-pro-20260916`.
Preceding head read: `949cc68fa40bb2f313702b5ce30aaec56acb7ed8`.
Main incorporated there: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.

```text
TERMINAL CLAIM: no full bc!=0 solution, every d>=4, both roots, both m strata.
ESTABLISHED: corrected square; gcd(A,q)=y in this m=0 sector; exact high-row
  descending construction and its nonzero scalar pivots.
FIRST GAP: the ramification inequalities below are not contradictory when D=A/y
  is squarefree with many roots. A second independent global restriction is still
  needed in that locus.
FALSIFIER: failure of the displayed square identity, cancellation in Phi at a
  root of D, or a first active high coefficient whose Phi response vanishes.
FORBIDDEN: count a finite sample as all-d; assume complex roots are real; treat
  c=[y^2]A as mu3; divide by a free q coefficient; discard T(3/4)=0; count a
  common zero of D and A'-1 twice.
CHECK: check_r8_bc_rational_map.py, direct original-square identities and exact
  symbolic high-row response; no Groebner bases.
```

## 1. A nested-square form of the full equation

For m=0 the original corrected square is

    E=6(A-q^2/4-by/6)^2-4yAA'-(b^2/6)y^2+byq^2+2bc y^3.       (1)

A direct expansion gives the identity, before imposing E=0,

    3(4A-q^2-2by)^2
      -(32yAA'-32byA+12b^2y^2-16bc y^3)=8E.                 (2)

Set D=A/y, W=q^2/y and

    T=8D-2W-4b.                                               (3)

Then a full solution satisfies

    3T^2+64bc y-48b^2 = 128D(A'-b).                          (4)

No root or coefficient has been divided out. Conversely, under the normalized
jets, (4) together with (3) is exactly (1), because its left side minus its
right side is 32E/y^2 and E has a y^2 factor identically.

The first rational map is

    Phi=(T+4b)/(8D)=1-q^2/(4A).                              (5)

Since gcd(D,q/y)=1, (5) is already reduced after cancelling the common marked
factor y from q^2 and A. This is the bc!=0 use of gcd(A,q)=y.

## 2. The complete fibre Phi=1 and the first-drop ramification at infinity

Normalize b,c to 1 by the reversible dilation used in the reviewed Route-B
work. Root counts, multiplicities and degrees are unchanged. Write

    q=y^k prod_i (y-alpha_i)^{e_i},  alpha_i!=0,
    D=lambda prod_j (y-beta_j)^{f_j},

and let s_q be the number of distinct nonzero alpha_i and s_D the number of
distinct beta_j. Put n=2d-1.

**Lemma 2.1.** Phi has degree n and

    Phi-1 = -(q^2/y)/(4D).                                   (6)

Hence the entire fibre above 1 consists of the marked origin with multiplicity
2k-1 and the nonzero roots of q with multiplicities 2e_i. Its ramification
contribution is exactly

    R_1 = 2d-2-s_q.                                         (7)

The fibre above infinity is the divisor of D and contributes

    R_inf = 2d-1-s_D.                                       (8)

Proof. The numerator and denominator in (5), after cancelling y, both have
degree n: 4a-1!=0 because F_d(1/4)=-d/2. At a nonzero root of D, q is nonzero,
so there is no further cancellation. Formula (6) gives the complete fibre and
(7). Formula (8) is the usual sum of pole multiplicity minus one. QED.

Now let r be the smallest active top drop:

    q=y^d+p_r y^(d-r)+lower,  p_r!=0,  1<=r<=d-2.           (9)

Write theta=1/2-1/(8a), theta^2=d/3. The source-free high equation for
Q(t)=y^{-d}q and L(t)=y^{-2d}A, through every drop <=2d-2, is

    (6-8d)L^2+4tLL'-3LQ^2+3Q^4/8=0.                        (10)

All coefficients before r vanish by weight. If L=a+l_r t^r+..., the r-th
coefficient of (10) gives

    l_r=p_r(6a-3/2)/(((12-16d+4r)a)-3).                    (11)

Substitution in Phi=1-Q^2/(4L) gives the exact first variation

    [t^r](Phi-2theta)
      = p_r * 2r(2theta-1)/(r-12theta^2+6theta).            (12)

The denominator is nonzero for both roots and 1<=r<=d-2: for theta>0 it is
at most -3d-2+2sqrt(3d)<0, and for theta<0 it is smaller. Thus infinity is a
ramification point of Phi of exact index r. Since 2theta is neither 1 nor
infinity, this contribution is disjoint from (7)-(8).

**Theorem 2.2 (first-drop/root-count inequality).** Every full m=0, bc!=0
solution satisfies

    r <= s_q+s_D.                                           (13)

Proof. Riemann-Hurwitz for the degree n map Phi gives total ramification
2n-2=4d-4. The three disjoint contributions (7), (8), and r-1 therefore obey

    (2d-2-s_q)+(2d-1-s_D)+(r-1) <= 4d-4,

which is exactly (13). QED.

This detects simple roots: no multiplicity >=2 is needed. It excludes, for
example, any proposed family whose first active top drop exceeds the total
number of distinct nonzero q-roots plus distinct D-roots. It is not strong
enough when D is squarefree, where s_D=2d-1.

## 3. A second map; the T(3/4)=0 stratum retained

Still in b=c=1 normalization, set

    y=(3/4)(1-z^2),
    Psi(z)=T(y)/(4z).                                       (14)

Equation (4) becomes

    Psi^2-1 = (8/3) D(y)(A'(y)-1)/z^2.                     (15)

Let s_E be the number of distinct roots of E_A=A'-1, and, crucially, let

    s_F = #Supp(D(A'-1))                                    (15a)

be the number of distinct roots of the PRODUCT. Thus s_F<=s_D+s_E, with
strict inequality allowed when D and A'-1 meet. Common roots are never counted
twice in the ramification calculation.

**Theorem 3.1.** If T(3/4)!=0, then

    s_F >= 2d-1, hence s_D+s_E >= 2d-1.                    (16)

If T(3/4)=0, then y=3/4 is a simple root of D(A'-1) and

    s_F >= 2d, hence s_D+s_E >= 2d.                        (17)

Proof. First suppose T(3/4)!=0. Psi has degree N=4d-2, with a simple pole at
z=0 and a pole of order 4d-3 at infinity. The latter alone contributes
4d-4 ramification. Equation (15) implies D(A'-1)(3/4)!=0, since its right
side has the same order-two pole at z=0 as Psi^2.

The two fibres Psi=+1 and Psi=-1 are therefore together exactly the pullback
of the divisor of D(A'-1). Their total multiplicity is 2N=8d-4. Every
distinct y-root has exactly two distinct z-preimages because y=3/4 is not a
root in this stratum, so the number of distinct points in the two fibres is
2s_F. Their ramification contribution is consequently 2N-2s_F.
Riemann-Hurwitz, 2N-2=8d-6, gives

    (4d-4)+(8d-4-2s_F) <= 8d-6,

hence s_F>=2d-1 and then s_D+s_E>=2d-1.

If T(3/4)=0, evenness of T((3/4)(1-z^2)) makes z^2 divide its numerator, so
after cancelling z the map Psi is a polynomial of degree N=4d-3. At z=0
its value is zero, so Psi^2-1=-1. Equation (15) therefore forces
D(A'-1) to have an EXACT simple zero at y=3/4: its pullback has order two,
precisely cancelling the displayed z^2. A higher-order zero would make the
right side vanish at z=0, and no zero would leave a pole.

The remaining +/-1 fibres have total multiplicity 2N=8d-6. Of the s_F roots
of D(A'-1), the exceptional root y=3/4 contributes no point to those fibres;
each of the other s_F-1 roots has two distinct z-preimages. Hence there are
2(s_F-1) distinct points and their ramification contribution is
2N-2(s_F-1). Infinity contributes N-1=4d-4. Comparing with total
2N-2=8d-8 gives

    (4d-4)+(8d-6-2(s_F-1)) <= 8d-8,

so s_F>=2d and therefore s_D+s_E>=2d. No exceptional stratum is divided
away. QED.

The use of s_F repairs a tempting but false bookkeeping shortcut: distinct
roots of D and A'-1 cannot simply be added when the factors share a zero.
The conclusions (16)-(17) survive and are slightly stronger in their correct
form. Again they are restrictions rather than the terminal contradiction. In
the many-simple-root sector s_D may already be maximal; a successful global
argument must exploit more than branch counting.

## 4. Relation to Pell-Abel and scope

Equation (15) is a rational Pell-Abel identity. A raw Mason-Stothers count is
near-sharp because a square fibre by itself is compatible with high-degree
maps. The present proof uses only elementary divisor counting and
Riemann-Hurwitz; no literature theorem is imported. The useful new information
is that the GGV source fixes BOTH the complete square fibre (6) and the exact
infinity index (12).

The two maps survive every complex coefficient stratum, both leading roots and
all multiplicities. They do not imply positivity, reality, or a reduction of the
surrounding-origin squarefree sector. The unrestricted bc!=0 theorem, B16 and
JC2 remain OPEN pending an additional invariant on that sector.
