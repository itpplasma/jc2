# R7 contract repair: the missing s=3 quadratic, derived uniformly

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF**, independent review
pending. Base main `62278980268ee769e6295d32f57037064457132f`.
This repairs item 6 of `controller-uniform/reviews/r3-resj-uniform-astra-A-r4-continuation-opus.md`.
That review correctly found the previous all-r quadratic asserted without
a derivation. No missing checker from that earlier branch is relied on.

TERMINAL CLAIM: exclude the s=3 cyclic three-term family in the FULL
corrected normalized GGV system, not every (C_d).
ESTABLISHED: [D] normalized square and reconstruction; [C2] trichotomy,
full contact principal parts, origin estimate and infinity coefficient;
[M] scalar-unit descending recursion and its grading.
FIRST GAP: s=1 remains outside this proof; arbitrary mixed profiles and
b*eta!=0 remain open. The new quadratic does not settle uniform (Res_j).
FALSIFIER: a full solution in the family below, or failure of the displayed
symbolic residue identities/resultant.
FORBIDDEN INFERENCES: translating the marked origin; assuming real q
coefficients; deleting either leading root; no-contact or all-contact
claims without their scope; a finite-r computation as a uniform proof.
CHECK: `check_r7_b16_s3_repair.py`: 14 exact symbolic checks, 0 FAIL,
0.274 seconds; direct original-square local oracle. No Groebner basis.

## 1. Hypotheses and theorem

Use the canonical names m=q(0)=mu3, b=A'(0)=mu2 and eta=[y^2]A;
eta is Route B's c, NOT the miner's c=m. Assume m=eta=0, b!=0,
q monic, degree d>=3, q'(0)=0, A(0)=0, A'(0)=b, mu1=mu0=0,
and EVERY coefficient of

 E=6(A-q^2/4-by/6)^2-4yAA'-b^2*y^2/6+byq^2

vanishes. Let a=[y^(2d)]A and theta=1/2-1/(8a), so theta^2=d/3.
Thus theta is real and nonzero at both roots, although q and b are complex.
Let T=q'/q-2yq0'/q^2, using the polynomial reconstruction [D].

**Theorem.** For every positive odd integer r, put k=(3r+1)/2 and
 d=k+2r=(7r+1)/2. No such solution has

    q=y^k(y^(2r)+p*y^r+h),       p,h in C.

All p=0, h=0 and repeated-root strata are included.

## 2. A noncircular replacement for the unsupported all-contact identity

We recall a full proof of the all-contact exclusion used below. This is
an alternative to the unproved theta identity in the reviewed A3 draft;
it agrees with the separately reviewed [C2] section 4 argument.

Write q=y^k H, H(0)!=0, with every nonzero root a contact, and put
Delta=A-3q^2/4, F=Delta/y, h0=deg H and t0=deg rad(H).
At a contact of multiplicity e, the original square forces
ord Delta=4e-1 (m=0). At zero F'=O(y^(2k-2)). Hence

    y^(2k-2)*H^4/rad(H)^2 divides F'.

Since deg F'=2d-2=2k+2h0-2, this gives h0<=t0. Thus H is squarefree
and F'=nu*q^2/y^2, with nu=(2d-1)(a-3/4). The pole denominator of T
has degree 2h0, whereas T=O(y^(2k-2)) at zero and T~theta/y at infinity.
Consequently h0>=k, i.e. d>=2k. H=1 is already impossible: T would
have no finite poles and would vanish at infinity while theta!=0.

Write A=yU and H(0)=u. At n=2k-1, the original square divided by y^2
has coefficient (2-4n)b*[y^n]U-(3/2)b*u^2. Its vanishing gives
[y^(2k-1)]U=-3u^2/(4(4k-3)). Comparing the first coefficient of F'
therefore gives

    nu=-3(2k-1)^2/(2(4k-3)).

At either leading root a<=1/12. Combining this with d>=2k would require
4(4k-1)(4k-3)<=9(2k-1)^2, impossible because their difference is
28k(k-1)+3>0. This proves the m=0 all-contact exclusion for every d.
For m!=0, all-contact gives q^2|A, hence A=a*q^2 and
b=A'(0)=2a*q(0)*q'(0)=0. No theta identity from the failed A3 draft is used.

## 3. Cyclic reduction and complete coverage of the root labels

If h=0, ord_0 q>=k+r. The general pole budget gives
 deg q>=2 ord_0 q: the denominator of T has degree at most
2(d-ord_0 q), its numerator vanishes to order at least
2 ord_0 q-2 at zero, and T~theta/y. But d=k+2r<2(k+r), a contradiction.
So h!=0 below.

