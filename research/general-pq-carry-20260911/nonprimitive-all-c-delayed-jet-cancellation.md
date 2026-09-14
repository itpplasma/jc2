# All-c delayed-jet cancellation through scalar depth

12 September 2026. Exact formal hostile control. Original unrestricted JC2
remains OPEN.

Working packet:

    TERMINAL CLAIM: unrestricted JC2 over C, or an exact genuine plane Keller
      counterexample.
    ESTABLISHED: nonprimitive endpoint mode lattice and delayed hatted rows.
    FIRST GAP: triangular isolation of the first retained mode.
    FALSIFIER: a retained normal slice with all negative rows through scalar
      depth cancelled by retained negative Magnus columns.

Let `p=2d`, `q=3d`, let `c>=3` divide `d`, and let
`Delta=beta-alpha>0`, `L=d*Delta/c`. Choose an integer

    c < m < 3c/2

and a nonzero retained coefficient `a_m`. Set

    s=(3c-m)L,
    lambda=-(m/c)a_m,
    Ahat=K^(2c)+lambda*x^s*K^(m-c),
    ell_2=2m-3c<0,
    a_(ell_2)=lambda^2/8.

The formal hatted Magnus expression

    Shat=Ahat^(3/2)
      +a_m*x^s*Ahat^(m/(2c))
      +a_(ell_2)*x^(2s)*Ahat^(ell_2/(2c))

has the exact factorization, with `z=lambda*x^s*K^(m-3c)` and
`theta=m/(2c)`,

    Shat=K^(3c)*F_theta(z),
    F_theta(z)=(1+z)^(3/2)
      -(1/(2theta))*z*(1+z)^theta
      +(1/8)*z^2*(1+z)^(2theta-3/2).

Direct binomial expansion gives

    [z^2]F_theta=[z^3]F_theta=0,
    [z^4]F_theta=((8theta-5)(8theta-7))/384.

The `z` term is polynomial because `K^(3c)z` has power `K^m`; the first
possible negative tail is at `z^4`, hence at `x^(4s)`. The scalar depth is
`5d*Delta=5cL`, and

    floor(5cL/s)=floor(5c/(3c-m))<=3,

so every negative-tail row through scalar depth vanishes. The normal slice
`K^(m-c)` exactly saturates marked descent:

    ord_K(K^(m-c))=(m-c)L=2cL-s.

A primitive endpoint can be realized by taking
`K=(w-kappa)^L product_j(w-lambda_j)` with distinct marked roots and
`G=K^c`; then `deg G=beta*d` and the marked order is `d*Delta`. The source
action fixes `x=z^beta` and `w=z^Delta*t`, so it adds no extra condition.
The same formal construction can be placed independently at both endpoints
with the shared global Magnus coefficients.

More generally, negative indices

    ell_k=3c-k(3c-m)

give a unit-diagonal recursion for cancelling any prescribed finite number of
delayed rows. This is a formal hatted endpoint-jet control, not a Keller pair
or a plane descent theorem. Its first missing bridge is the nonzero scalar
carrier: the full four-inverse/bracket system must show that the required
scalar row cannot coexist with these delayed cancellations before the two
endpoint jets can be compared.

Replay: `check_nonprimitive_all_c_delayed_jet_cancellation.py`.

## Exact weighted-bracket obstruction for the displayed ansatz

The displayed cancellation family cannot carry the Keller scalar even
formally. Let `r=3c-m`, `s=rL`, and write

    z=lambda*x^s*K^(m-3c),
    Ahat=K^(2c)*(1+z),
    Bhat=K^(3c)*F(z),

where `F` is any formal series. The signed hatted weights are
`u=2cL` and `v=3cL`. With `K'=dK/dw`, direct differentiation gives

    Ahat_w=K^(2c)*(K'/K)*(2c+(m-c)z),
    Bhat_w=K^(3c)*(K'/K)*(3cF+(m-3c)zF'),

and the weighted x-derivatives use `x*z_x=s*z`. Substitution into

    E=(x*Ahat_x-u*Ahat)*Bhat_w
      -Ahat_w*(x*Bhat_x-v*Bhat)

leaves the factor

    L*((r*z-2c*(1+z))*(3cF+(m-3c)zF')
      -(2c+(m-c)z)*(r*z*F'-3cF)).

The coefficient of `F` and the coefficient of `F'` both vanish because
`r=3c-m`. Hence `E=0` identically for every `F` and every nonconstant `K`.
The delayed-jet cancellation ansatz is therefore a rank-zero formal branch,
not a possible scalar Keller carrier. The replay checks arbitrary finite `F`
truncations and several Laurent monomial `K` degrees.

This closes the scalar-coupling question only for the displayed one-slice
ansatz. Additional slices, other negative columns, nonlinear forcing and the
opposite endpoint remain outside its scope.

## Pure fixed-mode lattice extension

The same cancellation is not limited to one retained mode. Let `I` be finite,
choose `m_i` and `lambda_i`, and set

    z_i=lambda_i*x^((3c-m_i)L)*K^(m_i-3c),
    Ahat=K^(2c)*(1+sum_i z_i),
    Bhat=K^(3c)*F(z_1,...,z_|I|),

for any formal multivariate series `F`. Each mode satisfies
`x*(z_i)_x=(3c-m_i)L*z_i` and
`(z_i)_w=(m_i-3c)*(K'/K)*z_i`. The same weighted-bracket substitution cancels
the coefficient of every `F_{z_i}` separately, so `E=0` identically.

Therefore an all-pure-`K` fixed-mode lattice cannot carry the scalar Keller
bracket, even with multiple retained modes. The remaining producer must use a
normal slice outside this lattice together with polynomial-part/carry data, a
genuine non-Magnus inverse-sector interaction, or an opposite-end relation.
In fact the stronger chain-rule nullspace in
`nonprimitive-first-retained-mode-valuation.md` shows that an arbitrary raw
normal slice also has zero bracket before polynomial-part projection; leaving
the pure lattice is therefore not enough by itself.
