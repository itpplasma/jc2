# Independent Astra review: variable leading coefficients

22 September 2026. Fresh Astra Low review, independent of the author.

VERDICT: PASS

REVIEWED SCOPE: Theorem VL, its strict positive-genus conclusion, Corollary
VL-B on the literal quadratic surface, the stated finite-field trace
transfer, and the joint leading-coefficient restriction within its stated
positive-degree, positive-layer contract.

FIRST BAD BRIDGE: none.

## Frozen inputs

Base commit `2330d08d16b937eab8a1c3e476253474b8afa75c`. The two candidate
files have empty path-scoped worktree diffs against that commit. SHA-256:

| File | Hash |
| --- | --- |
| `variable-leading-onset.md` | `ab24b1d2492a4cdc440a15187a00669a3c9d4ddde0d37dcb0fad1f311e77e80a` |
| `check_variable_leading.py` | `3f8f66c8d9e6e768bb1fdcede2b33e853868a4dd40700b328b4c559f9c18fdc6` |
| `proof.md` | `86b744a4437fc41c710b35b360ea06458b8af2e63fb1b0aadd78872e4cfe8f9e` |
| `review-time-astra/review.md` | `025cf0284dd5f4c54ebf3893ea168234e3957a7c3bc3b35b54935fa8b0b6ab15` |

Read AGENTS, PLAN, frontier context, proof-audit skill, triggered computation
and carrier contract, and these exact dependencies. The earlier scoped
review is preserved; no re-review of its unchanged decoder is claimed.

## Independent reconstruction

A geometric generic component cannot have constant x: its highest z
coefficient would force that x to be a root of a_N, hence a complex
constant, and its constant coefficient would then contradict transcendence
of T (including x=0, where a_N is nonzero). Generic smoothness on the
smooth chart x nonzero gives a reduced generic curve, and its projection
to x is separable in characteristic zero. Thus H_z is nonzero in each
component field, and eta is a nonzero rational differential. The map from
the original rational function field into each geometric component field
is injective, so a hypothetical mate restricts legitimately.

At a place over a fixed complex x value, or infinity, an exact ramified
parameter can be chosen because the completed local field has algebraically
closed characteristic-zero coefficient field. A Laurent series is bounded
below in the parameter; therefore its first coefficient outside C, if
present, has a finite preceding prefix. It must be present: otherwise
substitution into the finite polynomial equation would give coefficients
in C, contrary to the displayed coefficient involving T. That first
coefficient c is transcendental over C.

Consequently no nonzero polynomial over C can cancel at c. At infinity the
largest exponent in the substituted finite polynomial is exactly m and
its coefficient P satisfies P(c)=T. The coefficient of Z^N gives
D+N*lambda<=m. Differentiation in Z gives H_z leading exponent m-lambda:
P'(c) is nonzero because P is nonconstant in characteristic zero. This
yields ord(eta)=e*(h-1-lambda)-1.

At zero, integrality from the unit leading coefficient forces finite z,
with complex limit beta. Its root multiplicity s makes the Z^s Taylor
coefficient a unit times x^(s*lambda). The smallest exponent is m, so
m<=s*lambda, and ord(eta)=e*(lambda-h+1)-1. In particular repeated roots
are handled without assuming a squarefree specialization.

At a nonzero root alpha of a_N, let its multiplicity be r. The same
argument now has smallest exponent zero, since the right side has constant
term T*alpha^m. It works even when z and its constant prefix have poles.
Its coefficient P obeys P(c)=T*alpha^m, giving ord_(x-alpha)(H_z)=-lambda.
The Z^N coefficient has order r+N*lambda, hence lambda>=-r/N and
ord(eta)=e*(1+lambda)-1. No integrality of z at this place is presumed.
This is the new load-bearing extension, and it is valid.

At all other finite nonzero places the leading coefficient is a unit,
so z is finite. On the smooth generic affine fibre, the nonvanishing
Hamiltonian vector field has a regular dual time form. Equivalently one
uses -dz/(x^h F_x) wherever F_z vanishes. Thus these apparent denominators
introduce no omitted poles. Moving finite x values in the algebraic closure
of C(T) are included in this affine argument unless a_N vanishes, in which
case the value is necessarily complex and already treated.

