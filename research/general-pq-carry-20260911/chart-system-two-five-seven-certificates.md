# The d=4 chart systems at (2,5) and (2,7) have no solution: exact certificates

13 September 2026. **PROVED HERE at the fixed-system scope: exact
computer-algebra certificates (Astra one-shot, lane L-G; reproducer
`solve_higher.py --all`, about 100 s, 144 PASS records); independent
Astra-max adversarial audit PASS (lane R-G, recorded in
`chris-wave-independent-reviews-20260913.md`).**
Scope: the finite literal-chart systems of `chart-polygon-consequences.md`
at (m,n)=(2,5) (degrees (32,80)) and (2,7) (degrees (32,112)), with
c=lambda_0=1, using the audited high-row parametrizations
G=P5+lambda3 P3+lambda1 A+(poly in F) and G=P7+lambda5 P5+lambda3 P3+
lambda1 A+(poly in F) of `chart-system-two-three-certificate.md`. The
(2,7) case is the first d=4 case beyond the published degree bounds (Moh
100, Nguyen 104), so its certificate, once audited, excludes a
degree-sum-minimal Keller counterexample of degrees (32,112) in the (1,3)
chart, a statement not implied by the literature. Mechanisms:

1. **(2,5).** Rows w^4, w^3, w^2, w^1 force W to be a nonzero constant
   (as at n=3, but through a different remainder); a polynomial shift then
   reduces the remaining equations to a degree-one product TX together with
   a quadratic identity whose leading coefficient cannot vanish. Row 0 is
   unused.
2. **(2,7).** Row 0 is used for the first time: after the shift
   w_old=w+r it supplies N5=kappa r/10+kappa a/4. Exact coefficient
   elimination and two leading-form square arguments force F to be
   quadratic in r with W constant and nonzero; completing that square, the
   even part of G requires a rational primitive of 1/M^2 for a cubic M,
   forcing a triple root; the odd part then has incompatible pole orders
   (25 versus 9, 17 versus 8, or 9 versus 7), exhausting every vanishing
   order of the remaining quadratic coefficient. Every original parameter
   and zero stratum is retained; no literature bound and no modular
   sampling is used.

Together with the (2,3) certificate this leaves, for m=2, the general odd
n>=9 open (the uniform reduction of
`uniform-chart-reduction-and-n5-witness.md` gives the residual rows in
closed form; the chains differ with n and row 0 enters from n=7 on), and
for m>=3 everything open. JC2 remains OPEN.

Frozen lane files: candidate SHA256 `468288a5652f25d16616368ef1dbfaa97b6f2941571199894e9a77bcb42c32fe`, reproducer SHA256 `d22f3c83b835a76669023d38a23f815d9625e2aa47fdca450a3a066b18627080`
(copied verbatim as `solve_chart_system_two_five_seven.py`; self-contained).

The lane text follows unchanged.

---

# Higher literal-chart residual systems: exact exclusions

**AUTHOR PROOF with an exact characteristic-zero certificate, fully replayed in this run. Both (2,5) and (2,7) systems are inconsistent for kappa!=0 over C.** The proof is self-audited; no independent model review or repository claim promotion is asserted. Earlier prediction sections below preserve the incremental record.

Started 2026-09-13 20:24 UTC; hard deadline 21:19 UTC. Repository is read-only.
All generated artifacts belong to this scratch directory.

TERMINAL CLAIM: Decide over C whether the exact d=4 literal-chart residual
systems for (m,n)=(2,5) and (2,7) admit kappa != 0, with c=lambda_0=1,
all 26 F coefficients and all indicated Magnus constants unrestricted.
ESTABLISHED: The supplied complete parameterization, to be checked against the
symbolic generator; the supplied exact (2,3) certificate.
FIRST GAP: Whether top Euler residual rows force enough higher remainders to
vanish to imply kappa=0 after all additional Magnus terms are retained.
FALSIFIER: An exact parameter point satisfying every residual coefficient with
kappa != 0; any failed division at a zero stratum invalidates an elimination.
FORBIDDEN INFERENCES: No generic-stratum saturation, no omitted W=0 or vanishing
remainder coefficients, no omitted degenerate T or zero Magnus constants; no
promotion of a fixed system certificate to unrestricted JC2.
CHECK: Hand-like polynomial elimination with exact rational symbolic replay,
and direct differentiation if an apparent solution is found.

## Prediction (before computation)

