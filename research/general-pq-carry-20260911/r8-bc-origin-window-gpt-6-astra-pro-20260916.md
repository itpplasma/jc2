# R8-4 continuation: a gap-free origin window forced by c != 0

**Hypotheses and scope.** Over C, work in the m=mu3=0 stratum of the
corrected normalized GGV equation. Let q be monic of degree d>=4,
k=ord_0(q)>=2, A of degree 2d, A(0)=0, b=A'(0)!=0,
c=[y^2]A!=0. BOTH leading roots of F_d(a)=(6-8d)a^2-3a+3/8
are retained. Theorem 1 uses only the explicitly specified origin rows,
not the leading equation. These results are **AUTHOR PROOF, unreviewed**.
The uniform bc!=0 target, including m!=0, remains OPEN.

Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Base: its head 0032c8f98aa58bc66f67038535012bf6d9925bc8, incorporating
main 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc (unchanged when rechecked).

    TERMINAL CLAIM: exclude every complete bc!=0 solution, all d>=4,
      both leading roots and both m strata.
    ESTABLISHED: the corrected original square; the reviewed descending
      polynomial construction [A3, Theorem 2]; the parent R8 origin rows.
    FIRST GAP: full-source compatibility for general complex supports;
      no m!=0 or unrestricted m=0 exclusion is claimed here.
    FALSIFIER: a zero universal origin coefficient at an index in its
      stated window, or a q term entering that window prematurely.
    FORBIDDEN: omit the first q-dependent row; complex coefficients as
      positive real numbers; support of q as support of A; finite scans
      as all-d proof; c_geom=[y^2]A as the miner's free c_res=mu3.
    CHECK: check_r8_bc_origin_support.py; original-square oracle, exact
      rational recurrences, both rational leading roots at d=12; <55 s.

References in this directory:
[A3] r3-resj-uniform-gpt-6-astra-pro-A-20260914.md, Theorem 2 and weights.
[M5] r5-resj-miner-astra-20260914.md, Sections 1-3.
[R8] r8-bc-many-point-gpt-6-astra-pro-20260916.md and its higher-traces
continuation. No earlier lemma or checker is edited by this checkpoint.

## 1. Exact maximal source-free origin window

Use the ORIGINAL square, with B=-by/6:

    E=6(A-q^2/4+B)^2-4yAA'-6B^2+byq^2+2bc y^3.          (1)

Writing E0 for its q=0 specialization, expansion from (1) gives

    E-E0=(-3A+3by/2)q^2+3q^4/8,
    E0=6A^2-4yAA'-2byA+2bc y^3.                        (2)

Since A=by+O(y^2), q=q_k y^k+O(y^(k+1)), q_k!=0,

    ord_0(E-E0)=2k+1,
    [y^(2k+1)](E-E0)=-(3/2)b*q_k^2 != 0.               (3)

Thus omitting q is legitimate through degree 2k, and NOT at the next row.
This is an exact all-k identity, not an empirical cutoff.

**Theorem 1 (AUTHOR PROOF).** If [y^ell]E=0 for 4<=ell<=2k, then
EVERY coefficient [y^j]A, 1<=j<=2k-1, is nonzero. More precisely define
positive rational numbers

    f_1=1,
    f_n=(n-1)/(2n-1) * sum_(i=1)^(n-1) f_i*f_(n-i), n>=2.

Then

    [y]A=b,
    [y^j]A=(-1)^(j-2)*f_(j-1)*c^(j-1)/b^(j-2),
                 2<=j<=2k-1.                          (4)

The first values f_1,f_2,f_3,f_4 are 1,1/3,4/15,29/105.
The signs in (4) refer to the RATIONAL multipliers only, never to a
positivity assumption on complex b or c.

Proof. Put x=(c/b)y and A=by F(x), F(0)=F'(0)=1. Equation (2) yields

    E0=2b^2*y^2*(F^2-2xFF'-F+x).                       (5)

For F=1+sum_(n>=1) v_n x^n, the coefficient of x^n in the parentheses is

    (1-2n)v_n+(1-n)sum_(i=1)^(n-1)v_i*v_(n-i)+delta_(n,1).

This uses [x^n]2xFF'=n[x^n]F^2, an exact symmetrization identity.
The coefficient at n=1 gives v_1=1. Each subsequent coefficient has
nonzero scalar pivot 1-2n, so

    v_n=-(n-1)/(2n-1)*sum_(i=1)^(n-1)v_i*v_(n-i).

Inductively v_n=(-1)^(n-1)f_n, with f_n>0: every product in its
recurrence is strictly positive and (n-1)/(2n-1)>0. There is no
cancellation at ANY index. By (3), the actual rows supply this recurrence
through n=2k-2, giving exactly (4). QED.

**Corollary 1.1 (explicit first failing row).** Suppose an external
constraint forces [y^j]A=0, for some 3<=j<=2k-1, while all previous
origin rows have vanished. The next row CANNOT vanish:

    [y^(j+1)]E
      =2(2j-3)(-1)^(j-2)f_(j-1)*c^(j-1)*b^(3-j) != 0.  (6)

Indeed its linear coefficient in [y^j]A is -2b(2j-3); subtract the
unique zero supplied by (4). Every denominator in (6) is a power of b,
which is a unit on the stated open sector. The exact miner label is
R_(4d-j-1), not R_(2d), by [M5, Section 3].

## 2. What is new, and what is not

The parent R8 note used only j=3,4,5 of (4) for angular restrictions.
Theorem 1 proves the ENTIRE origin window uniformly in k, and the
strictly positive recurrence proves nonvanishing at every allowed index.
It does not assert nonvanishing after that window: (3) gives the precise
first source term which a false extension would omit.

The window is useful only when combined with an independently proved
restriction on A. The next checkpoint uses the full descending high rows
to supply such a restriction; it is not a trace-positivity assumption.
All zero strata of the original task remain: m=0 is explicitly this
subtheorem's scope; m!=0 is not divided out and is not solved here.
Neither a root of A nor a root of the primitive polynomial is divided out.

## Controls and executed checkpoint

The checker independently extracts each new coefficient from (1), then
compares with (4), and retains the nonzero row (3) for k=2..7. It checks
all high rows in actual d=12 descending examples at BOTH a=-1/12,1/20;
these examples have bc!=0 and a semigroup gap but are NOT full solutions.
No rational Groebner calculation is used. Its bracket tests give J=1
for triangular automorphisms, J=0 for compositions, and J(C,D)=C for
the Abhyankar pair; no normalized ODE image of these pairs is asserted.
Homogeneous b=c=0 solutions at both roots and the d=3 exception survive.
Completion f+alpha*w, Max's finite-row family, the (32,48) near-Keller
pair and the extreme-row family remain SCOPE-ONLY controls: no new map
places them in the normalized GGV system, and their tests are not claimed
as executed. No polynomial-descent or perfect-power inference is made.

Actual checkpoint: 62 PASS, 0 FAIL, 0.944 s; 55-second hard cap.
The numerical one-active-drop scouting suggested an alternating high
A-tail at d=4..15, both roots; NO uniform proof of that conjecture was
found and it is NOT used. A separate finite log-moment log-convexity
probe also passed, but is NOT promoted or used. No claimed exact
identity or prediction in the delivered checker failed.

## First gap

General complex supports may satisfy this entire nonzero-coefficient
window. Theorem 1 alone does not force a missing A coefficient, prove
finite colength, or exclude arbitrary squarefree/many-point D. The full
bc!=0 terminal assertion and the m!=0 stratum remain OPEN. Repository
integration gates and independent referee review have not been run here.