The three inequalities give order at least -1 everywhere. Since a pole
of a rational function of order b gives a differential pole of order b+1,
the identity dG=-kappa*eta is impossible on a complete component. Strict
inequalities give integral orders >=0, hence a nonzero holomorphic
differential and positive genus on every component. Geometric splitting
does not invalidate this componentwise argument. Equality permits simple
poles; the author's explicit equality control has precisely those poles.

## Actual surface, dependencies, and joint restriction

On B_a, clearing the displayed x^(2M) denominator gives v-degree 2M or
2M+1 with leading coefficient L. Lower layers have degree at most 2M-1.
Specialization at zero is exactly the stated top coefficient times
[v(v-a)]^M; L(0) nonzero prevents degree loss. Its maximum root multiplicity
is at most M or M+1, and M+1<=2M for M>=1. Thus every hypothesis of VL is
checked on the original element and bracket. For c_M nonzero and M>=2,
the zero and infinity inequalities are strict; strict leading-root bounds
then give the claimed genus conclusion.

The earlier reviewed cubic decoder embeds this very field into the plane
field and intertwines derivations. Its unchanged finite-separable trace
argument applies to the new rational-mate obstruction without needing
trace regularity. This is a conditional exclusion for selected first
coordinates, not a producer of them from arbitrary Keller sources.

For positive v-degrees the coefficient of v^(N_F+N_G-1) in bracket one
vanishes (this degree is at least one). Dividing in C(x) yields the stated
logarithmic derivative identity, so l_F^N_G/l_G^N_F is constant. At nonzero
alpha, the Laurent denominator is a unit, and VL-B forces a root of
multiplicity greater than the corresponding degree if an eligible member
has L(0) nonzero. The other member has the same normalized multiplicity.
The condition refers to the cleared L of (4.1), not evaluating its Laurent
coefficient at zero. No extension to M=0 or zero v-degree is inferred.

## Computation and hostile calibration

The frozen author checker passed under Python 3.14.6 / SymPy 1.14.0. Its
finite examples are calibration, not a proof by bounded search.

The independent `independent_oracle.py` uses H=(x-1)z^2+z+x^2, m=h=2.
It verifies the exact birational discriminant equation
Y^2=1+4(x-1)(T-1)x^2, with Y=H_z. The cubic is generically squarefree,
so its normalized double cover has genus one by Riemann--Hurwitz, and
dx/Y is regular: at a finite branch point dx and Y both have order one;
at infinity both have order minus three. Over x=1, one branch has
z=-1/(x-1)+(1-T)+..., with a constant escaping polar prefix followed by
parameter dependence. Y tends to -1, so its time form is regular there.
This tests precisely the difficult branch shape without copying the onset
characterization. The script passed, including a mutated discriminant
identity. Its first run failed only because symbolic structural equality
was used for an unexpanded derivative; replacing that check with expansion
made it compare the exact polynomial identity.

The r>N rational-mate control and L(0)=0 surface rational-mate control
correctly lie outside the theorem. The equality control prevents a false
holomorphic strengthening. The prior reviewed C3 calibration remains out
of scope because its generic level sets have dimension two, whereas the
present obstruction uses complete curves. No dimension-free inversion
argument is asserted.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: Any lawful reduction of a proposed pair
to VL-B's first-coordinate class excludes that pair, including after the
reviewed finite field extension. Such a reduction remains unproved.

UNNECESSARY DEPENDENCIES: No global monic division, target integrality,
trace regularity, finite-jet approximation, or genus classification is
needed for the no-mate conclusion.

NON-CLAIMS: No unrestricted surface-pair exclusion, universal source
adapter, A1 closure, or JC2 proof. Novelty is unresolved; the mathematical
extension beyond the earlier constant-leading class is genuine in scope,
but historical priority was not investigated.

REOPENING CONDITION: A changed decisive carrier, onset equation, leading
coefficient guard, or source map requires fresh scoped review. Arbitrary
leading factors and leading vanishing at zero need new input.
