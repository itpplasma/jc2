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

## First gap

The first-mismatch theorem identifies and measures a failure after a finite
prefix; it does not show that a polynomial q must mismatch its formal germ.
The universal mixed-divisor exclusion is still OPEN.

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

Section-1 verification: 42 PASS, 0 FAIL in 3.876 s. All frozen mathematical
predictions matched. No rational Groebner basis or repository-wide gate ran.