I predict both fixed systems force kappa=0. The first mechanism to test is that
rows w^4 and w^3 impose nonresonant Euler equations on the leading remainders;
the lower rows should then close a polynomial remainder chain. This is a
prediction only. Extra Magnus terms may create resonances or additional
strata, and those must remain in the exact system.

## Exact complete system

All coefficients and constants lie in C. Write

    A=-r*w^3+A2*w^2+A1*w+A0,
    A2=3r^2+a*r-1,
    A1=-3r^3+b*r^2+d*r+a,
    A0=r^4+e*r^3+f*r^2+g*r+h,
    B=r*W*w^2+K*w+U, K=W(0)+r*V,
    deg W<=4, deg V<=5, deg U<=7, F=A^2+B.

Thus all seven A parameters and all nineteen B parameters are retained.
The polynomial Y=(K+A2*W)/r exists because A2(0)=-1. Define

    Cq=-r*W^2*w-2W*K-A2*W^2,
    Sigma=B^2-A*Cq=R2*w^2+R1*w+R0,
    E=R2/r=r*Y^2+W*(2U+A1*W),
    Q3=B*Cq-r*W*E*w-W*R1-r*Y*E,
    Q4=A*Cq^2+2*Cq*Sigma-r*E^2*w-2*E*R1-A2*E^2,
    Q5=-r^2*W^5*w-r*W^4*(5K+3A2*W).

Cq, Q3, Q4, Q5 are respectively the polynomial parts in w of
B^2/A, B^3/A, B^4/A, B^5/A^3. Here Cq is a quotient polynomial and
must not be confused with the later scalar integration constant C.
Set

    P1=A,
    P3=A^3+(3/2)AB+(3/8)Cq,
    P5=A^5+(5/2)A^3B+(15/8)AB^2+(5/16)Q3,
    P7=A^7+(7/2)A^5B+(35/8)A^3B^2+(35/16)AB^3
             +(35/128)Q4-(7/256)Q5.

The exact systems are all r-coefficients of all five w-rows of

    J(F,P5+lambda3*P3+lambda1*A)+kappa*w=0,
    J(F,P7+lambda5*P5+lambda3*P3+lambda1*A)+kappa*w=0,

respectively, with J(X,Y)=X_r Y_w-X_w Y_r and kappa!=0. The additional
polynomials in F are arbitrary and have zero Jacobian with F. All rows
above w^4 vanish identically. The supplied generator was rerun with
`python3 solve_chart_system.py --higher`: 29 exact checks passed and
higher_residuals.json was regenerated. The new reproducer independently
constructs each Pj by exact Euclidean division and checks the determinant
against the Laurent-tail coefficients by direct differentiation.

Constant target translations are bijective on the entire parameter space.
For (2,5), Fnew=F+2lambda3/5 removes lambda3 and replaces lambda1 by
lambda1-3lambda3^2/10. For (2,7), Fnew=F+2lambda5/7 removes lambda5 and
replaces the lower constants by

    lambda3new=lambda3-5lambda5^2/14,
    lambda1new=lambda1-3lambda5*lambda3/7+5lambda5^3/49.

The translations only change U(0). Thus no zero-lambda stratum is lost.
The new lower constants remain arbitrary, including zero.

For explicit extraction of the finite algebraic equations, expand the
formal square root at w=infinity with leading part A and let
Phi_n=F^(n/2)+sum lambda_j F^(j/2). Its coefficients t1,...,t5 below
w^0 are obtained by the finite binomial formula

    [w^(-i)] F^(n/2)
      = sum_(j=(n+1)/2)^floor((3n+i)/4)
          binom(n/2,j) [w^(-i)] A^(n-2j) B^j.

Only powers of r and nonzero rational integers occur in the denominators.
The script generates this formula and all Ni without any fixed-parameter
sampling. After K+A2*W=rY, every Ni used below is polynomial.

## Laurent-tail reduction (prediction and first checked algebra, 20:29 UTC)

Write the omitted Laurent tail of
Phi(F)=F^(n/2)+sum lambda_j F^(j/2) as
L=sum_(i>=1) t_i(r) w^(-i). Its coefficients are rational in r with no
parameter denominator. Since J(F,Phi(F))=0, J(F,G)=-J(F,L).
I predict rows 4,3,2,1 are equivalent, successively, to

    t1=t2=0,  r*t3=C (constant),
    t4=(A2/r)*t3-kappa/(2r).

