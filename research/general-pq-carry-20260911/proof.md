# General block structure behind the 6,9 and 8,12 tail systems

11 September 2026. Input main `7d1fa1524fcca72b46b1095bc24975976d3344be`.
AUTHOR PROOF; independent mathematical review pending. Original unrestricted
JC2 remains OPEN. This note extracts exact algebra that is uniform in p,q;
it does not claim that the full 6,9 carry proof has already generalized.

## 1. Universal block compiler

Let p>=2, q>p, and write

    A=D^p+LD+E.

In the normalized scalar tail expansion retain all effective columns

    S=sum_r a_r A^(r/p),

where r ranges through the normalized Magnus numerators and columns with
r divisible by p are polynomial and may be omitted from the negative tail.
For a fixed effective r,

    A^(r/p)=sum_(i,j>=0)
      a_r binom(r/p,i+j) binom(i+j,i)
      L^i E^j D^(r-(p-1)i-pj).

Define F_k as the numerator of D^(-k). A monomial L^i E^j from column r
therefore occurs in F_k exactly when

    k=(p-1)i+p j-r.                                      (1)

This is the all-column block rule. It is independent of any sparse support
ansatz and requires no parameter inversion.

## 2. A p,q-independent syzygy

**Theorem.** For every p,q and every effective Magnus coefficient set,

    F_p=-(L/p) F_1.                                      (2)

Proof. Take a term of F_1 with data (r,i,j), n=i+j. Equation (1) gives

    r=(p-1)i+p j-1,

hence

    r/p=n-(i+1)/p.                                       (3)

Adding one L produces a term in block p, because its block number rises
by p-1. The ratio of the new binomial coefficient to the old one is

    [binom(r/p,n+1) binom(n+1,i+1)]
      /[binom(r/p,n) binom(n,i)]
    =(r/p-n)/(i+1)=-1/p.                                 (4)

Thus every F_1 term contributes exactly -(L/p) times itself to F_p.
Conversely, any effective term of F_p has i>=1: if i=0, then (1) gives
r=p(j-1), a polynomial column. Removing one L therefore gives a unique
F_1 term. This proves (2), including zero coefficients and nonreduced base
rings over Q.

The familiar p=6 identity

    F_6=-(L/6)F_1

is exactly this theorem, not a 6,9 accident.

## 3. What is and is not shared by p=6,q=9 and p=8,q=12

Both sectors belong to

    p=2d, q=3d,

so the fixed column a_q=1 is A^(3/2). Its first quadratic negative-D terms
are universally

    (3/8)L^2 in F_(d-2),
    (3/4)LE  in F_(d-1),
    (3/8)E^2 in F_d.                                     (5)

Indeed the corresponding block numbers are

    2(p-1)-q=d-2,
    (p-1)+p-q=d-1,
    2p-q=d.

Consequently the 6,9 sector (d=3) is special in one precise way: the fixed
quadratic chain begins already in F_1. In the 8,12 sector (d=4) it begins
in F_2. Therefore the detailed 6,9 quotient recursion must NOT simply be
copied with p changed from 6 to 8.

For p=8,q=12 the first blocks begin

    F1=(7/8)a7 E+(3/4)a6 L+a_-1,
    F2=(3/4)a6 E+(3/8)L^2+(5/8)a5 L+a_-2,
    F3=(3/4)LE+(5/8)a5 E+(33/128)a11 L^2+(1/2)a4 L+a_-3,
    F4=(3/8)E^2+(33/64)a11 LE+(1/2)a4 E
         +(5/32)a10 L^2+(3/8)a3 L+a_-4,

and the universal theorem gives F8=-(L/8)F1. These formulas retain every
column that can occur in the displayed blocks.

This explains why exact 8,12 line exclusions are relevant as a universality
control while not constituting a copy of the 6,9 carry proof.

## 4. Interpretation of the completed 8,12 line search

The completed wave-4 replay excludes all twenty corrected
(p,q,beta)=(8,12,13) affine restored-coefficient lines by exact QQ
projection/lifting. However these lines have approximate-root remainder
degree below beta and are already covered by the repository's later
`distinct-orders.md` theorem. They therefore supply independent exact
controls, not a new theorem beyond that all-coefficient result.

The useful information is structural:

* p=8,q=12 confirms that exact tail obstructions persist outside p=6,q=9;
* the common identity (2) is genuinely p,q-independent;
* the fixed quadratic block shifts with d, so any universal carry theorem
  must be formulated in terms of block number (1), not hard-coded F1,F2,...
  positions from d=3.

The next general target should therefore be a block-indexed recursion whose
state records which fixed A^(q/p) monomials have crossed into the polynomial
part. A theorem stated only in the p=6 block numbering would not count as
p,q generalization.

## 5. Scope and provenance

The proof above is an independent binomial derivation. The completed 8,12
line calculations are used only as internal exact controls and are not
reinterpreted as original-plane Keller exclusions. No external proof prose
or code is copied, no novelty claim is made, and no inference is made from
finite-field plane counts.

The accompanying checker compiles blocks independently from (1), verifies
(2) over a broad bounded p,q range, and verifies the quadratic placements
(5), including p=6,q=9 and p=8,q=12. Those checks are self-audit, not an
independent mathematical review or proof of unrestricted JC2.
