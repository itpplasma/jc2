# Source-character ladder for post-scalar integration constants

11 September 2026. AUTHOR PROOF; independent review pending. This combines the
post-scalar differential recursion with the actual source-root deck action. It
is a structural theorem, not an unrestricted JC2 obstruction.

## 1. Hypotheses

Let

    n=beta*p,
    A(z,t)=t^n+sum_(j=2)^n u_j(z)t^(n-j),
    S=sum_i nu_i A^((m-i)/n)=B+S_-,
    S_-=sum_(r>=n-1) T_r(z)t^-r,

with fixed complex Magnus constants, A monic and depressed, and

    T_1=...=T_(n-2)=0,
    T_(n-1)=s(z).

Assume the actual source-root action

    A(zeta z,zeta^alpha t)=A(z,t),
    zeta^beta=1,
    gcd(alpha,beta)=1.                                   (1)

This is the mu_beta source-root symmetry of the residual chart, not the
coefficient-field Kummer action and not Keller-sheet monodromy.

## 2. Tail characters

Since each formal power of A is invariant under (1) and the Magnus constants
are fixed,

    S(zeta z,zeta^alpha t)=S(z,t).

Comparison of the t^-r coefficients gives

    T_r(zeta z)=zeta^(alpha*r) T_r(z).                   (2)

For r=n+k-1 and n divisible by beta,

    T_(n+k-1)(zeta z)=zeta^(alpha*(k-1))T_(n+k-1)(z).    (3)

Thus the character is trivial exactly when

    k == 1 mod beta.                                    (4)

## 3. Differential recursion and integration constants

The theorem in `tail-differential-recursion.md` gives, for every k>=1,

    n T'_(n+k-1)
      +sum_(j=2)^min(n,k) (
          (n+k-j-1)u'_j T_(n+k-j-1)
          +(n-j)u_j T'_(n+k-j-1))=0.                    (5)

Hence once all earlier tails are known, the derivative of
T_(n+k-1) is known. Over C(z), two primitives differ by an element of the
constant field C.

But a nonzero additive constant has trivial source-root character. Therefore
(3) forces that integration constant to vanish unless (4) holds.

**Conclusion.** New complex integration constants can enter only in

    T_n, T_(n+beta), T_(n+2beta), ... .                  (6)

All intervening post-scalar tails are determined by earlier data with no new
additive constant.

The first allowed constant is

    rho=T_n in C,

as already proved directly.

## 4. One new constant per multiplication by the approximate root

Now assume A has an approximate p-th root D of degree beta and write

    P_r=[D^(p+r) S_-]_+,          r>=0.                  (7)

Let

    N_r=D^(p+r)S_- - P_r

be its strictly negative part, and define the Euclidean carry

    W_r=[D N_r]_+.

Then

    P_(r+1)=D P_r+W_r,
    deg_t W_r<beta.                                     (8)

The new coefficients of S_- first visible when passing from P_r to P_(r+1)
are exactly

    T_(n+r beta+1), ..., T_(n+(r+1)beta).                (9)

By (6), among this complete beta-block only the final coefficient

    T_(n+(r+1)beta)                                     (10)

may carry a new integration constant.

Moreover, because D is monic, (10) enters only the constant coefficient of
W_r, with coefficient one. The coefficient of t^a in W_r for 1<=a<beta
uses tails no deeper than T_(n+(r+1)beta-a), whose characters are nontrivial
within this block and hence contain no new additive constant.

**Block theorem.** Each new multiplication by D introduces at most one new
complex integration constant, and it can occur only in the constant-in-t
coefficient of the new Euclidean carry W_r. No new arbitrary rational
function of z is introduced.                                      (11)

## 5. Current beta=9 consequence

For the current p=6,beta=9 frontier,

    P_0=[D^6S_-]_+=sigma t+rho,
    rho=T_54 in C.

The next object in the corrected seventh relation is

    W_0=P_1-DP_0=[D N_0]_+,
    deg W_0<9.

Its t^8,...,t^1 coefficients are determined by the old branch data and rho;
only its constant coefficient may contain the next new complex integration
constant, coming from

    T_(54+9)=T_63.                                      (12)

Thus the corrected seventh equation does not reopen nine functional degrees of
freedom. It introduces at most one additional complex constant.

Together with `triangular-r3.md`, the beta=9 degree-16 continuation is a
finite-constant recursion rather than a growing family of arbitrary carry
functions.

## 6. Scope and next target

The theorem does not say that the allowed constants (6) vanish. It only proves
where new constants can enter. The next proof obligation is to combine those
constants with fixed Magnus data, original descent/support bounds and both
proper-power endpoints. A successful termination theorem would show that the
finite constant ladder eventually forces exact composition, polynomial degree
reduction, or a source-character contradiction.

Do not identify this source-root character argument with the coefficient-field
Kummer cover or actual Keller inverse sheets.