The nonintegral Euler exponents exclude rational homogeneous solutions at
rows 4,3,1; row 2 retains the genuine constant C. Define
N_i=-r*t_i+A2*t_(i-1)+A1*t_(i-2)+A0*t_(i-3), with t_j=0 for j<=0.
Then these rows become N1=N2=0, N3=-C, N4=kappa/2.
The generated formulas have no r poles after using K+A2*W=rY.
For n=5 (after an invertible target translation removing lambda3), N4 has
an explicit factor W. Thus, if this reduction verifies, nonzero kappa
forces W to be a nonzero CONSTANT, including exclusion of W=0 without
saturation. The n=7 N4 has a term proportional to r^3 Y^5 without W;
the same factor argument does not automatically extend.

## (2,5) proposed contradiction chain (20:31 UTC, before independent replay)

An invertible constant translation of F removes lambda3; lambda1 remains
arbitrary. The tail rows then give N1=N2=0, N3 constant, N4=kappa/2.
The exact N4 formula is

    N4=-(5W/64)*(r A0 W^3-A1 A2 W^3+4r A1 W^2 Y
                 -2 A2 U W^2+6r U W Y+2r^2 Y^3).

Thus W=z is a nonzero constant. Shift w by the polynomial L=Y/z.
In the new variable the cubic and quadratic have the shape

    A=-r*w^3+a2*w^2+a1*w+a0,
    B=z*(r*w^2-a2*w+q),  T=a1+2q, ell=lambda1/z^2.

All of a0,a1,a2,q,T are polynomials. No r-translation is being used, and
this is only an algebraic change for the residual proof. The shifted
Jacobian right side is -kappa*(w+L), so rows 4,3,2,1 are unchanged.
The reduced formulas predicted/obtained by exact expansion are

    N1=(z^3*r/128)*(-40a0 a2+40T^2-40Tq+40q^2-5zr+64ell),
    N2+(a2/r)*N1=(5z^3*r/128)*(8a0(2T-q)+a2 z),
    N4=-(5z^4/64)*(r a0-a2 T).

Put X=2T-q. N2 gives a2*z=-8a0*X. Since N4 is nonzero constant,

    a0*(r+8TX/z)=c != 0.

Hence a0=h is a nonzero constant and TX=(z/8)*(c/h-r), a degree-one
polynomial. Reducing N1 gives

    3T^2-2TX+X^2+(8h^2/z)X+(8ell/5)-zc/(8h)=0.

Either T is nonzero constant and X is linear, or X is nonzero constant
and T is linear. The respective degree-two leading coefficients are
X_lead^2 and 3*T_lead^2, both nonzero. Contradiction. This retains all
zero strata: nonzero values here are consequences of kappa!=0 and a
nonconstant product, not generic assumptions. Independent verification
of the complete chain is next.

## Next prediction for (2,7), before coefficient elimination

The W-factor used for (2,5) is absent before a rational w-shift, so I will
not assume W constant. I will use all four Laurent numerators and their
full bounded polynomial coefficients. The harmless polynomial shift
w_old=w+r rewrites the seven A parameters as

    A=-r*w^3+(a*r-1)*w^2+(b*r^2+d*r+a)*w
         +e*r^3+f*r^2+g*r+h.

The independent B data remain W (degree<=4), Y (degree<=5), U (degree<=7),
K=rY-(ar-1)W. The predicted highest coefficient of N3 is a nonzero
multiple of U7^4, so N3 constant should force U7=0 without a genericity
assumption. I will test this exact prediction and continue only with
certified divisions or exhaustive factor branches.

## New row for (2,7): row 0 is now used (20:40 UTC)

The first four rows have not yet forced W constant. I now include the full
fifth equation rather than extrapolating the (2,5) cutoff. Put

    N5=-r*t5+A2*t4+A1*t3+A0*t2.

After rows 4,3,2,1, direct differentiation gives

    [w^0]J(F,G)=kappa*A2'-6r*N5'-4N5.

In the polynomially shifted chart w_old=w+r, A2=ar-1 and the right side
is -kappa*(w+r). Hence row 0 is exactly

    N5=kappa*r/10+kappa*a/4.

The rational Euler homogeneous exponent is -2/3, so no extra rational
integration constant is discarded. Prediction: the top coefficients of
this previously unused equation close the square condition at the
r-infinity face and remove the remaining degree-three W stratum.

