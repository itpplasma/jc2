# R12-07: a counterexample to the first Newton coefficient formula and its repair

16 September 2026. Exact counterexample; written repair is AUTHOR PROOF,
independent review pending. This is NOT a Keller counterexample.

## 1. Precise defeated claim

The R11 Fable file `09-escape-side-first-descent-step.md`, Theorem 2.1,
asserts that at an escape-type chart

    x=A(t)+z t^R, y=t^(-H), Rstar=deg A>R>=1,

a polynomial f with nu(f)>=0 and d0=deg_x f(x,0)>=1 must have a partner
row j=r'k whose LEADING x degree is d0+h'k, where
r'=Rstar/gcd(Rstar,H), h'=H/gcd(Rstar,H). It identifies the coefficient of
t^(Rstar*d0) using only such leading row coefficients.

This scalar coefficient formula does not follow from those chart and
regularity assumptions: higher-weight rows can contribute at that exponent
through subleading x terms and through lower terms of A(t). A row's top
degree is not the only degree it contributes.

Scope of the objection: the surrounding R11 setting refers to an escape
divisor of a hypothetical Keller nonautomorphism. The example below does
NOT establish that its divisor comes from such a map. It refutes the scalar
formula used in the proof under the explicit local hypotheses, and defeats
that proof step. It does not disprove every possible Keller-specific
version of the theorem; an additional restriction derived from the full
Keller equations could still repair it.

## 2. An explicit regular polynomial with nonconstant residue

Use

    X=t^6+t^3+z t, Y=t^(-3),
    Rstar=6, R=1, H=3, r'=2, h'=1, a_star=1,
    h=x y^2-1-y,
    f=x h^2+x^3 y h^3.                              (2.1)

This is a finite polynomial in the ORIGINAL ring C[x,y]. Direct substitution
gives

    h(X,Y)=z t^(-5),
    f(X,Y)=z^2 X t^(-10)+z^3 X^3 t^(-18).            (2.2)

The first summand has maximal t degree -4 and the second has maximal t
degree 0. Consequently

    nu(f)=0, residue(f)=z^3, [t^6]f(X,Y)=0,
    f(x,0)=x, d0=1.                                (2.3)

Thus the regularity condition holds even with a nonconstant residue, and the
chart lies in the deep numerical escape range H-R=2.

The actual row data, writing f=sum y^j f_j(x), are

| j | deg_x f_j | leading coefficient | 6 deg_x f_j - 3j |
|---|-----------|---------------------|------------------|
| 0 | 1 | 1 | 6 |
| 1 | 3 | -1 | 15 |
| 2 | 3 | -3 | 12 |
| 3 | 4 | 3 | 15 |
| 4 | 4 | 6 | 12 |
| 5 | 5 | -3 | 15 |
| 6 | 5 | -3 | 12 |
| 7 | 6 | 1 | 15 |

For j=2k>=2, none of these leading row degrees equals 1+k. Therefore the
R11 asserted leading-row expression is just c0=1, whereas the true
coefficient is zero. Both the partner conclusion and the coefficient identity fail as
consequences of the stated scalar chart/regularity assumptions. No actual
Keller counterexample is being substituted for the missing global input.

The chart defines a divisorial valuation of C(x,y): it is a restriction of
the t=infinity valuation of C(t,z), the extension is finite since t^3=1/y,
and its restricted value group is Z since nu(y)=3 and nu(h)=5. A value-zero
rational function h^3/y^5 has residue z^3, which is transcendental. Thus the
example does not rely on substituting a one-dimensional formal arc in place
of a divisorial valuation. It does NOT exhibit an escape divisor of an
actual polynomial Keller nonautomorphism; none is claimed.

There is also a strict-positive-valuation version: replace h^3 in (2.1) by
h^4. Then nu(f)=4 and the old expression is still 1. More generally use
X=t^(2H)+t^H+zt, Y=t^(-H), h=x y^2-1-y, and
f=x h^2+x^3 y h^4. For every H>=3, nu(f)=2H-2 and the same wrong prediction
is 1. These form an all-H family of counterexamples to the scalar lemma without
an additional Keller-specific hypothesis.

## 3. Correct maximum-face theorem

Write f=sum c_ij x^i y^j and define the RAW maximum weight

    M=max{Rstar*i-H*j : c_ij!=0}.

Then

    [t^M] f(A(t)+zt^R,t^(-H))
        = sum_(Rstar*i-H*j=M) c_ij a_star^i.         (3.1)

In particular, if nu(f)>=0 and M>0, the sum in (3.1) is zero.

**Proof.** A(t)+zt^R has unique highest t term a_star t^Rstar, because
R<Rstar. Each source monomial has largest t exponent Rstar*i-H*j;
its lower expansion terms have strictly smaller exponents. At the maximum
M, only the largest term of a monomial whose raw weight is M can contribute.
Collecting those terms proves (3.1). Regularity forces vanishing at positive
M. QED.

This theorem is necessary, not sufficient for regularity. In (2.1), M=15,
not Rstar*d0=6. Its highest face is x^3 y (xy^2-1)^3, which does vanish
at (x,y)=(1,1), exactly as (3.1) requires.

**Repaired scope of the old theorem.** If one ADDS the hypothesis

    M=Rstar*d0,                                     (3.2)

the old partner arithmetic and leading equation do follow. Every row has
maximal t degree at most Rstar*d0, so no subleading term of a higher row
can enter. Equality in a row gives
Rstar*(d_j-d0)=H*j, hence j=r'k and d_j=d0+h'k. Its leading coefficient is
then the one used in (3.1). QED.

No current argument establishes (3.2) for all the required Keller sources.
It must not be inserted silently as a replacement for the original claim.

## 4. Exact formula at an arbitrary exponent

For any integer N, the finite, untruncated coefficient formula is

    [t^N] f(A+zt^R,t^(-H))
      = sum_ij c_ij sum_(q=0)^i binom(i,q) z^q
          [t^(N+H*j-R*q)] A(t)^(i-q).               (4.1)

This follows directly by the binomial theorem. It retains every source
monomial and every centre coefficient, including the omitted higher-weight
contributions. The accompanying checker compares (4.1), sparse direct
Laurent substitution, and a separate SymPy expansion.

## 5. Checker audit and downstream correction

The old checker tests the claimed formula predominantly on fixtures for
which the raw maximum equals Rstar*d0. It therefore does not test the
missing hypothesis. Its P6b additionally contains `... or True`, which is
an always-passing check; P6c divides by y in a fraction expression and then
multiplies back, which alone is not a polynomial divisibility test.

The replacement checker uses exact coefficient dictionaries and an
independent symbolic oracle. It explicitly asserts that the old formula
FAILS on (2.1), while the repaired formula PASSES. Its predicted failure is
not counted as a failed regression.

The displayed proof of the R11 first-step theorem must not be consumed as
an unconditional justification of A-DESC. The maximum-face theorem and the
guarded scalar version above are proved replacements for the defective
coefficient step. A Keller-specific proof of the original stronger
conclusion has not been supplied. This repair does not propagate monomial
escape exclusion up a key tower.
