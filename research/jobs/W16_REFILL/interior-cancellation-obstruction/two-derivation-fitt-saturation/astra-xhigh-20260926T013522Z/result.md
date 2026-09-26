# Exact quotient Fitting correction and source-open saturation

**AUTHOR-LEVEL — independent Astra xhigh review required.**
Worker 3.1; consumer `W16_SCOPE_ASSEMBLY`; 26 September 2026.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
Exact input/result hashes and the result-only worktree patch digest are in
`freeze.json`; the reproducible oracle is `check_fitting.py`.

**Result: genuine narrowing, with an exact repair of the point-minor gap.**
On each fixed admitted cyclic quotient, the *entire zeroth relative Fitting
ideal*, including its isolated correction, is determined by the quotient
presentation and the full exact chart Jacobian. The higher target coefficients
are unnecessary for this ideal. This strengthens, and corrects the asserted
map-dependence in, the earlier quotient-point/Fitting packets. Higher Fittings
and the relative differential module are not determined by this theorem.
Saturation by the complete source-open ideal discards the boundary corrections;
it cannot retain the isolated points. Neither result excludes a Keller source.

## Exact carrier and frontier

Keep one actual polynomial pair `P,Q in S=C[x,y]`, `J_xy(P,Q)=kappa != 0`,
`R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`, and the integral closure `A` of `R`
in `L`. Use only the reviewed open `X=Spec(S) subset Y=Spec(A)`, its
complete boundary `D=Y\X`, and `b=I(D)`. All actual missing primes,
unramified ones, the retained source divisors, and endpoint conditions remain
in place. Nothing below changes the pair or claims chart entrance.

The generic boundary orders and the uniform bound at a quotient origin were
already reviewed. The unresolved implication pursued here is whether the
full relative `Fitt_0` at that origin still requires unspecified target germs.
The answer is no once the *full* chart Jacobian, rather than its valuation,
is fixed. The finite invariant-germ continuation is retained as a hostile
control: finiteness and exact local J already coexist for `g=2,e=3`.

## Uniform theorem on every admitted quotient

At one of the actual quotient points write

    T=C[[u,c]],  B=T^(mu_g),
    epsilon.(u,c)=(epsilon*u,epsilon^(-e)*c),  gcd(g,e)=1.

Here `B` is the completed actual normalization and `T` is only its smooth
cover. They are not identified with the source field. The actual centered
target germs `p,q in B` satisfy `J_T(p,q)=-q_chart*kappa*u^(e-1)`.
Let `d_B=Fitt_0(Omega_(B/C[[p,q]]))`, using the completed coherent
relative differential module. For `g=1`, put `H_(1,e)=T`.

For `g>1`, choose the Hilbert basis `z_1,...,z_N` of invariant monomials,
ordered with `z_1=u^g`, `z_N=c^g`. Let `F_1,...,F_s` generate their
toric relation ideal. Set

    C = (partial z_j / partial(u,c))_(j=1,...,N),
    H = (partial F_l / partial z_j)|_(z=z(u,c)),
    d_0 = det C_{rows 1,N} = g^2*u^(g-1)*c^(g-1).

For every subset `tau` of `N-2` relation rows define, up to harmless sign,

    h_tau = det H_{rows tau, columns 2,...,N-1} / d_0,
    H_(g,e) = (h_tau : |tau|=N-2) T.                         (1)

Then all `h_tau` belong to `T`, and `H_(g,e)` is a nonzero monomial ideal
which is either `T` or primary for `(u,c)`. The exact formulas are

    d_B T = (u^(e-1)) H_(g,e),
    d_B   = (u^(e-1) h_tau : |tau|=N-2) B.                 (2)

The generators in the second line are invariant regular monomials.
Thus (1) is a finite computation solely in the fixed quotient semigroup,
uniform over every actual target pair on this chart. It is an exact
point-ideal formula, not an inference from height-one orders. The scalar
`-q_chart*kappa` is a unit and has been dropped only from ideals.

### Proof

The relation identity gives `HC=0`. Over `Frac(T)`, `C` has rank two,
and `H` has rank `N-2`. Fix `N-2` rows of `H`. Their complementary
cofactors are proportional to the two-by-two minors of `C`: both represent
the same two-dimensional nullspace by exterior powers. If those rows are
dependent all their cofactors vanish. The proportionality scalar is exactly
`h_tau`, up to the fixed orientation sign, by the minor using rows `1,N`
of `C`.

