# First polynomial-part crossing: exact eight-block system

10 September 2026. Initial main: 1ba6034c807084885bcd7b4fb64360816296e4b8.
Before this write main advanced to 852d51b759c2462158d78ef3ddeb153164f36187;
its concurrent cluster replay is preserved. AUTHOR PROOFS / exact reduction,
independent review pending. This file does NOT claim to classify the full
first-crossing solution scheme or to prove original unrestricted JC2.

## 1. Scope and the new term

Let K have characteristic zero, s>=3, beta=2s-1, D in K[t] monic of degree
beta, and R=LD+E with deg L=s and deg E<beta. Thus deg R=3s-1 is precisely
the next campaign degree: (beta,deg R)=(9,14) or (11,17). Keep

    S=sum_(r=-5)^9 a_r A^(r/6), A=D^6+R, a_9=1,
    T_l=[t^-l]S.

Only r=0,6 are identically polynomial columns. No other parameter is set
to zero or assumed nonzero. In particular a_5=0 is a retained stratum.
Write u=a_5,v=a_4,w=a_3,b=a_8,c=a_7,d=a_2,e=a_1,m_i=a_(-i).

The formal expansion grouped by negative powers of D has numerators

 F1=5uE/6+3L^2/8+2vL/3+m1,
 F2=3LE/4+2vE/3+2bL^2/9+wL/2+m2,
 F3=3E^2/8+4bLE/9+wE/2+7cL^2/72+dL/3+m3,
 F4=2bE^2/9+7cLE/36+dE/3+eL/6+m4,
 F5=7cE^2/72+eE/6-5uL^2/72+m5,
 F6=-5uLE/36-L^3/16-vL^2/9-m1L/6,
 F7=-5uE^2/72-3L^2E/16-2vLE/9-m1E/6
       -4bL^3/81-wL^2/8-m2L/3,
 F8=-3LE^2/16-vE^2/9-4bL^2E/27-wLE/4-m2E/3
       -35cL^3/1296-dL^2/9-m3L/2.

The exact syzygy F6=-(L/6)F1 still holds. However F1/D is no longer
strictly negative. Its polynomial part is the nonconstant linear polynomial

    C=[F1/D]_+=(3/8)[L^2/D]_+.                         (1)

If ell=lc(L), then lc(C)=3ell^2/8. The previous proof's F1=-H and the
consequence a_5!=0 cannot be carried into this regime unchanged.

All eight blocks are independently compiled by the rule: a monomial with
i copies of L and j copies of E occurs in block k=5i+6j-r, with coefficient

    a_r binom(r/6,i+j) binom(i+j,i).

No parameter-dependent denominator is used in this compilation.

## 2. An exact cutoff for the ENTIRE scalar system

Define the polynomial

    P8=sum_(k=1)^8 Fk D^(8-k)-C D^8.                    (2)

Then deg P8<8beta and

    S_- = P8/D^8 + O(t^(-6beta-3)).                     (3)

Here S_- is the negative part in t, not the sum of all negative-D blocks
before removing their polynomial part. In particular (3) retains every
coefficient needed for the scalar tail at order 6beta-1.

Proof of the cutoff. A monomial in block k has degree at most
si+(2s-2)j before division by D^k, where k=5i+6j-r. For k>=9 its
negative order is at least 6beta+3. For i+j=1 or 2 this follows immediately
from k>=9 and numerator degree <=4s-4. For i+j=3, k=9 gives the lowest
order when i=0,j=3,r=9, namely 12s-3=6beta+3; the other possibilities are
later. For i+j=n>=4, k>=5n-9 and the order is at least

    (8s-3)n-18s+9 >=14s-3 > 12s-3.

This proves the assertion at every expansion order, not just through a
finite compiler cutoff. The argument also works for s=2 in (2)-(3).
Only F1/D has a polynomial part, equal to C, proving properness of P8/D^8.

Consequently the full high-tail equations and prescribed scalar sigma are
EXACTLY equivalent to the following finite polynomial conditions:

    deg P8 <= 2beta+1,
    [t^(2beta+1)]P8 = sigma.                            (4)

