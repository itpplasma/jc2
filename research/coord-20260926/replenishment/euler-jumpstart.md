# Euler jump-start: exact chart compression and the residual sextic field

2026-09-26. **AUTHOR EVIDENCE; fresh independent Luna review required.**
Base `6c78d41fec19846178566350a911677c1221e6e6`. No state promotion.
This audits the controller's compression, repairs two omitted equilibrium
cases, and gives a bounded necessary-field classification. It does not
construct the original polynomial pair or prove W16/JC2.

## 1. Same-source premises and exact membership

Use the imported selected chart `I=C[s,t]∩C[u,z]`,
`u=1/s`, `z=s³t+s`, `t=u³z−u²`, and ONE pair `P,Q∈I`,
`J_(s,t)(P,Q)=κ≠0`. Keep coprime positive integers `h,k≥2`.
Set `τ=h+k`, `σ=hk` and

    V=U∂s+Z∂t,
    U=(hP Q_t−kQ P_t)/κ, Z=(kQ P_s−hP Q_s)/κ.

Then `V(P)=hP`, `V(Q)=kQ`, `div V=τ`. The imported full power
cancellation gives `U=A(s)t+b(s)`, `A=α(s−a)^m`, `α≠0`, `m=4,6`.
Indeed if the leading P,Q,W powers are `(s−a)^(mp/2), (s−a)^(mq/2),
(s−a)^(mw/2)`, the exact Wronskian quotient has t-degree one and
slope exponent `(m/2)(p+w−(h−1)q)=m`. Divergence forces

    Z=−A'/2·t²+(τ−b')t+c(s).                         (1)

The chart premises are genuine: `P_t=u^(−3)P_z` and
`P_s=−u²P_u+(3uz−2)P_z` imply `u³U∈C[u,z]` and `Z∈I`.
Conversely, for fields (1), these TWO membership tests are exactly

    m=4: deg b≤3, c=c0;
    m=6: b=αs⁴+b3 s³+b2 s²+b1 s+b0, c=−αs+c0.       (2)

Proof: `u³U=u⁶A z−u⁵A+u³b`; its negative powers force the stated b.
In Z the z² and z coefficients then have no negative powers. Its constant
coefficient is `−u⁴A'/2−τu²+u²b'+c(1/u)`: it forces respectively
constant c, or cancellation of the sole pole `α/u` by `−αs`.
There are no other negative powers. This proves necessity AND sufficiency
for (2), not sufficiency for existence of P,Q.

The actual pair supplies one MORE necessary condition. Since
`J_(u,z)(P,Q)=−κu`, its Euler field has `V(z)∈u^(−1)C[u,z]`.
The z⁰ coefficient of V(z) is

    2A/s²−A'/(2s)−2b+sb'−τs+s³c.                    (3)

All powers above s¹ vanish. Equations (2),(3) give
`c0=−b3` for m=4 and `c0=−b3−3αa` for m=6.
Checking the other z coefficients adds no condition. For calculation put
`x=s−a`, retaining a in the original chart, and write

    m=4: b=B3 x³+B2 x²+B1 x+B0, c=C;
    m=6: b=αx⁴+B3 x³+B2 x²+B1 x+B0, c=−αx+C.

The two-test parameter space has seven scalar parameters, `α,a,B0,B1,B2,B3,C`
(only α is required nonzero); the additional actual-source condition is
`C=−B3` in BOTH cases. This is notation, not permission to set a=0.

## 2. Every equilibrium, including absent and degenerate cases

Off x=0, solve `t=−b/A` and define

    E=A²c+A b b'−τA b−(A'/2)b²=αx^(m−1)F,
    F=αc x^(m+1)+x b b'−τx b−(m/2)b².               (4)

At such an equilibrium, direct implicit differentiation gives
`det DV=−E'/A=−F'/x`. An actual pair makes DV similar to
`diag(h,k)`, hence every nonzero root r of F is simple and

    F'(r)+σr=0.                                     (5)

The polynomial E can never be a nonzero constant in this parameter space;
`E≡0` gives an equilibrium curve with determinant zero and is excluded.
Its forced root x=0 must NOT be tested by the off-fibre formula.
On x=0: B0≠0 means no equilibrium. If B0=0, the field there is
`((τ−B1)t+C)∂t`. For B1≠τ there is one equilibrium and its spectrum
forces `B1∈{h,k}`. For B1=τ,C≠0 there is NO equilibrium; for B1=τ,C=0
the whole line is equilibria and is excluded. These exhaust that fibre.

Here is an exact bounded coefficient system for (2) plus the spectrum,
before imposing C=−B3. Put `d=−(m/2)B0²` and
`g=(1−m/2)B1²−τB1`. One of the following FIVE strata must hold:

| stratum | exact polynomial identity and inequalities | equilibria |
|---|---|---|
| N0 | B0≠0, F=d | none |
| N1 | B0≠0, F=ℓx+d, ℓ²=σd | one off x=0 |
| N2 | B0≠0, F=−σx²/2+d | two off x=0 |
| V0 | B0=0, B1∈{h,k}, F=g x² | one on x=0 |
| NA | B0=0, B1=τ, C≠0, F=−mτ²x²/2 | none |