Choose representatives of `p,q` in `C[[z_1,...,z_N]]` and append their
two gradient rows to `H`. Every nonzero `N`-minor must use both appended
rows: any `N-1` relation rows are dependent. Expansion in the last two rows
and the chain rule therefore give, up to sign,

    det[ H_tau ; p_z ; q_z ] = h_tau J_T(p,q).              (3)

These are all the nonzero maximal minors of the relative presentation.
Changing representatives does not change the presented differential module.
Equation (3) proves both ideal identities in (2), once regularity is checked.

Away from the origin the cyclic action is free, so `T/B` is etale and `B`
is smooth. At every height-one prime of `T`, the coordinate differentials
`dz_j` generate the free cotangent module; some two-minor of `C` is a
unit. The corresponding cofactor expression makes every `h_tau` regular
there. Normality of `T` gives `h_tau in T`. Smoothness also makes the
conormal sequence split locally there: complementary relation cofactors
and coordinate minors are unit multiples for a suitable choice of rows and
columns. Hence some `h_tau` is a unit at each such prime. Their ideal is
nonzero and has no support away from the origin; if proper it is m-primary.

Each relation is torus homogeneous. After substitution, every nonzero
entry in its gradient is a scalar monomial, and all terms in any determinant
have the same exponent vector. Thus each nonzero `h_tau` is a scalar
monomial; regularity makes its exponents nonnegative. Its character is
`epsilon^(1-e)` because the numerator of (1) is invariant and `d_0` has
character `epsilon^(e-1)`. Multiplication by `u^(e-1)` is invariant.
Consequently (3) identifies the generators in `B` itself, not merely their
extensions to `T`. This proves (2), retaining the isolated point.

The ideal is independent of the chosen presentation: apply (3) to the fixed
reference invariant pair `u^g,c^g`, whose nonzero Jacobian allows division
in `Frac(T)`. Its relative Fitting ideal is intrinsic. This reference pair
only verifies presentation independence; it never replaces the actual pair.

## Exact examples and hostile controls

For `e=1 mod g`, the invariant ring is the hypersurface generated by
`z_1=u^g,z_2=uc,z_3=c^g`, with relation `z_1 z_3-z_2^g`. Formula (1)
gives `h=-1/g`, so

    H_(g,e)=T,             d_B T=(u^(e-1)).

Thus an isolated quotient singularity need not add any correction beyond
the divisorial hull of this Fitting ideal. This does not remove the singular
point or say its relative differential module vanishes.

For `g=3,e=2 mod 3`, the action is scalar and the generators are
`z=(u^3,u^2c,uc^2,c^3)`. The three relations are

    z_1 z_3-z_2^2,  z_1 z_4-z_2 z_3,  z_2 z_4-z_3^2.

Their complementary minors divided by `9u^2c^2` give
`u^2/3, uc/3, c^2/3`. Hence, for every admitted actual pair of this type,

    H_(3,e)=(u,c)^2,
    d_B T=u^(e-1)(u,c)^2,
    length_T((d_B T)** / d_B T)=3.                         (4)

The existing necessary bound `e>=g+1` is unchanged. At `e=5`, the ideal
downstairs is `(z_1^2,z_1 z_2,z_1 z_3)`. No actual source of this type is
constructed or asserted to exist.

The newest finite control, `F=c^4+4uc`, `G=c^6+6uc^3+6u^2`, has
`J=-48u^2`, is invariant for `g=2,e=3`, and has an isolated common zero.
Direct full minors give `d_B T=(u^2)`, as (2) requires. The nonfinite pair
`p=u^2,q=-24uc` has the same full Jacobian and the same `Fitt_0`.
Equality of this one ideal is the proven transport; the two maps are not
identified and no global source conditions are transferred.

The oracle `check_fitting.py` computes full presentation minors directly,
without using (1). Ten exact checks include the finite control, the scalar
order-three point ideal, a negative comparison with its divisorial hull,
and a mutation preserving the generic boundary Jacobian order while adding
another divisor. The mutation changes the ideal, verifying the need for the
full exact-J identity. Runtime was below one second under a 120-second cap.

