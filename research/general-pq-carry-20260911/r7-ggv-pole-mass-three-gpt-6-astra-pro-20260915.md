# R7 continuation: reduced denominator degree three is empty in both m strata

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
Here c=[y^2]A, NOT the miner's variable c=m. The arbitrary mixed sector,
B16 and unrestricted JC2 are not claimed. This proof excludes ell=3 in
both m strata; its new scope beyond the inspected R8 minimal-pole-mass
result is m!=0. The m=0 overlap is an independent certificate, not claimed
as a new sector theorem.

```text
TERMINAL: exclude every full normalized c=0,b!=0 solution, all d>=3.
ESTABLISHED: C2 pole classification; R6 full-system degree bounds;
  both-strata canonical infinity section, with its argument exposed below.
CHECKPOINT: ell=3 is empty for both m strata and both leading roots.
FIRST GAP: unbounded denominator degree remains unrestricted.
FALSIFIER: a failed Bezout certificate, an omitted complex quartic root,
  or use of the R6 cutoff without the full equation.
FORBIDDEN: finite tests => all d without cutoff; root reality; local CRT
  polynomiality => full residual; divide by m; publish unreviewed as proved.
CHECK: check_r7_ggv_pole_mass_three.py, 40 PASS, 0 FAIL in the delivery run.
```

## 0. Provenance and delivery boundary

Main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Designated branch:
worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.
Its infinity and ramification continuations were read at d3e71e09; the
subsequent m=0 and m!=0 critical-orbit notes were also read before this
checkpoint. The current R7 inventory and relevant R8 mixed continuations
were inspected. No preexisting researcher/controller file is changed.

Relative references in this research directory:
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1.
[R6] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, Theorem 3;
review controller-uniform/reviews/r6-mixed-moment-astra-opus.md.
[I] r7-ggv-infinity-rigidity-gpt-6-astra-pro-20260915.md, Theorem 1;
also r7-ggv-infinity-descent-gpt-6-astra-pro-20260915.md, Theorem 1.
[R8] r8-mixed-minimal-pole-mass-astra-20260916.md on
worker/r8-mixed-infinity-residual-astra-20260916, blob
98fb4f298b09ac91499afd3d05c5e578327efde7. It already excludes m=0,h=1,
s=2k-3 for all k, at d>=4; it explicitly does not treat m!=0.

GitHub reads work, but no write action is exposed and the Git connectivity
test fails DNS. The associated Git commits are LOCAL ADDITION-ONLY DELIVERY
commits, not descendants pushed to the remote repository. No repository
wide gate, independent referee, main/max edit, or remote push is claimed.

## 1. Exact full-system hypothesis and proved cutoff

Let q,A in C[y], q monic of degree d>=3, deg A=2d, and b!=0. Require
q(0)=m,q'(0)=0,A(0)=-m^2/4,A'(0)=b,[y^2]A=0 and every coefficient of

 B0=mq/4-by/6,
 E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2=0.

Put C=q^2-2mq+4by,T=(1-C/(4A))/(2y),R=1-2yT.
[C2] supplies T=O(y^2) at zero, T=theta/y+O(y^-2) at infinity,
theta^2=d/3, and reduced denominator P=H^2 S. H includes contacts with
full q-multiplicities; S is the squarefree simple-A noncontact factor.
Let h=deg H,s=deg S,ell=2h+s. Regular noncontacts, and repetitions of q
at a simple-A location, are retained.

The contact-free sector is already excluded by C1 (or the C5 modulus).
Thus ell=3 forces h=s=1 in any surviving profile. R6, using the FULL
residual, gives

 m!=0: d<=6h+3s-1=8;
 m=0:  d<=5h+2s-k+1<=6, k=ord_0 q>=2.

The exact origin order 2k-2 and numerator degree two actually force k=2.
It therefore suffices to exclude d=3,...,8 in this same pole profile.
This is a proved reduction of all degrees, not finite extrapolation.

## 2. The complete complex pole profile

Scale the simple-A location beta to 1, by y=beta*z and the corresponding
monicity/scalar weight changes. This preserves the marked origin and theta;
it is not a translation. Write the contact alpha=1+t. Numerator degree,
origin vanishing and residue one at y=1 force

 T=t^2 y^2/[(y-1-t)^2(y-1)], theta=t^2, 3t^4=d.        (1)

