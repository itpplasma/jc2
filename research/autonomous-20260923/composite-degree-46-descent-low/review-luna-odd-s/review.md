# Independent Luna review: uniform odd-s first-coefficient divisibility

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** For every positive odd integer
`s`, the proposition is valid for an original-plane polynomial pair
`P,Q in C[f,u]` with constant nonzero Jacobian, `deg_u(P,Q)=(8,4s)`, and
`lc_u(P)=alpha^2` for nonconstant `alpha in C[f]`: writing
`P=alpha^2 u^8+p7 u^7+...`, one has `alpha | p7`. The corresponding
coefficient `p7/(2alpha)` of the quartic approximate root is polynomial.
The proof uses no total-degree bound, chart assumption, or restriction on
the multiplicities of roots of `alpha`.

**First bad bridge: none found.** The oddness of `s` is used exactly to
force every root multiplicity of the degree-eight leading face to be even.
The rest of the valuation and section argument is uniform in `s`; in
particular it also works at `s=1`. This is a necessary condition only. It
does not establish the next approximate-root coefficient, a literal
`C[P,Q]` relation, invertibility, or exclusion of any source class.

## Frozen inputs

- Base `808de983330604939de64f046a728bc165ff8099` matches checkout `HEAD`.
- `odd-s-addendum.md` SHA-256 matches the supplied
  `a8fcebfdfdfdfcae14ab254d61a0ff40200e00256df9c71f3134ef28ec26e774`.
- `odd-s-candidate.patch` SHA-256 matches the supplied
  `0c3b5f9d7c385631144d4e8efbce9ba5dfa7f9d392cf95179b8608253957298b`.
- I read the frozen `s=9` argument and its prior Luna review, as well as
  the reviewed `C_cop` Faber argument and the three-dimensional
  normalization control.

## Independent reconstruction

The coefficient of the top `u`-power in the Jacobian gives
`(lc_u Q)^8=c alpha^(8s)`, hence `lc_u Q=c' alpha^s` for `c' in C*`;
rescaling `Q` makes this coefficient one. In the finite algebraic
coefficient extension adjoining `a` with `a^4=alpha`, the substitution
`v=au+b`, `b=p7/(8a^7)`, makes `P` monic and depressed of degree eight.
The transformed Jacobian is `k/a`. This substitution is only a field
calculation: the section used below remains the original polynomial
section `u=0`, on which `v=b`.

The fixed-`P` Faber expansion is valid here independently of whether
`8` and `4s` are coprime. On the formal branch `P(v)=tau^8`, differentiating
at fixed `tau` gives the coefficientwise derivative of `Q(v(tau))` as
`-(k/a)/P_v`, whose Laurent order starts at `-7`. Thus all its
nonnegative-power coefficients are constants. Subtracting the
corresponding constant-coefficient Faber polynomials leaves a polynomial
in `v` with negative degree at infinity, so the remainder is zero. The
finite algebraic extension has constant field `C`. This establishes the
claimed expansion with top term `Phi_(4s)` and does not assume any
polynomial approximate-root property.

At a zero of `alpha`, write `x=f-r`, `eta=ord(a)=ord(alpha)/4`, and
`mu=max_i(-ord(p_i)/i)`. If `mu<=0`, all Faber coefficients are regular
and the transformed Jacobian cannot equal `k/a`, which has a pole; hence
`mu>0`. With `W=x^mu v`, the leading forms are
`x^(-8mu)g(W)` and `x^(-4s mu)psi(W)`, where `g` is monic, depressed,
degree eight, and not `W^8`, while `psi` is monic of degree `4s`.
Weighted homogeneity bounds every lower Faber index by a strictly
smaller pole weight.

If the leading Jacobian bracket were nonzero, matching its leading order
with `k/a` forces `4s g'psi-8g psi'` to be a nonzero constant. At every
root of `g`, this implies both `g'` and `psi` are nonzero. But on the
original section `u=0`, polynomiality of `P(f,0)` first gives
`ord(b)>=-mu`, and then its leading value `b0` satisfies `g(b0)=0`.
Polynomiality of `Q(f,0)` and the strict weight drop of all lower Faber
indices give `psi(b0)=0`, a contradiction. Therefore the leading bracket
vanishes.

Integrating that differential identity gives `psi^8=c g^(4s)`. At each
root of `g` with multiplicity `m`, divisibility of multiplicities yields
`8 | 4s m`; since `s` is odd, `m` is even. Thus `g=h^2` and, by
monicity over `C`, `psi=h^s`, for a monic depressed quartic `h`. Let
`ell` be the multiplicity of `b0` in `h`. It is between one and three:
if it were four, depressedness would force `h=W^4`, contrary to
`g != W^8`.

In the original polynomial `P`, the coefficient of `u^(2ell)` has
leading valuation `2ell*eta-(8-2ell)*mu`, with nonzero leading
coefficient. Indeed, after substituting `W=x^mu b+x^mu a u`, this is
the first nonzero derivative of `g` at its root `b0`; all lower
pole-weight terms have strictly higher valuation because
`ord(b)>=-mu`. Polynomiality therefore implies
`mu<=ell*eta/(4-ell)<=3eta`. As `p7=8a^7 b`,
`ord(p7)>=7eta-mu>=4eta=ord(alpha)`. This holds at every root of
`alpha`, proving divisibility in `C[f]`, including roots of arbitrary
multiplicity.

## Scope and controls

For `s=1`, the same argument has `deg_u Q=4`; the Faber coefficient
derivative still has order `-7`, lower indices still have strictly
smaller pole weight, and the multiplicity equation is `8 | 4m`, which
still makes `m` even. The tame pair `H=u^4+f`, `P=H^2+u`, `Q=H` is
consistent with the proof: its leading coefficient is constant, so the
nonconstant-`alpha` hypothesis is absent. Its inverse is a useful
calibration, not a counterexample to the proposition.

The `P_e` family is also scoped correctly as a P-only control. It checks
that the conclusion does not imply polynomiality of the next approximate
root coefficient, but gives no `Q` and hence no joint-Jacobian example.
The control in `docs/control-normalization.md` has no two-variable
`C[f,u]` Faber expansion or retained polynomial section of this form;
the proof makes no dimension-free inversion inference.

The consumer is the stated necessary divisibility for the full class of
original-plane pairs with these `u`-degrees and square leading coefficient.
The argument neither depends on nor creates a chart or total-degree
bound. The next divisibility
`alpha | 4p6-(p7/alpha)^2` remains open, as do approximate-root
integrality beyond `t3`, literal target-ring integrality, a source
exclusion, and JC2.
