# Nonconstant leading coefficients: all finite places of the time form

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Start pin: `08cd5b15e16ce2ead2d14c17cf7a79fda9b77767`.
Pre-write refresh: `0dd51d4ca81e2820c3aa1071427fe3afff118790`.
The intervening commit adds the rational three-polar residue packet; the
surface, both earlier proofs here, and their separate scoped reviews are
unchanged. No authoritative status or another author's file is changed.

## Contract

This extends `proof.md` and its `review-time-astra/review.md`: the cleared
leading coefficient need no longer be a constant. All of its finite zeros
are accounted for, including branches escaping to infinite fibre coordinate.
There is no bound on its degree or on lower coefficients. The new explicit
guards are its nonvanishing at x=0 and a multiplicity bound at other roots.
No source normalization producing these guards is asserted.

The argument is in the exact field C(x,z), not a formal replacement for it.
On the exact F surface the resulting theorem excludes arbitrary RATIONAL
mates for an infinite family of variable-leading first coordinates. It does
not exclude every bracket-one pair or prove universal A1.

## 1. General theorem

Fix h>=2, m>=1, N>=1 and use the bracket {x,z}=x^h. Let

    H(x,z)=sum_(i=0)^N a_i(x) z^i in C[x,z],
    a_N != 0,  a_N(0) != 0,
    F=H/x^m,  D=deg_x a_N.

For every nonzero root alpha of a_N let r_alpha be its multiplicity.
For every root beta of H(0,z) let s_beta be its multiplicity. Suppose

    m-D <= N(h-1),                                  (1.1)
    m >= s_beta(h-1) for every beta,                 (1.2)
    r_alpha <= N for every alpha != 0.              (1.3)

**Theorem VL.** There is no G in C(x,z) with {F,G}=kappa in C*.
If (1.1), all of (1.2), and all of (1.3) are strict, every geometric
generic fibre component of F has positive genus.

If a_N has no nonzero roots, (1.3) is vacuous. Equality in any bound means
at-most-simple poles, not necessarily holomorphicity. Multiplicity in
(1.3) is ordinary univariate root multiplicity, not normal ramification.

### Exact generic fibre

Let T be transcendental, k an algebraic closure of C(T), and take a smooth
projective normalization of any component of

    H(x,z)=T x^m.                                    (1.4)

The coordinate x is nonconstant. A vertical component at x=0 would require
H(0,z)=0 identically, impossible because a_N(0)!=0. At x=alpha!=0 it would
require H(alpha,z)=T alpha^m identically, impossible over C(T). Generic
separability and smoothness on the smooth locus of the rational function
F in characteristic zero ensure H_z is nonzero in each component field.

The nonzero time form and mate identity are

    eta=x^(m-h) dx/H_z,          dG=-kappa eta.        (1.5)

We prove that eta has at most simple poles at EVERY place of (1.4).

## 2. First parameter dependence, including escaping finite branches

At any chosen place, take an exact ramified parameter x=tau^(-e) at
infinity or x-alpha=tau^e at a finite alpha. Expand z as a Laurent series
with coefficients in k. Some coefficient lies outside C, since otherwise
(1.4) could not involve T. The exponent of the first such coefficient is
well defined, and its preceding prefix is finite. The coefficient c is
transcendental over C because C is algebraically closed.

At infinity write

    z=beta+x^lambda(c+lower x-powers),

where beta is the finite preceding Laurent-Puiseux polynomial over C.
In the finite Laurent expansion H(x,beta+x^lambda Z), its largest
x-exponent is exactly m: a larger one would give a nonzero polynomial over
C vanishing at c, and a smaller one cannot supply T x^m. Its coefficient
P_m(Z) satisfies P_m(c)=T, so P_m'(c)!=0. Consequently

    leading_x_exponent(H_z)=m-lambda.

The Z^N coefficient is a_N(x)x^(N lambda), whose largest exponent is
D+N lambda. It cannot exceed m. Therefore

    lambda <= (m-D)/N,
    ord_tau eta = e(h-1-lambda)-1 >= -1               (2.1)

by (1.1). No monic division by a_N has been used.

At x=0, nonvanishing of a_N(0) makes every branch z finite; its limit is
a root beta_0 of H(0,z). If this root has multiplicity s, write

    z=beta+x^lambda(c+higher x-powers), beta(0)=beta_0.