Physical admissibility requires t(1+t)!=0; neither factor is divided out
in the certificate. Work in the full etale algebra

 B_d=Q[t]/(t^4-d/3), r=1-2t^2,
 r^(-1)=(1+2t^2)/(1-4d/3).                            (2)

This retains all four complex roots, including both signs of theta.
The algebra need not be a field. The displayed inverse is valid for every
d>=3; all other divisions below are by positive integers.

## 3. The infinity coefficient forced by the full system

The unique formal monic section at infinity is

 U'/U=3yT^2+R'/(2R),
 U=y^d+...+u_1 y+u_0+O(y^-1).                         (3)

Every full lift satisfies q'(0)=u_1 in BOTH m strata. To see this directly,
let Ahat=U^2/(4R). Expansion of the original square on reconstruction gives

 L_T A=b(1+3yT)-(3/2)mqT, L_T=partial_y-6yT^2,
 L_T Ahat=0.

The forcing has infinity degree at most d-1. A and Ahat have the same
leading term. Since L_T(y^j)=(j-2d)y^(j-1)+lower, every term in their
difference of degree strictly between d and 2d vanishes. Consequently
A-Ahat=O(y^d), and reconstruction gives (q-m)^2-U^2=O(y^d).
Monicity implies q-m-U=O(1). Thus q-m and U have identical strictly
positive polynomial parts, proving q'(0)=u_1 without division by m.

For a finite computation let x=1/y, tau=T(1/x)/x, rho=1-2tau, and
U=y^d sum v_n y^-n. Then

 tau=t^2/[(1-(1+t)x)^2(1-x)],
 G=x rho'/(2rho)+d-3tau^2=sum_(j>=1) g_j x^j,
 v_0=1, n v_n=sum_(j=1)^n g_j v_(n-j), u_1=v_(d-1).   (4)

An independent checker route solves H'=6yT^2H first and then takes the
monic formal square root of (R/r)H; it does not compute G.

## 4. Six expanded Bezout certificates

The companion JSON records U_d(t)=u_1 in B_d and explicit a_d,b_d in Q[t]
for every d=3,...,8, with

 a_d U_d+b_d(3t^4-d)=1.                               (5)

All coefficients and their denominators are supplied as plain text.
Every identity is verified by polynomial expansion, independently of the
extended-gcd algorithm. For example

 U_3=-(216t^3-215t^2-1152t-793)/9.

Thus u_1 is nonzero at every complex root of (1), contrary to q'(0)=0.

**Theorem.** Every full normalized c=0,b!=0 solution of degree d>=3 has
ell>=4. The entire ell=3 sector is empty in both m strata and at both
leading roots, without a bound assumed on regular-root locations.

Proof: the exhaustive pole classification, full-system cutoff and (5).
This excludes a fixed pole sector at all degrees; it is NOT an exclusion
for arbitrary pole mass or a proof of B16. QED.

## Verification, predictions and controls

The initial prediction allowed a possible inadmissible t=-1 exception at
d=3; all six actual gcds are one, so no exception occurs. A predecessor
checker compared an integer gcd of content 3 to 1 when checking etaleness.
Testing degree zero over Q repairs that software normalization error;
none of the mathematical expressions changed.

The current standalone checker gives 40 PASS,0 FAIL. It checks the original
square syzygy, the simple-A residue, both horizontal constructions and all
expanded certificates. The degree-zero arbitrary-b family and both d=3
homogeneous leading branches survive outside the theorem's hypotheses.
The known degree-48/243 CRT profiles already violate the full R6 cutoff;
[I]'s u_1 tests separately reject their full lifts. No principal-part or
polynomiality-only construction is accepted as E=0.

Abhyankar, triangular and Jacobian-zero brackets are checked at their
actual scope only. Completion, finite-row, near-Keller and extreme-row
chart controls acquire no asserted scalar transfer. No rational Groebner
basis, reality assumption, genericity condition or unproved cutoff is used.

## First gap

Exclude the full profile equations at unbounded ell>=4. Nothing in (5)
justifies extending a finite certificate to those higher pole sectors.
