# Differential recursion for the post-scalar Laurent tails

11 September 2026. AUTHOR PROOF; independent review pending. This note is
independent of the finite-field campaigns and corrects the interpretation of
the constant term in the p=6 forced-scalar carrier. Original unrestricted JC2
remains OPEN.

## 1. Setup

Let K have characteristic zero and let z be a coefficient-field variable. Let

    A(z,t)=t^n+sum_(j=2)^n u_j(z)t^(n-j)                 (1)

be monic and depressed. Retain fixed Magnus constants and write

    S=sum_i nu_i A^((m-i)/n)=B+S_-,
    B=S_+ in K(z)[t],
    S_-=sum_(r>=n-1) T_r(z)t^-r.                        (2)

Assume the high tails satisfy

    T_1=...=T_(n-2)=0,
    T_(n-1)=s(z),                                        (3)

and that B is the associated polynomial. Since S is a formal function of A
with z-independent Magnus constants,

    [A,S]_(z,t)=0.                                       (4)

Hence

    [A,B]=-[A,S_-].                                      (5)

The constant term of the right side is n s'(z), recovering the usual scalar
Jacobian identity.

## 2. Universal recursion

**Theorem.** For every k>=1,

    n T'_(n+k-1)
      +sum_(j=2)^min(n,k) (
          (n+k-j-1) u'_j T_(n+k-j-1)
          +(n-j) u_j T'_(n+k-j-1)) = 0.                 (6)

In particular

    T'_n=0.                                              (7)

Thus the first Laurent coefficient below the prescribed scalar tail is a
constant of the coefficient field.

### Proof

The coefficient of t^-k in A_z(S_-)_t is obtained from

    u'_j t^(n-j) * (-(r)T_r t^(-r-1))

with

    r=n+k-j-1.

It contributes

    -(n+k-j-1)u'_j T_(n+k-j-1),                         (8)

and can occur only when j<=k because r>=n-1.

The coefficient of t^-k in -A_t(S_-)_z contains the leading monic term

    -n T'_(n+k-1),                                      (9)

and, for j>=2,

    -(n-j)u_j T'_(n+k-j-1).                             (10)

Since [A,B] is a polynomial, every negative coefficient of [A,S_-] vanishes.
Multiplying the resulting identity by -1 gives (6). At k=1 the sum is empty,
so (7) follows.

At k=0 the same coefficient extraction gives

    [A,S_-]_(t^0)=-n s'(z),

and hence [A,B]=n s'(z), as required. This checks the sign convention.

## 3. Relation to the canonical F correction

If the usual correction series is written

    F=-S_-
      =-s t^(1-n)-T_n t^-n-...,                          (11)

then (7) says that the coefficient of t^-n in F is constant whenever the
full Jacobian/polynomial pair conditions hold and A is depressed. Polynomiality
of Q alone allows a lower coefficient there; the Jacobian identity removes its
coefficient-field variation.

This observation is compatible with, but stronger than, treating the deeper F
coefficients as freely chosen cancellations in a bare polynomiality system.
No historical novelty claim is made; the identity should be compared
lemma-by-lemma with the canonical-system literature before publication.

## 4. Application to the p=6, beta=9 forced-scalar carrier

At the current p=6 frontier the degree of A is

    n=6 beta.

Write

    A=D^6+R,
    deg D=beta,
    deg R=beta+s<2 beta.                                 (12)

Since A is depressed and deg R<n-1, the coefficient of t^(n-1) in D^6 is
zero. Equivalently the t^(beta-1) coefficient of D is zero.

The sixth polynomial part is

    P6=[D^6 S_-]_+=sigma t+rho,                          (13)

where sigma=T_(n-1). Only T_(n-1) and T_n can contribute. Because the
coefficient of t^(n-1) in D^6 vanishes,

    rho=T_n.                                             (14)

By (7),

    rho in C                                             (15)

on an actual complex branch with fixed Magnus constants.

Therefore the corrected triangular R3 theorem can be sharpened: its final
constant equation is driven by a fixed complex scalar rho, not an arbitrary
rational function of z. This does not yet make r_0 constant, because the other
constant-in-t terms in that equation can still be nonconstant invariant
functions of z.

## 5. What this does and does not prove

The theorem supplies a new exact constraint after the prescribed scalar tail
without setting any forced-scalar polynomial part to zero. It is valid for all
n,m in the normalized setup and is independent of p=6.

It does NOT constrain the deeper tails to vanish. Equation (6) recursively
constrains their z-derivatives; integration constants remain. It also does not
by itself turn the remaining scalar Euclidean carry into a contradiction.

For the beta=9 degree-16 frontier the next target is to combine rho in C with
the source-root character and the constant coefficient of the exact triangular
R3 equation. A contradiction would require showing that the other invariant
constant-in-t terms cannot absorb a nonconstant r_0; that step is still OPEN.