Here lambda>0. In H(x,beta+x^lambda Z), the smallest exponent is m, with
nonconstant coefficient P_m satisfying P_m(c)=T and P_m'(c)!=0. Thus
ord_x H_z=m-lambda. The coefficient of Z^s is

    x^(s lambda) H^(s)_z(x,beta)/s!,

and the Taylor coefficient is a unit at x=0. Hence m<=s lambda. It follows
that

    ord_tau eta=e(lambda-h+1)-1
                >= e(m/s-h+1)-1 >= -1               (2.2)

by (1.2). This is the earlier repeated-finite-root argument, reconstructed
here at precisely the same scope.

**New finite-place bound.** Let alpha!=0 be a root of a_N of multiplicity
r, and put s=x-alpha. The Laurent expansion of z may have a pole. Do NOT
assume this place belongs to the affine surface. Write, allowing negative
lambda and a Laurent prefix beta,

    z=beta+s^lambda(c+higher s-powers).

In H(alpha+s,beta+s^lambda Z), the smallest s-exponent is exactly zero.
Indeed the right side T(alpha+s)^m has nonzero constant term T alpha^m;
a negative exponent would force a nonzero coefficient polynomial to vanish
at the transcendental c. Its exponent-zero coefficient satisfies
P_0(c)=T alpha^m, so P_0'(c)!=0. It follows that

    ord_s H_z=-lambda.

The coefficient of Z^N has order r+N lambda, and must have order at least
zero. Thus lambda>=-r/N. Since x^(m-h) is a unit at this place,

    ord_tau eta=e(1+lambda)-1
                >= e(1-r/N)-1 >= -1.                 (2.3)

This accounts for both finite-z and infinite-z branches over alpha. In
particular, simple zeros of a_N cause no gap, however large N or the
lower coefficients may be. A root of multiplicity exactly N still permits
only a simple pole. A multiplicity greater than N is NOT excluded here.

The derivative leading terms above cannot vanish by cancellation: P'(c)
is nonzero, and substitution of higher-order terms in the actual series
does not change its leading coefficient. Only the prefix preceding the
first T-dependent coefficient is finite. No entire series is truncated.

## 3. Remaining places and global contradiction

At any other finite nonzero x, a_N is a unit. After normalizing by that
LOCAL unit, z is integral over the local valuation ring, hence finite.
The generic fibre of F on G_m x A1 is smooth. For example, every curve
in its critical locus maps to a constant value in characteristic zero;
there are finitely many such components and isolated critical values.
The transcendental T avoids them. The Hamiltonian time form is regular
on this smooth affine generic fibre. Apparent H_z denominators in (1.5)
are therefore removable at these places.

Equations (2.1)--(2.3) and this regularity statement exhaust the complete
curve. A rational function with a pole of order b>=1 has differential
with a pole of order b+1>=2. Consequently (1.5) would force G to have no
poles on the complete component, hence to be constant, contradicting
eta!=0. This proves Theorem VL. Under strict inequalities, all displayed
lower bounds are greater than -1, so integral orders are nonnegative.
The nonzero holomorphic differential then proves positive genus.

## 4. The exact quadratic surface, with arbitrary correction layers

Let a!=0 and use

    B_a=C[x,v,w]/(x^2 w-v(v-a)),
    {x,v}=x^2, {x,w}=2v-a, {v,w}=2xw.

Take the unique normal form

    F=sum_(j=0)^M (b_j(x)+c_j(x)v) w^j, M>=1.

There are two cases. If c_M=0, put N=2M and L=b_M. If c_M!=0, put
N=2M+1 and L=c_M. Assume

    L(0)!=0,
    every nonzero root of L has multiplicity <=N.     (4.1)

**Corollary VL-B.** F has no rational Poisson mate in Frac(B_a).
Every lower b_j,c_j is arbitrary, as is b_M in the second case. There is
no bound on deg L. In particular ANY squarefree L nonzero at zero works.

To prove it, set H=x^(2M)F after substituting w=v(v-a)/x^2. Its degree in
v is N, with leading coefficient L, and

    H(0,v)=(b_M(0)+c_M(0)v) [v(v-a)]^M.

Its largest root multiplicity is at most M in the first case and M+1 in
the second; it is never larger than 2M. With m=2M,h=2, (1.2) holds.
Also m-deg L<=m<=N, so (1.1) holds. The remaining premise is exactly
(4.1). This is a direct check on the literal element, not a target-ring
localization. For c_M!=0,M>=2 and all root multiplicities of L strictly
less than N, the generic components have positive genus.

