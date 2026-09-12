# Exact `c_* > 1` Kummer endpoint theorem

12 September 2026. CONDITIONAL-AUTHOR-PROOF; exact algebraic replay and hostile
controls are separate. Original unrestricted JC2 remains OPEN.

This is the repaired nonprimitive endpoint statement. It replaces the false
inference

    a fractional complete endpoint power is non-polynomial
      => its polynomial part has zero coefficient

by an exact character test on the complete retained element. It does not
recover an endpoint mode lattice from positive parts.

## 1. Endpoint data

Let

    p=2d, q=3d, c=c_*>1,

and suppose the two endpoint common-root multiplicities satisfy

    c | e_0,  c | e_infty.

At either endpoint `epsilon` write

    G_epsilon=J_epsilon^(e_epsilon),
    K_epsilon=J_epsilon^(e_epsilon/c),

so that the endpoint leading coordinates are

    A_epsilon=K_epsilon^(2c),
    B_epsilon=K_epsilon^(3c).

Put `N=2c`. In the corresponding exact Kummer function field let `Y` be
transcendental over `K` (equivalently, require the Kummer extension below to
have degree `N`) and satisfy

    Y^N=A_epsilon,

and let `sigma(Y)=zeta Y`, where `zeta` is a primitive `N`-th root of unity.
The field of coefficients is denoted by `K`; it is fixed by `sigma`. The
endpoint parameter is `Y=K_epsilon` on the displayed branch, but the theorem
concerns an exact element of the whole Kummer field, not one selected Laurent
branch.

The complete retained element is

    T(Y) in K(Y).

It may be rational and may contain the complete canonical negative tail. If a
finite positive endpoint expression is available, write only

    P(Y)=Y^(3c)+sum_(ell in I) a_ell Y^ell,

where `I` is any subset of `1,...,3c-1` after target normalizations. A zero
coefficient is not put in `I`; no equation is divided by `a_ell`, and no
assertion is made that `I` is a lattice.

## 2. Full Kummer projections

For every `0<=j<N` define the exact projection

    Pi_j(T)=(1/N) sum_(k=0)^(N-1) zeta^(-jk) T(zeta^k Y).

Then

    T=sum_(j=0)^(N-1) Pi_j(T),
    sigma(Pi_j(T))=zeta^j Pi_j(T).

For a finite Laurent polynomial, after combining equal powers, let

    E(T)={ n : [Y^n]T != 0 }.

The zeros are deliberately absent from `E(T)`. In this finite case

    g(T)=gcd(N, E(T)),

and

    H_T={zeta^k : T(zeta^kY)=T(Y)}=mu_g(T).              (1)

For the displayed positive polynomial this reads explicitly

    Pi_j(P)=sum_(ell in {3c} union I, ell == j mod N) a_ell Y^ell,

with `a_(3c)=1`; an empty sum is exactly zero. Thus a zero stratum is tested
by a zero projection, rather than removed by division or saturation.

For a general rational `T`, (1), rather than a displayed finite support, is
the definition of `g(T)`.

The projections are the exact test for every character: a proposed field
membership or descent argument must state which `Pi_j(T)` vanish. Source-root
invariance only says that the source action commutes with these projections;
it does not say that `Pi_j(T)=0` for `j!=0`.

If a finite source group `Gamma_s` commutes with `sigma`, use the joint exact
projectors

    Pi_(a,j)(T)=1/(|Gamma_s|N)
      sum_(r,k) chi_a(r)^(-1) zeta^(-jk) tau^r sigma^k(T).       (2)

If `H_plane` is the explicitly identified subgroup whose fixed field is the
original plane field on this cover, then the precise membership condition is

    T in M^(H_plane)
    iff Pi_chi(T)=0 for every character chi nontrivial on H_plane.     (3)

Equation (3) is the required full source/Kummer condition. It remains valid
when any or all displayed Magnus coefficients are zero.

## 3. Stabilizer and plane descent

Let `M=K(Y)`, `A=Y^N`, and let `T` be the exact element above. Galois
correspondence for `M/K(A)` gives the field equality

    K(A,T)=M^(H_T)=K(Y^g),       g=g(T).                (4)

