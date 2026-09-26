# Hyperbola normal derivative and bounded triad search

22 September 2026. Astra Low author, `cas_triad_search_low`.
Initial base `c0543bc10febd93180a422ae7bdc968cfc4346c0`;
writing base `f72199db8289b120cb45992274555f1a1a7a60f8`.
**AUTHOR-PROOF for the jet lemma; exact bounded computation for the search.**
No independent review or authoritative promotion is claimed.

The reader is the worker proving the three-contracted-fibres obstruction.
The search produces a normal-derivative constraint usable by that argument,
rather than an inference from increasing coefficient cutoffs.

## Hyperbola jet lemma

Suppose polynomials u,A,B satisfy

    A=xy-1, (A,B)=1, B J(u,A)-A J(u,B)=AB(B-A),

where J(f,g)=f_x g_y-f_y g_x. On E={A=0}, write x for the invertible
parameter, so O(E)=C[x,x^-1]. Comaximality gives

    b=B|E=beta*x^k, beta!=0, k an integer.

Reduction of the identity modulo A gives J(u,A)|E=0. The induced
operator J(-,A) on E is x*d/dx, whose kernel consists of constants.
Thus u=c+A*g for a polynomial g. Substitution, division by A, and
restriction to E give, with g also denoting its restriction,

    b*x*g' + g*x*b' = b^2,
    x*(b*g)'=b^2.                                      (1)

If k=0, the right side is a nonzero constant, while a Laurent derivative
x*d/dx has zero constant coefficient. This is impossible, at every degree.
In particular B=A*H-1 is excluded for every polynomial H.

If k!=0, integration within the Laurent ring yields

    b*g=beta^2*x^(2*k)/(2*k)+C,
    g=beta*x^k/(2*k)+(C/beta)*x^(-k).                   (2)

If du is nowhere zero, then du|E=g*dA|E and g is a unit of O(E).
Both coefficients in (2) cannot be nonzero: multiplying by x^k produces
a nonconstant polynomial in x^(2*k) with a nonzero root in C*.
Consequently C=0 and

    g=beta*x^k/(2*k),  1/(b*g)=(2*k/beta^2)*x^(-2*k). (3)

The last rational function has degree 2*abs(k) on E's projective completion.
This is the information beyond the existing nonconstant-unit obstruction:
b and the normal derivative g have equal winding, forcing their product
to have nonzero even winding.

The separate worker `three_contracted_fibres_max` reports a proposed local
birational lemma requiring R=1/(b*g) to generate C(E). If that lemma is
proved with the current hypotheses, (3) contradicts it and excludes the
whole A=xy-1 branch. This document proves only (1)--(3), and does not
certify or independently review that separate lemma.

## Exact finite search

`search.py` solves the polynomial identity linearly for all coefficients
of u up to a specified total degree, over QQ with monomial variables x,y.
The constant term is omitted because the identity and gradient are invariant
under adding a constant. The equations are obtained by coefficient comparison
on both sides of the original identity. There is no localization or
saturation in these linear systems. Rational matrices use exact RREF.

The 63 cases comprise:

* The independently supplied calibration A=x, B=x^2*y-1, degree(u)<=6.
* Thirty pairs B=A*H-1 at degree(u)<=8. Here A ranges over xy-1,
  x^2*y-1, xy*(xy-1), x^2+y^2-1, and x^2*y+xy-1; H ranges over
  x, y, x+y, xy, x^2*y, and 1+xy.
* Thirty-two pairs A=xy-1, B=beta+A*H at degree(u)<=10. Here beta
  ranges over x,x^2,y,y^2; H ranges over 0,1,x,y,xy,x+y,x^2*y,1+xy.

Every pair generates the unit ideal. For the last family this follows
because beta restricts to an invertible Laurent monomial on E; for the
middle family A*H-B=1 is an explicit certificate. The reducible middle
case has an affine-line component and is already excluded by the reviewed
unit obstruction; it is retained as a negative control, not new coverage.

Twelve systems have solutions, all unique modulo constants within the
cutoff. Every solution is substituted back into the original identity.
All twelve gradient ideals are proper; their exact lexicographic Groebner
bases are retained in `results.json`. Thus no candidate reaches the
birationality screen. The other 51 systems are inconsistent. These counts
include coordinate or affine-line-component controls and must not be
reported as 63 newly excluded families.

The independent positive oracle is the known polynomial
u=xy+x^2*y-x^3*y^2 for A=x,B=x^2*y-1. The script verifies this identity
before its linear solves and verifies that replacing u by u+x fails.
The all-degree Laurent obstruction above supplies a mathematical negative
oracle independent of the coefficient-matrix implementation for A=xy-1,
B=A*H-1. No degree-completeness or unrestricted triad theorem is claimed.

The run used SymPy 1.14.0 with `/Users/ert/code/infra/.venv/bin/python`.
`run.jsonl` retains each exact case and elapsed time; `run.stderr` is empty.
Both complete runs exited zero. `sha256.txt` freezes the script, final
results, run log, and this note. No protected host was accessed.
