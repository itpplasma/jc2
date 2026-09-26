# R7 E=0, AM chain length 3: (k,m,e)=(3,9,3), degrees (18,27) — no member constructed

- Claim: none established. This is a structural/negative checkpoint, not a theorem. The natural
  symmetric ("odd") ansatz for a chain-length-3 Henon-type member is REFUTED (it cannot satisfy
  Lemma R's root pattern); the general (non-symmetric) existence question stays OPEN.
- Status: OPEN. The refutation of the symmetric ansatz is EXACT-COMPUTATION-SCOPED (sage, degree
  and parity checks, `check.sage`/`check.log`); everything else here is AUTHOR-PROOF derivation,
  unreviewed.
- Base commit: `3a495f80` (checkout HEAD at start). No git writes.
- Cell (FA/10 s.3, R7 (iii)): R7 E=0, AM chains of length >=3, smallest (k,m,e)=(3,9,3).
- Mechanism attempted: write the chain-length-3 line explicitly as a Henon-type composition of
  three triangular shears (degree-3 each) and impose Lemma R's (x-a)Q(x)^2 pattern directly on
  the resulting degree-27 polynomial, instead of solving the AM approximate-root recursion.
- Depends on: w7r2 Lemma R (root pattern g(x,0)=c(x-a)Q(x)^2, N=(km-1)/2, AP, reviewed); bb1
  Theorem P s.6 "next decisive test" (names this cell and the Henon-type obstruction); AMS (QC,
  used only to justify that a triangular-shear image of a line is again an embedded line).
- Controls, and where each fails for this construction: punctured-plane C*xC pairs — no Lemma-R
  line at all, fails before Step 0. Danielewski etale A^2->Y_(l+1) — target is not A^2, no AM
  divisibility, fails at Step 1. Fold cusp W=(z^3+wz,w) — not a joint-reflection union, fails at
  Step 0. Briancon — no mate/rho, fails at Step 0. 3D control (docs/control-normalization.md) —
  no plane line and no AM theorem in C^3, fails at Step 1. RK maps — no Theorem A hence no (B),
  fails at Step 0. None of these controls bears on the parity obstruction found below, which is
  internal to the chain-length-3 construction itself, not a route/control mismatch.
- First gap: existence of ANY (symmetric or not) explicit (18,27) chain-length-3 member satisfying
  Lemma R's pattern is undecided; see s.4.

## 1. Setup: the Henon-type closed form

For (k,m,e)=(3,9,3): k=3 is forced (km/m=27/9=3, no freedom). Write u := y'-A(x) (deg A=3,
minimal choice, giving e1=deg_s(u)=3 by construction below), x_1 := x-B(u) (deg B=3), and require
x_1 to have degree 1 in s (e2=1, closing the chain at length 3, per bb1's s.6 "next decisive
test"). Then, after the affine reparametrization that makes x_1 literally equal to s (using up
the s-affine gauge), u is *some* degree-3 polynomial E(s) — no further condition, since a
degree-1-in-s quantity is automatically affine in s. This gives, for arbitrary degree-3
A, B, E:
```
x(s) = s + B(E(s))          deg_s = 9 = m
y(s) = A(x(s)) + E(s)        deg_s = 27 = km
```
Both maps (x,u)->(x-B(u),u) and (x,y')->(x,y'-A(x)) are triangular automorphisms of the ambient
plane, so by AMS (QC) the image of the s-line under this composition is automatically an
embedded line in (x,y'), for ANY choice of A,B,E of degree 3 — no minimality search is needed to
get *a* line; minimality is only needed to confirm the chain genuinely has e1=3 (not 1).

`check.sage` confirms deg_s x=9, deg_s y=27 symbolically for generic A,B,E (`check.log`),
matching the target degrees (18,27) for C_1={g(x,y^2)=0} (deg_y C_1 = 2m=18, deg_x C_1 = km=27).

Minimality (why this is a genuine length-3 chain, not a disguised two-step e=1 example): for any
degree<=3 perturbation A'=A+delta, y(s)-... = E(s) - [A'(x(s))-A(x(s))]... the difference from
the delta!=const branch has s-degree >= deg(delta)*9 >= 9 > 3 = deg E, so it cannot lower the
degree below 3; only delta=const preserves the achieved degree. So e1=3 is the true minimum over
all degree-3 A (forced degree), not just this A. Symmetrically, for B: any degree<=3 perturbation
of B changes x(s)-B'(u(s)) by -delta2(u(s)) with s-degree >= deg(delta2)*3 >= 3 > 1 = deg(s) for
delta2 nonconstant, so e2=1 is also the true minimum. Hence the construction is a genuine AM
chain of length 3 for every choice of A,B,E with honest degree-3 leading terms — this part is not
the bottleneck.