The descending high-row recursion uses only scalar units. Its grading
for drops r,2r and m=0 forces A=yU(z), z=y^r; no coefficient is
inverted. Hence T=y^(r-1)*tau(z). This also follows from
4A(1-2yT)=q^2+4by once the grading is known. The origin and infinity are

    tau(z)=O(z^2) at z=0,     tau(z)=theta/z+O(z^-2) at infinity.

Each root of z^2+pz+h gives an entire r-orbit of q roots with the same
A-vanishing label. If the quadratic has a double root there is only one
orbit. With no contact, tau has at most one simple pole, which cannot
have these origin and infinity orders; with contact, every nonzero root
is a contact, excluded in section 2. Thus the roots are distinct.

With two distinct orbits, no contacts allow at most two simple poles,
again impossible for a proper rational function vanishing to order two
at zero. Two contact orbits are excluded by section 2. There is exactly
one contact orbit. If the other were regular, tau would have just one
double pole, also impossible. The second orbit is therefore simple-A.
This label argument requires no separated-sector theorem or finite scan.

A NONZERO SCALING of y makes the contact z-root 1. Re-normalize q to
be monic and call the other root t, with t!=0,1. This is not a translation;
theta and the two leading-root choices are unchanged. Thus

    q=y^k(y^r-1)(y^r-t),
    tau(z)=theta*z^2/((z-1)^2*(z-t)).                      (1)

There is no undetermined numerator in (1): properness and the exact
origin zero force it to be theta*z^2.

## 4. The missing certificate

Residues transform by T(y)dy=tau(z)dz/r. At a simple-A root, the residue
is 1, so (1) gives, with w=theta/r,

    w*t^2=(t-1)^2.                                       (2)

At the contact y=1, direct differentiation gives

    q'(1)=r(1-t),    q''(1)/q'(1)=4r+2r/(1-t).

The double-pole coefficient of T is theta/(r^2(1-t)). The FULL contact
principal part from the original square is -2b/(3q^2)-2q'/q. Matching
its double coefficient first gives b=-3theta(1-t)/2. Matching its
simple coefficient next gives

    theta*(7-6t)+2r*(1-t)^2=0.                            (3)

For completeness, the actual simple coefficient is
 theta*(1-2t)/(r*(1-t)^2), while the required one is
 2b*q''(1)/(3*q'(1)^3)-2. Substitution gives (3) exactly.
Only r, t, 1-t and q'(1) have been divided by; all are nonzero here.

Equations (2),(3) imply 2t^2-6t+7=0. The exact polynomial resultant is

 Res_t(2t^2-6t+7, w*t^2-(t-1)^2)=49w^2-22w+9.            (4)

But

    49w^2-22w+9=49(w-11/49)^2+320/49>0  for real w.

Since w=theta/r is real for both leading roots, this contradicts (4).
This proves the theorem uniformly, including r=1. The complex locations
t were never assumed real. The coefficient 49 is now derived from the
original contact principal parts, not asserted from an absent elimination.

## 5. Evidence and boundaries

[D] `h2ii-family-resj-astra-20260914.md`, sections 3-4.
[C2] `r3-resj-uniform-astra-c2-20260914.md`, sections 1 and 4;
review `controller-uniform/reviews/r3-resj-uniform-astra-b-r4-opus.md`.
[M] `r5-resj-miner-astra-20260914.md`, sections 1-3; all scalar pivots
are units on both roots, so the grading argument includes zero p or h.
The identified gap is item 6 of the A-r4-continuation review named above.

The checker independently solves the local coefficients of the ORIGINAL
square at y=1 before testing the principal parts, differentiates the
actual profile, and computes the resultant symbolically in w. One test
initially compared expanded and factored SymPy objects with structural
`==`; replacing that comparison by the zero difference fixed the test.
No mathematical prediction changed. No independent referee or full gate
has yet reviewed this new repair.

## First gap

The s=1 profile is not decided by this residue calculation. Its asserted
resultant gcd in the older continuation remains unsupported unless the
explicit elimination is supplied. Neither the arbitrary mixed-profile
problem nor b*eta!=0 is solved here. No status promotion of B16 or JC2.

## Controls

The h=0, p=0 and quadratic-double-root cases are treated before division.
The nonzero scaling retains the marked origin. Both theta signs occur in
the final real contradiction. b=0 homogeneous and cubic GGV families are
outside the theorem and are not removed. No solution of a relaxation is
represented as a full normalized solution; the local conditions are used
only as necessary consequences in a contradiction proof.
