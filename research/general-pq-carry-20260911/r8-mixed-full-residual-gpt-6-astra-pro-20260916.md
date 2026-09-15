# R8-3: full residual, exact jet transfer, and delayed CRT controls

Assume characteristic zero, c=0, b!=0, q(0)=m, q'(0)=0,
A(0)=-m^2/4, A'(0)=b, [y^2]A=0. Polynomial solutions have q monic
of degree d>=3 and deg A=2d; both leading roots are retained. Germ
statements explicitly allow formal series, and are NOT polynomial
solutions. The nondegenerate m!=0 germ theorem additionally assumes
q_2!=0; its zero stratum is retained by the exact identity (3), not
excluded. Status: AUTHOR PROOF for the stated lemmas; terminal arbitrary
mixed-divisor exclusion OPEN. No independent referee promotion is claimed.

```
TERMINAL: exclude every normalized c=0, b!=0 polynomial solution with
  at least two noncontact nonzero locations, both m strata and roots.
ESTABLISHED: reviewed R3/C1-C5 reconstruction and contact trichotomy;
  reviewed R5/R6 CRT controls and full-system degree bounds; R7 origin rows.
FIRST GAP: incompatibility of ALL full rows for unbounded pole mass.
FALSIFIER: an incorrect first-mismatch coefficient; a delayed CRT family
  accidentally being declared a full solution or excluded by a prefix.
FORBIDDEN: nonzero polynomial => nowhere zero; finite jets => E=0 without
  a proved degree bound; deleting q_2=0, m=0, or a leading root.
CHECK: check_r8_mixed_full_residual.py, original-square oracle, <60 s.
```

Base: main 5d318ba7f4a2e9122596464bc1573449ae78a9a3. Branch:
worker/r8-mixed-full-residual-gpt-6-astra-pro-20260916.
Reconciled main 6b6dafcc3baa6173eafed4ac63af519394ca773e before section 2;
its new r7-route-b-lanes-opus.md review confirms the inherited R7 row scope.
References are relative to research/general-pq-carry-20260911/.
[C1] r3-resj-uniform-astra-c1-20260914.md, Theorem 3.1, equations (7)-(9);
review controller-uniform/reviews/r3-resj-uniform-astra-b-r4-opus.md.
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1.
[R6] r6-mixed-moment-gpt-6-astra-pro-20260915.md, Lemma 1 and Theorem 2;
[R6F] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, Theorem 3;
review controller-uniform/reviews/r6-mixed-moment-astra-opus.md.
[R7] r7-mixed-origin-rows-astra-20260915.md, Lemmas 1-2.
The global-connection lane's handoff was read; its rational-descent and
square-class lemmas are not reproved or used as an emptiness theorem.

## 1. An all-order first-mismatch theorem

Use exactly the original square

 B0=mq/4-by/6,
 E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2,
 C=q^2-2mq+4by, R=1-2yT, A=C/(4R).                     (1)

[R6] Lemma 1 gives, on this reconstruction,

 E=-4Ay F_T,
 F_T=A'-6yT^2 A-b(1+3yT)+(3/2)mqT.                    (2)

This equivalence is an input, not a new obstruction.

**Lemma 1 (exact difference, including every zero stratum).** Fix T and
put z=q-m. For ANY series perturbation delta, with R a unit, set

 D_A=(2z delta+delta^2)/(4R),
 D_F=D_A'-6yT^2 D_A+(3/2)mT delta.

Then

 E(q+delta)-E(q)=-4y[(A+D_A)D_F+D_A F_T].              (3)

Here E(q) means the square (1) evaluated on A=C(q)/(4R). This identity
has no nonzero-jet or m!=0 hypothesis. Proof: C(q+delta)-C(q) is exactly
2z delta+delta^2; apply (2) twice and subtract. QED.

**Theorem 2 (first mismatch with a full formal germ).** Let qhat,Ahat
solve (1) formally, with the same fixed T and b,m.

(a) If m=0, qhat=eta y^k+O(y^(k+1)), eta!=0, k>=2, and
T=O(y^(2k-2)), then for q-qhat=epsilon y^L+O(y^(L+1)),
L>k and epsilon!=0,

 ord_0 E=L+k+1,
 [y^(L+k+1)]E=-2b(L+k)eta epsilon.                    (4)

(b) If m!=0, qhat=m+eta y^2+O(y^3), eta!=0, T=O(y^2),
and L>2 as above, then

 ord_0 E=L+2,
 [y^(L+2)]E=(m^2/2)(L+2)eta epsilon.                  (5)