For example, for every M>=2,D>=1, arbitrary b_M and arbitrary lower layers,

    F=((x^D+1)v+b_M(x))w^M
       +sum_(j<M)(b_j(x)+c_j(x)v)w^j

is excluded. Its cleared leading coefficient is genuinely nonconstant;
x^D+1 is squarefree and nonzero at zero. These families were outside
Theorem A of `proof.md`.

The field-trace argument in that proof, independently reconstructed in
`review-time-astra/review.md`, transfers this no-RATIONAL-mate conclusion
through the reviewed cubic decoder, even for mates in the entire original
plane function field. No regularity of trace is assumed.

### Consequence using both leading equations

For a hypothetical regular pair F,G, write their positive v-degrees as
N_F,N_G and their Laurent leading coefficients as l_F,l_G in C[x,x^-1].
The coefficient of v^(N_F+N_G-1) in the EXACT bracket-one equation gives

    N_G l_F' l_G-N_F l_F l_G'=0.

Thus l_F^(N_G)/l_G^(N_F) is a nonzero constant. In particular, at every
alpha!=0 their normalized multiplicities agree:

    ord_alpha(l_F)/N_F=ord_alpha(l_G)/N_G.             (4.2)

If either member satisfies the nonvanishing-at-zero premise of (4.1),
then some nonzero alpha must have BOTH

    ord_alpha(l_F)>N_F,   ord_alpha(l_G)>N_G,

or the pair is excluded by VL-B. The alternative is that the relevant
leading coefficients vanish at the distinguished fibre. This is a joint
restriction, not a claimed descent; the existence of such highly multiple
common leading factors has not been contradicted universally.

## 5. Sharp controls, execution and scope

(1) The root-multiplicity bound is load-bearing. In the exact rational
field with {x,z}=x^2 set

    f=(x-1)^2 z/x^2,  g=1/(x-1).

Then {f,g}=1. For every N>=1, F=f^N and G=g/(N f^(N-1)) again have
bracket one. Here H=(x-1)^(2N) z^N,m=2N. The infinity and zero-root bounds
hold, but the nonzero leading root has multiplicity 2N>N. These are
rational-field controls, not regular surface pairs or Keller sources.

(2) Equality r=N is genuinely logarithmic. On the generic component of
F=((x-1)z/x)^N with value T=c^N, z=c x/(x-1), the time form is

    eta=dx/[N c^(N-1) x(x-1)].

Its residues at 0 and 1 are nonzero. Therefore replacing "at most simple"
by "holomorphic" without strictness would be false.

(3) Nonvanishing at zero remains explicit. The regular surface function
v(v-a)=x^2w has the rational mate 1/[x(2v-a)]. Its normal-form leading
coefficient is x^2, so it is outside (4.1). This does not give a REGULAR
mate in B_a.

(4) The prior all-moment/fixed-jet and simultaneous retained-line controls
do not supply a full bracket-one identity; they cannot replace that
hypothesis. This theorem uses the full generic-fibre equation and every
place, not agreement to any finite order. The actual C3 map remains a
negative dimensional calibration: its coordinate fibres are surfaces,
not the complete curves used here. Nothing here makes it invertible.

The companion `check_variable_leading.py` tests the cleared polynomial,
all root multiplicities in exact representative families, chart pullbacks,
explicit generic-component differentials and the sharp rational controls.
These are author checks, not an independent review or an all-degree search.
The universal assertion is the proof above. The earlier author checks and
both independent review inputs are left unchanged.

Unrestricted surface-pair exclusion, a producer covering leading zero at
x=0 or arbitrary higher multiplicities, universal A1, and JC2 remain open.

## Execution receipt and publication pin

Pre-publication main: `05c8145873a7fc817f45626c2fcaa463ab98da32`.
The two intervening commits were compared: they modify the triad work
and its planning records, not these F dependencies.
`python3 check_variable_leading.py` passed under Python 3.13.5 / SymPy 1.14.0.
Checker SHA-256: `3f8f66c8d9e6e768bb1fdcede2b33e853868a4dd40700b328b4c559f9c18fdc6`.
The unchanged `check_exact.py` and `check_boundary.py` were replayed
and passed, including the actual C3 determinant/collisions and joint
retained-line countercontrol. No independent review is claimed.