## Joint numerator matrix: before and after source-open saturation

This is a different presentation from the relative differential one above.
Choose the original finite generating list `b=(g_1,...,g_m)` and its
reviewed nonzero common denominator `D_b in A`. Put

    N_(alpha,epsilon)=D_b delta_epsilon(g_alpha) in A,
    M=coker(N^t),  Fitt_0(M)=I_2(N),  Fitt_1(M)=I_1(N).

Here `delta_P,delta_Q` are the same commuting source exact-J derivations.
Their coefficient determinant is `1/kappa`; in particular the unsaturated
minors obey the literal identities

    det N_{alpha,beta}=D_b^2 J_xy(g_alpha,g_beta)/kappa.     (5)

Enlarge the generating *list*, without changing its ideal or the polynomial
source, by adding `Pg_alpha,Qg_alpha` for every alpha. Keep the same `D_b`:
it clears these new derivatives by Leibniz. Call this matrix `N+`. Subtracting
`P` or `Q` times the original row from its appended row gives respectively
`D_b g_alpha(1,0)` and `D_b g_alpha(0,1)`. Therefore, as exact ideals of A,

    I_1(N+) = I_1(N)+D_b b,
    I_2(N+) = I_2(N)+D_b b I_1(N)+D_b^2 b^2.               (6)

Since `bS=S` and all derivatives are regular on the same source, (6) gives
`I_r(N+)S=D_b^r S`, for `r=1,2`. Consequently

    (I_r(N+):b^infinity) = D_b^r S intersect A
                         = (D_b^r A:b^infinity).          (7)

For any ideal I of A, the equality `(I:b^infinity)=IS intersect A` follows
by restricting to the finite principal cover `D(g_alpha)` of X. Membership
is membership in every `I A_(g_alpha)`; finitely many denominator exponents
combine to a power of b. On that cover `A_(g_alpha)=S_(g_alpha)`.
Thus (7) retains all source points, including zeros of `D_b`. These zeros
are an allowed scalar factor and supply no additional rank obstruction.
It also shows why a raw numerator rank defect is not independent of the
chosen generating list. Formula (7) asserts no equality `A=S`.

For the intrinsic relative ideal `d=Fitt_0(Omega_(A/R))`, the reviewed
source etaleness gives `dS=S`, so `(d:b^infinity)=A`. In particular this
operation deletes *every* quotient-point correction in (2). To retain the
boundary, keep the unsaturated ideal, or the discarded module
`(I:b^infinity)/I`, explicitly. Divisorial reflexive hull and source-open
saturation are different operations; neither computes the missing point
ideal from height-one orders. Formula (1) does compute it.

## First gap, preserved suffix, and next action

There is no exclusion: the finite `g=2,e=3` control passes (2) and (7).
The existing norm/divisor hostile ledger also remains compatible because
this packet adds no target-infinity bound. Commutation already follows from
separability and supplies no extra equation used here. The reviewed
normality argument already makes preservation of A a codimension-one test;
point Fitting corrections cannot be inserted as an extra preservation test.

**First remaining gap:** derive an independent same-source condition that
conflicts with the now explicit ideals `u_i^(e_i-1) H_(g_i,e_i)` or with
the unsaturated joint source module. No equation here forces that conflict,
derivation stability of A, a principal boundary class, or source finiteness.

**Surviving conditional suffix:** every generic different order, the full
cross-prime denominator/norm bound, the nonprincipal effective boundary
class, and the reviewed uniform point-vanishing bound remain valid. Only the
claim that this zeroth Fitting correction requires higher target coefficients
needs revision; higher Fittings and the differential module may still do so.
The ordinary smooth-chart Jacobian is still not the downstairs Fitting ideal.

**Strongest next discriminator:** test a proposed *source-derived* constraint
on the full relative differential module or a higher Fitting against the
finite invariant-germ control, retaining actual source polynomial membership
and all boundary components. Computing more target coefficients merely to
recover `Fitt_0`, or saturating it and seeking point information afterward,
is dominated by (1)-(7). Cross-profile transfer is lawful to every admitted
cyclic quotient via its own `(g_i,e_i)`; no q=1-to-q>1 source identification
is used. Independent review should first attack the exterior-power identity
(3), its regularity argument, and the distinction between the two matrices.
