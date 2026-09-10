# Independent audit of the marked-row bounds

VERDICT: PASS

REVIEWED SCOPE: `jet-controls/marked-row-bound.md`, frozen SHA256
`0cb300ba46371fd5b1ce53d435326a8943601f5bb9ad7bccd05b52698061544b`.
The finite-order hypotheses, including conductor support only at x=0,
are retained. The preceding finite-order audit is a separate dependency.

FIRST BAD BRIDGE: none. The explicit scope warning correctly prevents
transferring a general presentation countermodel to the fixed Magnus tails.

EVIDENCE:

Write a=Lp+1 and h=x^(Lp)(f(x)-f(0)). Since f'(0) is nonzero,
v_x(h)=a and gcd(a,L)=1. Every semigroup value iL+ja is realized by
X^i h^j with nonzero leading coefficient. For every integer at least
(L-1)(a-1), one can therefore match and subtract a leading monomial.
Iteration converges in the complete order. The same procedure with gap
monomials retained gives a spanning set of size (L-1)(a-1)/2 for the
normalization quotient. This proves both inequalities without assuming
an equality of value semigroups. Since B/O is supported at zero, these
completed bounds give precisely the asserted global d and c bounds.

The independent discriminant calculation is also valid. Distinct conjugates
of h have difference

    x^(Lp) (f(zeta*x)-f(zeta'*x))
      = f'(0)(zeta-zeta') x^(Lp+1) + higher powers.

Thus h has L distinct conjugates, generates C((x)) over C((X)), and its
monogenic order has trace-discriminant valuation (L-1)a in X. Subtracting
the normalization discriminant valuation L-1 and dividing by two gives
index Lp(L-1)/2. This is a local/completed index: for arbitrary polynomial
f, discriminant factors away from X=0 need not vanish, and no such global
claim is needed. The finite monogenic C[[X]]-module is closed, justifying
the completeness used in the preceding subtraction argument.

For F=U^L-X^a on U=x^a, differentiation gives L*x^(a(L-1)). Replacing
F by F(F-X^r) changes that derivative to -L*x^(Lr+a(L-1)). Therefore
the finite-order identity gives e=Lr exactly, while d,c and f=x remain
fixed. Over C(X), the two factors are coprime because their difference
is the nonzero scalar X^r; each is separable since its constant term is
nonzero. For the second factor this constant is -(X^a+X^r), which is
never the zero rational function, including r=a. Thus generic finite
etaleness is verified, including L=1.

The final original-polynomial example also has the stated scope. Direct
differentiation gives 1+p*H^(p-1)*H_x+q*H^(q-1)*H_y. The added terms
vanish at the origin for p,q>=2, but the bracket is not constant.
The top monomials of the two added terms have different bidegrees and
cannot cancel. Hence this is a control for the weakness of imposing the
Jacobian condition at a single marked point, not a full Keller control.

REPLACEMENT ARGUMENT: none needed. It may help readers to label the
discriminant index explicitly as the completed index at X=0.

CONDITIONAL SUFFIX THAT SURVIVES: A nonzero marked derivative supplies an
upper bound on the intrinsic normalization defect and conductor. Combined
with N=L-1+2d+e it supplies only the stated lower bound on e.

UNNECESSARY DEPENDENCIES: No full tail equation, second endpoint,
two-variable Keller equation, or special residual-sector inequality enters
the semigroup bounds once the finite-order and divided-row hypotheses
are given. Generic finite etaleness is needed only as a feature of the
presentation countercontrols, not to derive the semigroup bounds.

NON-CLAIMS: The family e=Lr does not satisfy the designated Magnus G_l
equations and therefore refutes no conjecture whose essential hypotheses
include that presentation. The polynomial H controls do not supply a
scalar-tail e at all. Neither family refutes the possibility that the full
coupled tail equations and all original descent jets constrain e at the
two ends. The packet itself states these limitations correctly.

REOPENING CONDITION: A proposed universal bound on e must use a feature
of the actual tail equations absent from these freely multiplied
presentations, or explicitly add an intrinsic-presentation hypothesis.

All arguments in this audit were reconstructed directly; no external
proof prose, implementation, or historical novelty claim is involved.