For sigma!=0 the first degree is exactly 2beta+1. This is a useful exact
presentation, not an emptiness theorem. It must not be advertised as a new
universal criterion that somehow bypasses the remaining solution problem.
Because D is monic, the conversion between tail coefficients and the
coefficients of P8 above this cutoff is triangular and polynomial.

## 3. The corrected five-block equations

Under the high-tail equations define polynomial quotients

    H=[F2/D]_+, J=[F3/D]_+, K4=[F4/D]_+, M=[F5/D]_+.

Taking polynomial parts of D^j S_-, j=1,...,5, gives

    F1=CD-H,
    HD=F2+J,
    JD=F3+K4,
    K4 D=F4+M,
    M D=F5-CL/6+chi,                                   (5)

where

    chi=-ell^2 eta/16, eta=[t^(beta-1)]E.                (6)

In particular deg H<=s-1. None of (5) requires dividing by u or by H.
The fifth equation differs from the previous regime in BOTH its linear-C
term and its constant correction.

Truncation details: deg F3,F4,F5<=2beta-2. Hence they contribute only the
indicated single-D quotients to the first four equations. After using
F1=CD-H, the sixth-block contribution to D^5 S_- is

    F6/D=-CL/6+LH/(6D).

The polynomial part of the second term is the constant ell*h/6, where
h=[t^(s-1)]H=(3/4)ell*eta. The only degree-2beta term of F7 is
-3L^2E/16; the L^3 term is strictly lower for s>=3. Therefore
[F7/D^2]_+=-3ell^2 eta/16. Their sum is chi as in (6).
F8/D^3 and all remaining blocks are strictly negative at this step.

The first four equations and (5)'s last equation transform (2) into

    P8=N:=(LH/6)D^2+F7D+F8-chi D^3.                   (7)

Thus the five corrected equations together with

    deg N<=2beta+1, [t^(2beta+1)]N=sigma                 (8)

are another equivalent presentation of the full scalar problem in this
regime. The first five equations alone are NOT the full system. The
degree condition (8) retains the remaining beta-2 high-tail equations.

## 4. Exact control against assuming a_5 nonzero from early tails

For every odd beta=2s-1>=5 take D=t^beta, L=t^s, E=0, R=t^(3s-1), and
only a_9=1 among the effective columns. Then C=3t/8, u=0, H=J=K4=M=0.
The first four corrected equations hold. The first negative term is

    T_(9s-6)=-1/16,

with all preceding tails zero. In particular the beta9 control vanishes
through T38 and fails at T39; beta11 vanishes through T47 and fails at T48.
These are NOT full scalar solutions. They show why the old initial argument
cannot justify a_5!=0 in the first-crossing regime. They do not refute a
possible new full-equation proof that u must be nonzero.

They also expose the indispensable fifth correction: its right side is
-CL/6=-t^(s+1)/16, not zero. Dropping C would make a false partial solution.

## 5. Status and evidence boundary

The all-parameter first-crossing system is rederived without the obsolete
initial stratum. The exact full scalar presentation (4), or equivalently
(5)-(8), is established; its complex solution components at beta9 and
beta11 have NOT been classified by this derivation alone. No full survivor
or fixed-constant Laurent descent branch is claimed. Existing low-remainder
exclusions remain unchanged.

A separately written rational checker directly expands the original A
powers and compares all tails through 6beta+2 with (3), in both u=0 and
u=1 controls at beta3,5,9,11. A separate binomial oracle checks four of
those cases. The cutoff is sharp: a beta5 control has a nonzero omitted
ninth-block coefficient at 6beta+3. The evidence and executable checker
are integrated in a following commit; these checks are not independent
mathematical review or proofs of emptiness.

Internal sources: nonzero-carry-20260910/proof.md and the preceding
strategy-guardrail. External primary context read in this run:
Guccione--Guccione--Valqui, arXiv:1406.0886v3, Introduction and Section 4,
https://arxiv.org/html/1406.0886v3 . The canonical system is background,
and its scalar existence result forbids claiming universal pointwise
emptiness. No external proof prose or implementation was copied, and no
historical novelty is claimed for the present reduction.