## 2. The real constraint: Lemma R's pattern

L must equal the image of s -> (P(s), sH(s)^2), deg P=9, deg H=13 (Lemma R's own hypothesis, not
an extra condition — it IS what "joint-reflection C_1" means). Equivalently y(s) above must equal
c*(s-a)*H(s)^2 for some a and monic-up-to-scalar H of degree 13, i.e. y(s) has one designated
SIMPLE root s=a and the remaining 26 roots pair into 13 DOUBLE roots (the (x-a)Q(x)^2 pattern of
Lemma R, pulled back along s, since x'(a)!=0 generically preserves multiplicities one-to-one).

## 3. The symmetric ansatz and why it fails

The simplest way to try to hit this is the fully symmetric ansatz A=x^3+a1 x, B=u^3+b1 u,
E=s^3+e1 s (all odd, no quadratic/constant terms — 3 free parameters instead of 9, using
translation gauge to kill the constant terms all at s=0 simultaneously). `check.sage` confirms
x(s), y(s) are then genuinely odd polynomials in s (y(s)+y(-s)=0 identically, exact symbolic
check over QQ[a1,b1,e1]).

Claim: this ansatz can never satisfy the Lemma-R pattern with a=0. Proof: y odd forces y(0)=0, so
s=0 is automatically a root; if it is to be the required SIMPLE root, need y'(0)!=0. But if
instead y(s) = c*s*H(s)^2 with a=0, H must satisfy H(s)^2 even (since y(s)/s is manifestly a
polynomial in s^2 for odd y); a polynomial H with H(-s)^2=H(s)^2 identically is itself even or odd
(C[s] is a domain: (H(-s)-H(s))(H(-s)+H(s))=0 as a polynomial forces one factor to vanish
identically). deg H=13 is odd, so H cannot be even; hence H is odd, H(s)=s*k(s^2), and
y(s)/s = H(s)^2 = s^2 k(s^2)^2, which is O(s^2), i.e. y'(0)=0 — contradicting the required simple
root at s=0. So the symmetric ansatz, whatever (a1,b1,e1), always makes s=0 a root of order >=3
of y(s), never order 1: it cannot supply the designated simple-root point of Lemma R at s=0 (nor,
by the same parity argument applied after any odd shift, at any other root of the odd polynomial
y, since all of y's roots other than 0 come in pairs {s0,-s0} with equal order by oddness, so no
root of an odd y can ever be simple except possibly s=0 itself, which is excluded above). Hence
**no symmetric (a0=b0=e0=0) member of this ansatz satisfies Lemma R's pattern.**

This does not refute the cell: dropping the symmetry (generic a0,b0,e0, 9 free coefficients) is
not covered by this argument, and was not attempted here. The obstruction is a parity artifact of
the symmetric gauge choice, not (as far as shown) a property of the chain-length-3 class itself.

## 4. Checkpoint verdict

No explicit (18,27) chain-length-3 joint-reflection member was constructed. The two candidate
certification methods (sirocco pi_1 of the complement, or the reflection-quotient Hurwitz system
of w8r1) were not reached, since there is no curve yet to feed them. U1* (is Gamma abelian?) for
this cell is UNDECIDED, not just for lack of a group computation but for lack of an object.

What this checkpoint retires: the symmetric/odd ansatz as a source of chain-length-3 members
(s.3), which was the cheapest natural guess following the (6,9) two-step precedent (where the
analogous odd ansatz A=x^3+a1x, B=u^3+b1u *does* work for e=1, since there a=0 is not forced to
carry a square — the two-step pattern only needs T(x)=x-B(-A(x)) to have simple critical points,
a weaker condition than an exact global (x-a)Q(x)^2 factorization of a length-27 polynomial).

## 5. Next decisive test

Drop the symmetric ansatz: solve the 9-parameter system (A,B,E each x^3+a2x^2+a1x+a0 etc., minus
residual affine gauge) for y(s) = c*(s-a)*H(s)^2 directly, e.g. by fixing a via one translation,
requiring y(a)=0 (1 equation) and y(s)/(s-a) a perfect square (a system of ~12-13 equations in
the H-coefficients and the remaining ~8 A,B,E parameters, via resultant/discriminant conditions),
and running a Groebner basis over a finite field first (mod-p unit-ideal test, as in
`twostep_m5.log`/`twostep_m7_modp.log`) before any characteristic-zero claim. Not attempted here
for time; the system was set up (s.1-s.2) but not solved. If it turns out inconsistent (unit
ideal mod several primes), that would be a genuine EXACT-COMPUTATION-SCOPED step toward excluding
(k,m,e)=(3,9,3) itself, extending Theorem P's k=m=3 uniqueness one level up the AM chain.

Files: proof.md, check.sage, check.log.