## (2,7) complete proposed chain (20:52 UTC; final independent replay pending)

All indices below are (N_i, r-degree), in the shifted chart w_old=w+r.
They refer to the exact polynomial numerator equations, with N3 constant,
N4=kappa/2 and N5=kappa*r/10+kappa*a/4. The first reductions are

    (3,28): 35 U7^4/128 -> U7=0;
    (4,28): -7 Y5^5/256 -> Y5=0;
    (3,26): 7 W4^6/1024 -> W4=0;
    (3,24): 35 U6^4/128 -> U6=0;
    (4,23): -7 Y4^5/256 -> Y4=0.

Here Wi,Yi,Ui are the polynomial coefficients of W,Y,U.

1. If W3!=0, (1,20)=35 e^2 W3^4/128 gives e=0. With weights
   wt(r)=2, wt(w)=1, F and G have degrees 10 and 35. On r=s^2,w=s*v,
   their leading polynomials are s^10 H(v),s^35 K(v), where

       H=(-v^3+bv)^2+W3*v^2+U5, deg K=21.

   The highest weighted Jacobian is zero, so 10 H K'-35 H'K=0.
   Thus K^2 is a nonzero constant times H^7 and H is a square.
   Its polynomial square root has the same polynomial part -v^3+bv;
   the remainder has degree<=2<3, hence W3=U5=0, contradicting W3!=0.
   This uses the FULL Jacobian, including row 0. Independently, the exact
   three-variable ideal from (1,19),(3,20),(5,21), after e=0, contains
   U5^7 and W3^10 (exact rational Groebner calculation).
   Consequently W3=0 unconditionally, then (3,20) gives U5=0 and
   (4,18) gives Y3=0.

2. If W2!=0, the following pure-power chain is forced:

       (1,16): e=0; (3,16): U4=0; (1,15): b=0;
       (1,14): f=0; (3,14): 7 W2^6/1024=0, contradiction.

   Thus W2=0, then (3,16) forces U4=0 and (4,13) forces Y2=0.

3. If W1!=0, the chain (1,12),(3,12),(1,11),(1,10) forces
   e=U3=b=f=0. Now deg_r F=2, deg_r G=7, with

       [r^2]F=M(w)^2+W1*w^2+(Y1-aW1)w+U2,
       M=-w^3+a w^2+d w+g.

   The coefficient of r^8 in the full Jacobian gives
   2 H K'-7 H'K=0. Again H is a square, and the remainder of degree<=2
   below the square of the cubic M must vanish. This contradicts W1!=0.
   Therefore W1=0; (3,12) gives U3=0 and (4,8) gives Y1=0.

4. W=W0=z is now constant. W=0 gives N4=-7 r^3 Y^5/256, which cannot
   equal nonzero kappa/2. Thus z!=0. The chain

       (1,8): e=0; (3,8): U2=0; (1,7): b=0; (1,6): f=0

   leaves exactly

       A=r M(w)+N(w),
       M=-w^3+a w^2+d w+g, N=-w^2+a w+h,
       B=r B1(w)+B0(w),
       B1=z w^2+(Y0-a z)w+U1, B0=z w+U0.

   Every remaining constant, including both Magnus constants, is retained.

### Final rational contradiction for the reduced (2,7) system

Put s=M*r+T0, T0=N+B1/(2M), and

    D=B0-N*B1/M-B1^2/(4M^2), so F=s^2+D.

G is a degree-seven polynomial in s over C(w), with leading coefficient 1.
The exact Jacobian equation J_(r,w)(F,G)=-kappa*(r+w) becomes

    2s G_w-D' G_s
       =-kappa*s/M^2+kappa*(T0/M^2-w/M).

The even part of G, after subtracting constant multiples of F^3,F^2,F,
is a rational H0(w), and coefficient s^1 forces

    H0'=-kappa/(2M^2).

A cubic M has a rational antiderivative of 1/M^2 only if all its roots
coincide. At a simple root alpha the residue is
-M''(alpha)/M'(alpha)^3. Three distinct roots would force the nonzero
linear polynomial M'' to vanish at all three; for a double root and a
simple root separated by d!=0, the simple-root residue of 1/M^2 is
-4/d^5 (for the monic-negative normalization), also nonzero. Thus after
a constant w-shift, M=-v^3.