Proof. In (a), D_A=(eta epsilon/2)y^(L+k)+O(y^(L+k+1)).
The derivative gives the unique lowest term of D_F, since
6yT^2 has order >=4k-3. In (3), F_T(qhat)=0 and
Ahat+D_A=by+O(y^2); multiply the leading terms to get (4).
In (b), D_A=(eta epsilon/2)y^(L+2)+O(y^(L+3)). The additional
mT delta term has order >=L+2, strictly greater than D_A' at L+1.
Now Ahat+D_A=-m^2/4+O(y), yielding (5). No higher coefficient is
assumed generic. All asserted leading coefficients are nonzero. QED.

The q_2=0 stratum in (b) is NOT dismissed. If ord(qhat-m)=ell>2,
(3) is still exact; the derivative term and mT delta can have competing
orders and their sum may cancel. Formula (5) must not be used there.

**Lemma 3 (existence of the comparison germs).**
(a) Let T=tau y^(2k-2)+O(y^(2k-1)), tau!=0. There are exactly two
formal qhat of order k, differing by sign, with the normalized full E=0.
Choose eta with

 eta^2=-2b(4k-3)tau/k.                                 (6)

Proof. The formal linear equation
V'=6yT^2 V+1+3yT, V(0)=0, has a unique solution by coefficient recursion.
Set Ahat=bV and qhat^2=4b(VR-y). Integrating its first nonzero term gives
V=y+3tau y^(2k)/(2k)+O(y^(2k+1)), hence (6).
The square root of a unit in C[[y]] exists uniquely for each leading sign.
Equation (2) then gives E=0. These are germs, NOT rational or polynomial
solutions. This proof does not invoke global rational-connection descent.

(b) Write T=tau2 y^2+tau3 y^3+O(y^4), m!=0. If

 eta^2=m^2 tau3/2-5b tau2 !=0,                          (7)

then for either eta there is exactly one full formal qhat=m+eta y^2+O(y^3)
on reconstruction (1). Proof: direct expansion of (1) gives
[y^4]E=m^2(eta^2+5b tau2-m^2 tau3/2), and every lower row is zero.
For n>=3, (3) shows that the new coefficient [y^n]q has multiplier
m^2(n+2)eta/2 in row y^(n+2), nonzero in characteristic zero. Successive
rows therefore determine every coefficient uniquely and all rows vanish.
If the right side of (7) is zero, this recursion is not invertible; no
nonexistence conclusion is made for that zero stratum. QED.

## 2. CRT controls can postpone the full-residual failure

The following theorem concerns RELAXATIONS, not GGV solutions. It sharpens
[R6] Theorem 2 by imposing arbitrarily many actual E rows at the origin.
It does not reprove that theorem's contact or squarefree-D calculations.

**Theorem 4 (delayed CRT families).** Fix integers L>=3 and d>=L+8.
For EACH theta with 3theta^2=d and each sigma with sigma^2=theta, put

 beta=1/(1+sigma), P=(y-1)^2(y-beta),
 D=P-2theta y^3, T=theta y^2/P, tau_i=[y^i]T.           (8)

For m=0 take any b!=0. For m!=0 take any b,m!=0 satisfying the explicit
nondegeneracy m^2 tau_3/2-5b tau_2!=0. There are one-parameter families
with q monic of degree d, A polynomial of degree 2d, both leading roots,
all normalized IC, complete contact principal parts at 1, residue 1 at
beta, and only regular noncontacts elsewhere, such that GENERICALLY

 m=0:   E=gamma_lambda y^(L+3)+O(y^(L+4)),
 m!=0:  E=gamma_lambda y^(L+2)+O(y^(L+3)),              (9)

with gamma_lambda a nonconstant affine function. Every earlier full
E row vanishes identically in lambda. For all but finitely many lambda,
q/y^2 (m=0) or q (m!=0) is squarefree, giving respectively d-4 or d-2
regular nonzero locations. NO lambda is a full solution E=0.

Proof. The calculations of [R6] Theorem 2 give: beta!=0,1; D is squarefree
and coprime to y(y-1)(y-beta); Res_beta T=1. At 1 its double-pole coefficient
is t2=theta/(1-beta), and its residue is theta-1. These assertions hold
for both square roots sigma and both theta, for every integer d>=11.
Choose t with t^2=-2b/(3t2), and set r=(m-(theta+1)t)/t2. Choose a square
root v of m^2-4by in C[y]/(D), retaining all square-root choices. As D is
squarefree, such v exists by evaluation at its three distinct roots;
no division by v is made. In particular m+v is a unit modulo D.

