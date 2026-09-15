# REFUTED attempt: terminal contact does NOT by itself force a finite cusp puncture

2026-09-16. **REFUTED in hostile review immediately after the preceding
commit.** Decision: PIVOT. This file is intentionally retained as the exact
record of a false compactification inference so that it cannot be reused.
Universal positive-contact emptiness remains OPEN.

The preceding version tried to combine the global-defect normalization of
R10-01 016/017 with the original source coordinate y. Its load-bearing
implication was

    pi:X->A^1 etale and pi(X)=A^1
       ==> X=A^1 and pi is an isomorphism.                 (FALSE)

That implication is false for nonproper etale morphisms. Consequently the
claimed finite-puncture theorem and every downstream conclusion depending
on it are withdrawn.

## 1. Exact counterexample to the failed implication

Let

    f(z)=z^3-3z,
    X=A^1_z \ {1,-1},
    pi=f|_X:X->A^1_s.

Then

    f'(z)=3(z^2-1),

so pi is etale on X. It is also surjective. Indeed the only critical values
of the cubic are

    f(1)=-2,       f(-1)=2.

The fibre over -2 has the removed double root z=1 but also the retained
simple root z=-2. The fibre over 2 has the removed double root z=-1 but also
the retained simple root z=2. Every other value has no critical root and at
least one retained root. Thus

    pi(X)=A^1

although X is not A^1 and pi has generic degree three.

The projective extension P^1_z->P^1_s is ramified at the REMOVED finite
points z=+/-1, while the corresponding finite branch values remain in the
image through other unramified sheets. This is exactly the configuration
missed by the previous argument.

Hence the sentence in the earlier reconstruction

    "pi(X)=A^1, therefore the compactification has no finite ramification"

is invalid. Etaleness of the OPEN X says only that every finite ramification
point of the compactification lies in Xbar\X. It does not say that its branch
VALUE is omitted by the image of X.

## 2. What from R10-01 016 remains valid

The following global construction survives this objection and can still be
used as a lead after independent reconstruction:

    X_all=Spec C[x,y,s]/(P-s^m,Q-mu*s^n),

with pi:X_all->A^1_s the base change of the original etale Keller map along
the normalized cusp. Thus pi is etale on X_all. The finite map to
Delta=Q^m-Lambda P^n=0 is the normalization after the reducedness argument.

What does NOT follow is the R10-01 016/017 claim that every finite branch
value of a compactified connected component is omitted from its affine
image, nor Lemma 17.1's deduction that surjectivity makes the compactified
cover unramified at finite values. The cubic control above refutes that
abstract implication.

Accordingly the dichotomy in sibling 017 cannot be used as a proved input
without an ADDITIONAL hypothesis that rules out retained companion points
above every finite compactification branch value.

## 3. Actual terminal branch information that remains valid

The independently reviewed radial interface still gives, for the SAME
original polynomial pair,

    x=A(t)+v*t^R,       y=t^(-H),
    R>H>=1,
    R-H=(m+n)D,

and terminal top rows

    F=h(v)t^(mD)+lower_t,
    G=k(v)t^(nD)+lower_t,
    D*(n h'k-m h k')=-H*kappa !=0.

For the SAME global defect

    Delta=t^(mnD)(B(v)+lower powers of t^-1),
    B=k^m-Lambda*h^n,
    deg B=(mn-m-n)E+1,

its simple B-roots give genuine normalization branches at tau=t^-1=0.
On each such branch

    ord_tau(s)=-D,        ord_tau(y)=H>0.                (1)

These are useful literal whole-pair valuations. They do NOT imply that the
connected normalization component has only that point over infinity, or that
another boundary point must lie over a target value omitted by the whole
component.

## 4. Divisor statement that remains valid

On the smooth projective completion of a normalization component, every
terminal branch carried by that component contributes H to the zero divisor
of the nonzero rational function y. Therefore y has compensating poles of
the same total degree somewhere else on that projective component.

This is valid, but the compensating poles may lie over:

- finite s-values also attained by another affine point of the SAME component;
- finite s-values attained on another sheet;
- additional points over s=infinity.

No one of these possibilities may be deleted without a new argument.

## 5. Consequence for this lane

The global-defect compactification route has NOT closed positive contact.
The false implication is blacklisted. Any repair must retain the complete
finite fibre over a branch value, not merely the missing compactification
point. Equivalently, a finite branch value may remain in pi(X) via another
unramified sheet, exactly as in the cubic counterexample.

NEXT ACTION: return to the complete incidence/source system. A usable global
replacement must either control ALL points above a finite cusp value or
produce an integral source/different obstruction that survives this
multi-sheet phenomenon. The Poisson coefficient decoder of 007 remains
valid and unaffected by this refutation.