For finite Laurent `T`, this is the gcd of the *nonzero* exact exponents,
including the top exponent `3c`; it is not the gcd of a proposed mode list
with its zero strata filled in.

Now let

    R=C[x,y],  L=Frac(R),

or more generally let `R` be a normal domain with fraction field `L`. The
weakest explicit plane-descent hypothesis is

    A in R,   and   K(A,T) subset L.                     (H_plane)

A convenient stronger way to verify it is `K subset L` together with
`A,T in L`.

Then (4) gives `Y^g in L`. Since

    (Y^g)^(N/g)-A=0

is monic with coefficient `A in R`, `Y^g` is integral over `R`. Normality of
`R` therefore gives

    **Y^g in R.**                                      (5)

In particular, if `g=1`, the Kummer root `Y` itself is a plane polynomial.
If `g>1`, (5) is the exact common-power descent that is justified; it reduces
the Kummer index from `c` to `c/g` after rewriting

    A=(Y^g)^(2c/g),
    T in K(Y^g).

The implication (5) is plane polynomial descent, not coefficient-field
finiteness or a statement about a polynomial part.

## 4. The actual `c_*` consequence

For the finite normalized polynomial `P`,

    g(P)=gcd(2c,3c,{ell in I:a_ell != 0})
         =gcd(c,{ell in I:a_ell != 0}).                  (6)

The second equality uses `gcd(2c,3c)=c`. Thus:

* if every lower coefficient is zero, `g(P)=c`; the theorem descends only
  `Y^c`, and this is not a contradiction;
* if the active lower exponents have gcd `h` with `c`, then the justified
  descent is `Y^h`, not necessarily `Y`;
* if one active lower exponent is coprime to `c`, then `g(P)=1` and the
  explicit plane hypothesis forces `Y` to be a polynomial;
* for `c=2`, every retained lower index is odd, so one nonzero retained mode
  gives `g(P)=1`; the all-zero lower stratum gives `g(P)=2`.

These are exact alternatives, not a claim that any particular `a_ell` must be
nonzero. The full rational `T`, not `P`, controls the conclusion whenever the
canonical tail is present.

## 5. Optional pole-budget certificate for (3)

The direct hypothesis `Pi_chi(T)=0` in (3) is weakest. A usable sufficient
certificate must be stated on the complete normalized cover. Let `Cbar` be a
geometrically integral proper normal model and let

    D=M_0 E_0+M_infty E_infty
      +sum_D M_D D+sum_V M_V V

include both complete endpoint fibres, every affine Kummer-discriminant
divisor, and every vertical divisor. For a joint character `chi`, define

    V_chi(D)={f in M : gamma(f)=chi(gamma)f,
                         div_infty(f)<=D}.

If, for every character forbidden by (3),

    Pi_chi(T) in V_chi(D)  and  V_chi(D)=0,             (7)

then all those projections vanish and (3) follows. This is a genuine
two-ended condition. Regularity on one selected Kummer branch, source
covariance, or endpoint proper-power symbols alone does not imply (7).

## 6. Exact countercontrols and boundary

The local model `J=t^4+t+1`, `A_0=J^4`, with
`A_0^(1/8)=J^(1/2)`, has nonzero polynomial part `t^2`. It refutes the old
positive-part lattice implication even though the complete fractional power
is not polynomial.

At `c=2`, the zero stratum `P=Y^6` has `g(P)=2`, while
`P=Y^6+Y^3` has `g(P)=1`; both must be retained. More generally the exact
rational source-invariant tails in `full-kummer-stabilizer-descent.md` have
nonzero forbidden projections despite endpoint regularity or affine
regularity at selected tests. Hence the hypotheses `T=P`, `(H_plane)`, or
(3) cannot be silently inferred from a finite Laurent prefix, a positive
part, or endpoint symbols.

The remaining JC2 gap is therefore precisely the construction of the exact
global `T=B+S_-`, the identification of its source/Kummer cover and
`H_plane`, and a proof of (3) or directly of `(H_plane)` at both endpoints.
No endpoint mode lattice, `3c-3` count, or unconditional `c_*=1` reduction is
claimed here.

Replay: `check_cstar_kummer_endpoint_theorem.py` together with
`check_nonprimitive_positive_part_countercontrol.py` and
`check_full_kummer_stabilizer_descent.py`.