The odd part yields

    D' R(D)=kappa*(w/M-T0/M^2),
    R(D)=(35/16)D^3+(15/8)delta5 D^2+(3/2)delta3 D+delta1,

with ALL delta parameters arbitrary constants. Since B1 has degree two
with nonzero leading coefficient z, b=ord_(v=0)B1 is one of 0,1,2.
The term -B1^2/(4M^2) dominates in D, so D has pole order 6-2b.
The two sides of the last identity have respective pole orders

    4(6-2b)+1 = 25-8b,        9-b.

For b=0,1,2 these are (25,9),(17,8),(9,7), always unequal. Their leading
coefficients are nonzero. This is the contradiction; all repeated-root,
zero-coefficient and zero-Magnus strata have been included.

## Scope and exact uses of the equations

The n=5 contradiction uses all coefficients of original rows w^4,w^3,w^2,w^1
and no row w^0. Row w^2 is used to retain r*t3=C and hence obtain the
constant N4 equation from row w^1; C itself may be zero. The new steps are
the W factor in N4 and the final degree-one product obstruction.

The n=7 proof uses every row w^4 through w^0. The explicit coefficient
indices in its chain are coefficients of Ni, each derived from those full
rows by the rational Euler identities. The two common-square steps use
the entire leading Jacobian, so row w^0 is essential to this certificate.
The final even/odd recurrence also uses the entire Jacobian. No preceding
row cutoff is asserted to be optimal, and no claim is made that row zero
is logically indispensable to every possible proof.

All polynomial changes here are invertible changes for the algebraic proof,
with their Jacobian right sides transported explicitly. The shift w_old=w+r
need not preserve the original descent ring and is not claimed to do so.
Its A coefficient map is

    (a,b,d,e,f,g,h)_old
      -> (a,b+2a,d-2,e+b+a,f+d-1,g+a,h)_new.

For B, Wnew=Wold, Knew=Kold+2r^2 W, Unew=Uold+r Kold+r^3 W,
and Ynew=Yold-rW. This is a bijection preserving the stated degree budgets.
The original full 26-parameter space is therefore covered.

Localization in C(r) and later C(w) is used only to deduce necessary
identities from polynomial identities. It discards no polynomial parameter
stratum. The r=0 behavior supplied by descent is retained in K+A2 W=rY;
the finite zeros of M are explicitly treated by residues and pole orders.
Every nonzero polynomial coefficient used for division is either the fixed
leading coefficient, z forced by kappa!=0, or an explicitly stated branch
whose zero branch is separately retained. No lambda, C, or generic
remainder coefficient is assumed nonzero. The final delta constants in
the rational recurrence are unrestricted, even if they do not coincide
with the initially normalized Magnus constants.

The actual theorem is emptiness of these two fixed normalized chart
systems over C. Their interpretation concerns the stated chart hypotheses
at ordinary degree pairs (32,80) and (32,112). No literature degree bound,
external theorem, web search, independent model, or repository promotion
is used. Original unrestricted JC2 remains OPEN.

## Final verification and deliverables

`PYTHONDONTWRITEBYTECODE=1 python3 solve_higher.py --all` completed with exit
status zero in 102.181 seconds. The transcript is `final_verification.log`.
It contains 144 PASS records, including every retained P1/P3/P5/P7 tail
comparison against direct polynomial differentiation, the two constant
target translations, all Euler reductions including row zero, the exact
coefficient chains and their zero branches, both leading-face support
bounds, the small rational Groebner oracle, direct differentiation after
rational square completion, and all three terminal pole contradictions.
The reproducer is standalone, writes no files, and uses only Python 3 and
SymPy with exact rational arithmetic. No modular reconstruction or sampled
parameter point is used. Python syntax and Markdown fence balance pass.

Reproducer SHA256: `d22f3c83b835a76669023d38a23f815d9625e2aa47fdca450a3a066b18627080`.

There is no remaining gap in the written fixed-system contradiction. The
two polynomial-leading-face lemmas and the rational residue/pole argument
are included in the written proof, with their algebraic identities checked
by the reproducer; a machine-checked formalization of those elementary
mathematical deductions is not claimed. The prior (2,3) certificate is
context only and is not a needed premise of either new contradiction.

All writes in this run were confined to the designated scratch directory.
No state-changing Git command, repository edit, web query, protected-host
action, model invocation or delegation occurred. Completed 2026-09-13
21:05 UTC, within the 55-minute bound.