Each identity means equality of ALL coefficients; `deg F≤6` for m=4,
`deg F≤7` for m=6. These finite systems do not depend on original pair degrees.
To prove exhaustion, when B0≠0, F is squarefree and divides `F'+σx`:
degree at most TWO, with precisely N0,N1,N2. When B0=0 in either allowed
fibre case, `F=x²G`, `G(0)=g<0`. If n=deg G>0, (5) forces
`xG'+σ=nG`, hence `σ=nG(0)<0`, impossible. Thus G is constant.
The strict sign uses only the positive integer weights, not real parameters.
Conversely each listed system has exactly the stated equilibria and spectra.

## 3. Quartic completion: independently checked, already imported

The nested imported `quartic-refill/result.md` already proves this exclusion;
the present calculation is an independent author audit, not a new discovery.
For m=4, degree≤2 forces B3=0 (coefficient x⁶ is B3²), then C=0
(coefficient x⁵ is αC). Put b=B2 x²+B1 x+B0. Then

    F=−B2(B1+τ)x³−[B1(B1+τ)+2B2B0]x²
      −B0(3B1+τ)x−2B0².                             (6)

For B0≠0: N2 and N0 force B1=−τ/3 and B2=0; the x² coefficient
is `2τ²/9`, neither `−σ/2` nor zero. In N1, the x³,x² equations force
B2=0 and B1=0 or −τ; the remaining spectral equation is
`(3B1+τ)²+2σ=0`, impossible. NA contradicts C=0. V0 leaves exactly
B0=B2=B3=C=0, B1=β∈{h,k}, and γ=τ−β>0:

    V=βx∂x+γt∂t+αx³t(x∂x−2t∂t).                  (7)

The constant-J eigenpair forces its β-eigenfunction to have a nonzero
x-linear coefficient at the origin. Let c_n be its coefficient of
`x^(1+3n)t^n`. The full eigen-equation gives, for EVERY n≥1,

    n(3β+γ)c_n+αn c_(n−1)=0.

Only the unique predecessor monomial can enter this coefficient. Therefore
`c_n=(−α/(3β+γ))^n c_0≠0` forever, contradicting polynomial termination.
This proves the quartic exclusion conditional on the stated source adapter;
it covers N0, N1, N2 and the exceptional no-equilibrium fibre.

## 4. Sextic residual field: exhaustive at the necessary-field level

Now impose the actual-source condition C=−B3 and abbreviate
`B=B3, C2=B2, D=B1, e=B0` (e is not the polynomial E in (4)).
All coefficients of F except degrees 5,4,3,2,1,0 vanish; those six are

    F5=−α(D+τ)−BC2; F4=−2αe−C2²−B(2D+τ);
    F3=−C2(3D+τ)−3eB; F2=−4C2e−D(2D+τ);
    F1=−e(5D+τ); F0=−3e².                           (8)

V0 and NA require F3=0, hence C2=0, then F5≠0; they are impossible.
For e≠0, N0 implies D=−τ/5 and C2e=3τ²/100, whereas F3,F5,F4
force C2e=3τ²/50. Thus N0 is impossible. For N1, its spectrum gives
`(5D+τ)²+3σ=0`. This excludes D=0,−τ,−τ/2,−τ/3, so C2≠0 and
the divisions in eliminating F2,F3,F5 are legitimate. F4 then gives
`21D²+21Dτ+4τ²=0`. The resultant is
`3969σ²+9891στ²+256τ⁴>0`, excluding N1.
For N2, exact elimination gives

    D=−τ/5, C2e=3τ²/100+σ/8,
    B=−2τC2/(15e), C2²=6αe,
    C2e=3τ²/50, σ=6τ²/25.

The last relation is `(3h−2k)(2h−3k)=0`, so coprimality gives
`{h,k}={2,3}`. The COMPLETE surviving necessary-field family is

    x=s−a, e≠0, α=3/(8e³), τ=5, σ=6,
    A=αx⁶, b=αx⁴−x³/e²+3x²/(2e)−x+e,
    c=−αx+1/e², F=−3x²−3e².                         (9)

It has no equilibrium on x=0 and exactly two, at x=±ie, off that fibre;
their determinants are six and traces five. Every a is retained. The
original membership and full polynomial eigenfunction reconstruction are
NOT consequences of (9); only the necessary FIELD conditions are certified.
The polynomial coordinate change `x=eX, t=T/e²` conjugates (9) to e=1,
α=3/8; the new pair Jacobian is κ/e. Keep the original chart as
`u=1/(a+eX), z=(a+eX)³T/e²+(a+eX)`, not the unproved standard chart.
For an eigenfunction `H=Σ_(j=0)^n p_j(x)t^j` of weight λ=2 or 3,
the top equation is `xp_n'=3n p_n`, hence `p_n=constant·x^(3n)`.
With missing p_j set to zero, the COMPLETE coefficient equations are

    αx⁵[xp_(j−1)'−3(j−1)p_(j−1)]+b p_j'
      +[j(5−b')−λ]p_j+(j+1)c p_(j+1)=0,
    j=0,…,n+1.                                      (10)

This is a global recurrence starting point, not a termination bound.
Next: test whether (9) admits the SAME polynomial eigenpair in I with
nonzero constant J and its actual power/support endpoints. Do not repeat a
generic equilibrium survey or treat the rational chart as a source proof.

Inputs: imported `square-resonance/.../result.md`, its nested
`quartic-refill/result.md`, and `children/sextic-profile/result.md` in the
same job tree. Exact paths/hashes and the scoped patch digest are in
`euler-jumpstart-freeze.json`. `euler-jumpstart-check.py` checks identities,
negative Laurent powers, exceptional strata and independent pair mutations;
its bounded checks support the displayed universal algebra, not replace it.