Let qhat be a comparison germ from Lemma 3, with either leading eta.
Let q_* be the unique polynomial of degree <n=L+7 satisfying

 q_*=qhat (mod y^L),
 q_*=t(y-1)+(r/2)(y-1)^2 (mod (y-1)^3),
 q_*=0 (mod y-beta), q_*=m+v (mod D).                  (10)

The four moduli are pairwise coprime. Define

 M_L=y^L(y-1)^3(y-beta)D,
 q_lambda=q_*+M_L(y^(d-n)/(1-2theta)+lambda),
 A_lambda=(q_lambda^2-2m q_lambda+4by)P/(4D).           (11)

Monicity, degree, polynomiality, IC, leading-root and root-type assertions
follow exactly as in [R6]: the only changed modulus is the larger power
of y, which strengthens its original IC. In particular no unprescribed
root of q can be a root of D; at every such noncontact q-root gamma,
C(gamma)=4b gamma!=0, so A(gamma)!=0. The source eta remains nonzero.
The contact derivative t is nonzero. The possible extra multiplicity at
beta is retained, and is absent except at finitely many lambda.

For completeness, generic squarefreeness is not dimension counting.
Write qbar=q_*+M_L y^(d-n)/(1-2theta). Outside the base points a repeated
root of qbar+lambda M_L must be a zero of qbar'M_L-qbar M_L'. This
polynomial is nonzero because qbar/M_L has a pole at 1. Hence it has
finitely many roots, each giving at most one lambda. At 1 the fixed
nonzero derivative applies; at beta the derivative varies affinely;
at zero the prescribed leading jet applies. This proves the assertion.

Since d-n>=1 and [y^L]M_L=-beta^2, the first possible mismatch is

 epsilon_lambda=[y^L](q_*-qhat)-beta^2 lambda.          (12)

For every lambda except its unique zero it is the first mismatch.
Theorem 2 gives (9), with gamma_lambda=-2b(L+2)eta epsilon_lambda for
m=0 and gamma_lambda=m^2(L+2)eta epsilon_lambda/2 for m!=0. The lower
rows vanish also at the exceptional parameter, either by (3) or because
they are polynomial identities in lambda.

Finally there is no full solution even at that parameter: [R6F] (8)
forces d<=5h+2s-k+1=6 for this m=0 profile h=s=1,k=2, and [R6F] (9)
forces d<=6h+3s-1=8 for m!=0. Here d>=11. These are cited full-system
bounds, not a new exclusion theorem. They hold also at repeated-root
parameters; no genericity is needed to apply them. QED.

**Corollary 4.1 (borderline d=L+7, including d=11).** Let L>=4, d=L+7,
and construct (8),(10) with fixed b0,m0 and comparison germ qhat as above.
For zeta!=0 put

 q_zeta=zeta q_*+M_L/(1-2theta),
 b_zeta=zeta^2 b0, m_zeta=zeta m0,
 A_zeta=(q_zeta^2-2m_zeta q_zeta+4b_zeta y)P/(4D).      (13)

The same conclusions hold generically, with first failed row L+3 for
m0=0, or L+2 for m0!=0. Indeed the comparison germ is zeta qhat:
scaling (q,m,A,b) by (zeta,zeta,zeta^2,zeta^2) scales E by zeta^4 and
preserves T. Modulo D and at the contact all data scale in this manner.
The monic completion in (13) does not change these congruences. Now

 epsilon_zeta=zeta[y^L](q_*-qhat)-beta^2/(1-2theta),    (14)

which is not identically zero, including when its linear coefficient
vanishes. The finite bad-parameter proof and the full-system exclusion
from Theorem 4 apply unchanged. At d=11,L=4 this gives genuine complex
polynomiality controls passing every E row through y^6 when m=0, with
first failure at y^7. For the nondegenerate m!=0 controls the first
failure is y^6. These are NOT degree-11 GGV solutions. QED.

Consequences. The root multiplicity profile alone does not determine a
first nonzero origin row: its free jets matter. For fixed d, (11) gives
possible first failures 6,...,d-5 on m=0 (and 5,...,d-6 on the stated
m!=0 stratum); (13) adds respectively d-4 and d-5 when b,m may scale.
In particular no degree-independent finite origin prefix, added to all
these local data and polynomial A, implies E=0 or emptiness. The first
unmatched row is an affine polynomial with an actual zero, not a
nowhere-zero certificate. This refutes that proposed inference only;
it does not refute a degree-dependent all-row argument.

