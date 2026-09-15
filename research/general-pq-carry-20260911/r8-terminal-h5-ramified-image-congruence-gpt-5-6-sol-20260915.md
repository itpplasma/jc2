# R8 terminal: the slope-three image congruence excludes H5 families A and B

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-resonance-cokernel-gpt-5-6-sol-20260915`.

## Packet and exact scope

TERMINAL CLAIM AT THIS CHECKPOINT: under the reviewed literal H5 marked
embedding and the reviewed H9 three-family necessary classification, neither
remaining family

    A: n=4m-1,
    B: 2n=5m-1

can carry a nonzero-source polynomial pair. Family C is already closed at its
reviewed R7 scope. Hence, conditional only on the inherited H5 embedding, the
three H9 arithmetic exits are all empty.

This is NOT an all-corner JC2 theorem. It removes the two H5 terminal families
which remained open in the R8-H10 branch.

ESTABLISHED INPUTS:

1. The complete H5 pair is a Laurent pair in `u,t`, but it comes from actual
   plane polynomials by `u=x*y^2`, `t=1/y`; every row and both marked faces are
   retained.
2. The reviewed H9 primary graph has the unique source-free path from
   `(W,E)=(6,15)` to `(1,0)`, of slope three. Its exact toric adapter can be
   written

       u = 1 + v*tau^(-1),       t = tau^3.                (1)

   It transforms the source from degree zero to degree one and the complete
   pair to upper degrees `3m,3n`, with common angular polynomial `h(v)` of
   degree six and a simple zero at zero.
3. At a nonzero root of `h` of multiplicity four or five, the only possible
   noncommuting exits are respectively

       A: (W,E,p)=(3,4,1), n=4m-1,
       B: (W,E,p)=(3,5,1), 2n=5m-1.                        (2)

   The contact is an initial face of the SAME transformed pair; local sourced
   contact models alone are not promoted to marked solutions.

The proof below is purely an exact image-lattice argument plus the first
nonzero term of a binomial defect. No endpoint jet truncation, generic minor,
rank extrapolation, or rational whole-contact factorization is used.

## 1. Exact image congruence of a ramified adapter

Let `A(u,t)` be any finite Laurent polynomial in `t` with polynomial `u`
coefficients. Under

    u = alpha + v*tau^(-a),       t = tau^b,               (3)

where `a,b>=1` are coprime integers, every source monomial expands as

    u^i t^j
      = sum_(k=0)^i binom(i,k) alpha^(i-k)
          v^k tau^(b*j-a*k).                               (4)

Therefore

**Lemma 1 (ramified image congruence).** If
`[v^k tau^L] A(alpha+v tau^(-a),tau^b)` is nonzero, then

    L+a*k == 0 mod b.                                      (5)

This is a necessary condition for every coefficient, including coefficients
created by cancellations between several source monomials. Indeed all source
monomials contributing to one fixed `(k,L)` have
`j=(L+a*k)/b`, so if this is not integral there is no contribution at all.
Negative `j` cause no change to the argument.

If one subsequently recentres `v=beta+z`, and the first nonzero face has a
UNIQUE largest `z` exponent `k` at radial exponent `L`, then the coefficient
of `v^k tau^L` is the same nonzero leading coefficient. Terms with smaller
`z` degree cannot reach `v^k`; a term of larger `z` degree at the same `L`
would have smaller value for the positive contact weight and would contradict
that this is the first face. Thus (5) also applies to that unique largest-root
monomial after recentering.

This last sentence is exactly where a generic local germ would fail: it need
not satisfy (5). The actual transformed polynomial pair does.

## 2. The first nonzero monomial of the contact defect

Let a sourced contact of the complete transformed pair have weighted-homogeneous
faces `H,K`, with

    J(H,K)=C*T^p, C!=0,
    H=h*z^(mE)*T^(mW) + lower-z terms,
    K=k*z^(nE)*T^(nW) + lower-z terms,                     (6)

and put

    lambda=k^m/h^n,
    q=mn-m-n,
    Z=(p+1)*E-W.                                          (7)

At the H9 contacts under consideration `Z>0`. Define the scalar-adjusted
binomial defect

    Delta = K^m-lambda*H^n.                               (8)

**Lemma 2 (first contact-defect monomial).** `Delta` has a unique largest-z
monomial

    c*z^(q*E+1)*T^(q*W+p+1),
    c=C*k^(m-1)/(h*Z) !=0.                                (9)

*Proof.* The largest-z monomials of `K^m` and `lambda H^n` cancel by the
definition of `lambda`. Use

    J(H,Delta)=m*K^(m-1)*J(H,K).                           (10)

Let `c z^A T^B` be the next largest-z monomial of the homogeneous defect.
The highest-z term in (10) is triangular: it pairs the highest-z monomial of
`H` with this term. Comparing exponents with the highest-z monomial of the
right hand side gives

    A=qE+1,        B=qW+p+1.                              (11)

Its scalar equation is

    h*c*(E*B-W*A)=C*k^(m-1).

The parenthesis is `Z`, giving (9). Since `Z!=0`, the coefficient is nonzero.
Any putative defect term of larger z-degree would create a still larger
z-degree in (10), absent on the right hand side, except for a homogeneous
kernel term proportional to `H^n`; that is precisely the already cancelled
top term. This proves uniqueness. QED.

The same argument applies to the COMPLETE pair's scalar-adjusted defect:
higher contact-weight terms cannot alter its first face. At the H5 primary
slope-three state the outer face scalars are both one, so the common-power
passport is one and `lambda=1` at every inherited highest monomial. Equivalently
one may retain `lambda`; it does not affect any exponent below.

## 3. A universal one-step contact-lift congruence

Combine Lemmas 1 and 2. Suppose a common-power state with selected root
multiplicity `E0`, upper radial degree `W0`, and source exponent `p0` is
transformed by (3). Its new common top has

    W = b*W0-a*E0,
    p+1 = b*(p0+1)-a.                                     (12)

Suppose a terminal sourced contact in this new chart is centred at a nonzero
root of multiplicity `E`. The monomial (9), after recentering, must obey the
image congruence (5). Substituting (9),(12) gives

    (qW+p+1) + a(qE+1)
      == a*q*(E-E0)              mod b.                   (13)

Since gcd(a,b)=1:

**Theorem 3 (contact-lift congruence).** Every such contact of an ACTUAL
pre-adapter Laurent polynomial pair necessarily satisfies

    b divides q*(E-E0),       q=mn-m-n.                   (14)

This theorem has no assumption that the contact itself has a rational global
inverse. It is only a coefficient-image condition on the same complete pair.

## 4. H5 application: families A and B are empty

For the reviewed H5 primary step,

    (a,b)=(1,3),       E0=15.                             (15)

Family A has `E=4`, so (14) requires

    3 | 11*q, hence 3|q.                                  (16)

But with `n=4m-1`,

    q=mn-m-n=4m^2-6m+1 == m^2+1 (mod 3),                 (17)

which is 1 or 2 modulo 3 for every integer `m`. Thus A is impossible for
EVERY `m>=2`. Both quadratic roots in the family-A angular polynomial are
irrelevant to this congruence and are retained.

Family B has `E=5`, so (14) requires

    3 | 10*q, hence 3|q.                                  (18)

Here `m` is odd and `n=(5m-1)/2`. Multiplying q by two gives

    2q=5m^2-8m+1 == 2m^2+m+1 (mod 3).                    (19)

The quadratic `2m^2+m+1` has no root in `F_3`: at `m=0,1,2` its values are
`1,1,2`. Since 2 is invertible modulo 3, `q` is never divisible by three.
Thus B is impossible for EVERY permitted odd `m>=3`.

No finite-m scan is used in either proof.

## 5. Consequence at the literal H5 scope

The reviewed H9 theorem says every nonzero-source solution under the H5
leading/support hypotheses lies in one of A, B, C. The independently reviewed
R7 family-C theorem already excludes C. Sections 1--4 above exclude A and B.
Therefore:

**Corollary 4 (H5 all-family terminal closure, AUTHOR PROOF).** Under the
literal reviewed H5 marked embedding, for every coprime `1<m<n`, the complete
marked polynomial system with `kappa!=0` is empty.

This closes the A/B terminal problem targeted by R8-H10. It does not by itself
promote H5 to every H6 corner, and it is not an unrestricted JC2 proof.

## 6. Hostile controls and scope checks

1. The local sourced contacts written in H9 section 12.1 survive as local
   algebraic contacts. They fail (14) in A/B, exactly showing why local
   solvability is weaker than marked polynomial completion.
2. Family C is not falsely excluded uniformly by this congruence: for
   `n=3m-1`, `q=3m^2-5m+1` can be divisible by three. Its actual exclusion is
   the separate reviewed incoming-edge theorem.
3. A general Laurent germ in the terminal chart need not obey (5). Only an
   actual pullback through (3) does. This is the global information missing
   from the contact ODE alone.
4. Zero-source compositions fail `C!=0` in Lemma 2. Automorphisms with unrelated
   H5 marks are outside the inherited support hypothesis.
5. No negative Laurent row is removed: (4) permits every integer radial
   exponent `j` and proves the congruence coefficient by coefficient.
6. No endpoint constant is chosen independently. `Delta` is formed from the
   same transformed pair, and the scalar passport is inherited from its
   common-power top.

## Evidence boundary

The universal arguments are Lemmas 1--2 and Theorem 3. The accompanying
checker audits exact substitutions, the contact exponent formula and the
mod-three family arithmetic, but finite checks are not the proof.

Independent review and project promotion are still required. No write to
`main` or `max` is made.