### Exact calibrations

The R5 degree-48 control has T=4y^2/((y-1)^2(y+1)), b=-3, m=0,
eta=2sqrt(15). From the ORIGINAL square, independently of higher jets,

 [y^6]E=60sqrt(15) q_3-1008.

Its original q_3=0 gives -1008. Replacing q_3 by 28sqrt(15)/25 kills
this row. With q_4=0 the new exact result is

 ord_0 E=7, [y^7]E=-281664/125.                       (15)

Both choices embed in polynomial degree-48 CRT constructions: impose the
specified jet modulo y^5 and keep the other three R5 CRT moduli. Their
total degree is 13<48, so the same monic completion exists. This does
not assert that either jet is a full GGV solution.

The checker also constructs complete degree-11 polynomials over two
explicit good prime fields, for BOTH m strata and L=3,4, then computes
ALL coefficients of the ORIGINAL E. It verifies polynomiality, IC,
leading equation, contact/simple-A/regular types, squarefreeness, vanishing
of every earlier E row, and the predicted nonzero first coefficient.
These finite-field examples are calibration CONTROLS, not characteristic-zero
unit-ideal certificates or substitutes for the preceding CRT proof over C.
The degree-11 characteristic-zero assertion is proved by (10)-(14).

## 3. A profile-dependent stopping bound, not a fixed prefix

**Corollary 5 (to the reviewed compression [C1]).** On the complete
local/polynomiality locus of [C1] (9), including the leading equation,
let q=y^k HJ, with h=deg H, j=deg J and s=deg S as there. It suffices
for E=0 to impose all origin coefficients through the following degree:

 m=0:  2k+2j-s;             m!=0: 2j-s-1.              (16)

Proof. [C1] gives E=-(B/8)y^nu H^4 S^2 Z, B=C/D, with
nu=2k, ord_0 B=1, deg Z<=2j-s-1 for m=0, and
nu=4, ord_0 B=0, deg Z<=2j-s-5 for m!=0. H,S are units at zero.
Thus nonzero E has order at most nu+ord_0 B+deg Z, exactly (16).
If the bound on deg Z is negative, E is already zero on that locus.
This is a consequence of the reviewed theorem, not a new proof of it.
The raw square (1) has degree at most 4d, not 4d+1. QED.

An exact finite polynomial system for a chosen profile is therefore
[C1] (9), its stated saturation (including all repeated-J and zero
coefficient strata), together with the rows (16). Using [R7] Lemma 1,
those rows are computed without rational roots by

 E_n=(6-2n) sum_(i=0)^n A_i A_(n-i)
          -sum_(i=0)^n A_i L_(n-i)+(3/8)[y^n](q^2 C).

No Groebner computation of this system is claimed. Corollary 5 is a
finite stopping rule; proving this finite system inconsistent uniformly
in the unbounded profile is still the terminal missing step.

## First gap

Theorem 4 is a negative result for the proposed fixed-prefix mechanism,
not the requested arbitrary mixed-divisor exclusion. A profile-dependent
prefix is complete by Corollary 5, but its uniform incompatibility is
unproved. The nondegenerate m!=0 comparison germs do not resolve q_2=0;
that stratum remains included in the exact residual system. No restriction
on complex root locations or a missing coefficient may be added silently.

## Controls and verification

The checker constructs E from its original square, not from (2)-(5).
It checks the general difference identity, the new m!=0 first row, and
first-mismatch coefficients with both m strata, several k,L, and nonreal
jets. The finite cases are regressions; the valuation proof is uniform.
The q_2=0 stratum is checked through (3), never through an invalid division.
The b=0 homogeneous solutions at both f_d roots and the d=3 family survive.
Divisibility-only controls fail the original E. Abhyankar, triangular and
Jacobian-zero chart controls are checked as out-of-class identities.
There is no claimed scalar image of the completion, finite-row, (32,48)
near-Keller or extreme-row controls; no descent or chart assertion is made.
No row prefix is declared sufficient without [C1]'s full degree bound.

Verification: section 1 gave 42 PASS, 0 FAIL; sections 1-3 together give
186 PASS, 0 FAIL in 3.868 seconds. All frozen predictions matched.
The degree-11 field probes are controls only; the controller's d<=8
characteristic-zero emptiness certificates were not rerun. The delayed
controls are non-solutions and do not contradict those decisions.
No rational Groebner basis, repository-wide gate, or independent review
of this contribution has been claimed.
