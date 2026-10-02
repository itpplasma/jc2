# General coupled-Phi finite monic key algebra

2 October 2026. Consumer `B0_NEW_GLOBAL_INPUT`. Source-produced theorem
candidate; fresh independent review and controller promotion pending.

## Source theorem and gain

Retain ONE actual polynomial Keller pair `S=C[x,y]`, `R=C[P,Q]`,
`K=Frac(R)`, `L=Frac(S)`, `J(P,Q)=kappa!=0`, and the reviewed common
double-gap source identities, with

    d=rg, e=sg, g>=1, gcd(r,s)=1, 1<r<s,
    p>q>=2, gcd(p,q)=1, M=x^p*y^q, D=p+q,
    rho=M*f^(1/d), f in 1+XY*C[X,Y], P=rho^d,
    Phi(t)=sum_(j=1-d)^e c_j*t^j, c_e=beta!=0,
    Q=Phi(rho)-delta,
    delta=C*xy*rho^-d*(1+XY*H), C!=0,
    X=1/x, Y=1/y, H in C[[X,Y]].                 (1)

The reviewed gap written using `M^-d` has this equivalent form after
absorbing the binomial unit into H. All operations stay in the SAME
double Laurent completion; `rho` is never asserted to lie in L.
No Hamiltonian N=1, bound on polynomial degrees, or bound on Phi support
is assumed. The principal requested residual `g>=3` is included; the
theorem also applies at `g=1,2` whenever these exact source premises hold.
The excluded `q=1` source requires a different gap adapter and stays open.

Define the finite characteristic sequence

    j_1=e, h_0=d, h_1=g, n_1=r, nu_1=e.

Whenever possible, let `j_i` be the largest support exponent below the
previous characteristic exponent that is NOT divisible by `h_(i-1)`;
set

    h_i=gcd(h_(i-1),j_i), n_i=h_(i-1)/h_i,
    S_(i-1)=sum_(l<i)(n_l-1)*nu_l,
    nu_i=S_(i-1)+j_i.                           (2)

Stop at `i=m`, with `h=h_m=gcd(d,{j:c_j!=0})`. Each subsequent
characteristic step divides h by at least two, so there are at most
`floor(log_2 g)` steps after the first. All resonant coefficients remain
in the truncations used below; they are not discarded by this selection.

There exist ACTUAL target polynomials `G_1=Q,G_2,...,G_m,Z in R`,
monic in Q, whose Q-degrees and source initial forms are

    deg_Q G_i=d/h_(i-1),  in(G_i)=alpha_i*M^nu_i,
    deg_Q Z=d/h, in(Z)=alpha_Z*xy*M^B,
    B=sum_(i=1)^m(n_i-1)*nu_i-d, alpha_i*alpha_Z!=0. (3)

They give the unique finite canonical basis

    P^k * prod_i G_i^b_i * Z^l,
    k,l>=0, 0<=b_i<n_i.                         (4)

The resulting EXACT embedded initial algebra and field are

    gr R=C[M^d,M^nu_1,...,M^nu_m,xy*M^B],
    Frac(gr R)=C(M^h,xy).                       (5)

Before: N=1 supplied an exact initial algebra; the unbounded N>1
complement lacked a source-produced finite monic completion. After:
(2)--(5) supply it for EVERY finite Phi permitted by the complete source
gap, including every canonical N>1 and every coefficient between the
characteristic exponents. This is a finite algebra construction, not a
degree-lowering Keller replacement or a global inverse proof.

## Telescopic semigroup and the cutoff

Let `Gamma_i=<d,nu_1,...,nu_i>` and use its conductor relative to its
value group `h_i Z`: every nonnegative multiple of h_i at or above
`c_i` belongs to Gamma_i. Initially

    Gamma_1=<d,e>, c_1=(r-1)*e-d+g=g*(rs-r-s+1).

Since `r,s>=2` are coprime, `c_1>=2g`. At every later step the
inductive conductor formula is

    c_(i-1)=S_(i-1)-d+h_(i-1).

The source cutoff `j_i>=1-d` in (1) gives

    nu_i>=c_(i-1)-h_(i-1)+1>h_(i-1),            (6)

where the last inequality uses `c_(i-1)>=2h_(i-1)`. Hence the new
value is positive. The integer `n_i*nu_i` is divisible by h_(i-1), and

    n_i*nu_i>=2*(c_(i-1)-h_(i-1)+1)>c_(i-1).

It therefore belongs to the preceding semigroup. This proves the
telescopic property, including NONNEGATIVE representations.

Repeated reduction by these relations gives representatives
`sum_(l<=i)b_l*nu_l`, `0<=b_l<n_l`, for every residue class in
`h_i Z/d Z`. They are distinct: reduce a putative equality successively
modulo `h_(i-1),h_(i-2),...`. Thus they are the Apéry representatives,
with maximum `S_i`. Their conductor is exactly

    c_i=S_i-d+h_i.                              (7)

All existing generators exceed h_i, and (6) makes the new one exceed it
as well. The normalized numerical semigroup has no generator 1, so its
conductor is at least two. Consequently `c_i>=2h_i`, closing the
induction. In particular the final `B=c_m-h>=h>0`, and h divides B.

## Source-produced monic polynomialization

Suppose keys through stage i-1 have been produced. Truncate Phi by
keeping EVERY support term with exponent strictly greater than j_i;
call the result `Phi_<i`. Its stabilizer in mu_d is exactly
`mu_(h_(i-1))`. Its distinct-conjugate minimal relation is

    A_i(P,Q)=prod_(omega in mu_d/mu_(h_(i-1)))
                (Q-Phi_<i(omega*t)), t^d=P.     (8)

The product is invariant, so its coefficients belong to
`C[P,P^-1]`. It is monic in Q of degree `q_i=d/h_(i-1)`.

Counting when distinct conjugates first separate gives

    sum_(omega!=1) max{j in support Phi_<i:
                         c_j*(1-omega^j)!=0}=S_(i-1). (9)

This is also an elementary induction: when a new characteristic lowers
h by n, each previous separated root has n copies, and the n-1 newly
separated roots first differ at the new exponent j. Thus the sum becomes
`n*S_old+(n-1)*j=S_old+(n-1)*nu_new`, as in (2).

Evaluation of (8) at `P=t^d,Q=Phi(t)` consequently has a nonzero
leading scalar term `const*t^(S_(i-1)+j_i)=const*t^nu_i`. The matching
factor contributes `c_(j_i)*t^j_i`; every other factor contributes its
earlier first difference. The corresponding derivative in Q has leading
exponent S_(i-1). The delta error in (1) has degree `-dD+2`, smaller
than every retained Phi exponent because `(j+d)D-2>=D-2>0`.
Therefore the actual source evaluation `A_i(P,Q)` has scalar leading
form `const*M^nu_i`; the transverse term is lower, of degree
`(S_(i-1)-d)D+2`.

The prior monic keys give a triangular basis for Q-degrees below q_i:

    B_b=prod_(l<i)G_l^b_l, 0<=b_l<n_l.

Their distinct Q-degrees are exactly `0,...,q_i-1`. Expand

    A_i=Q^q_i+sum_b a_b(P)*B_b,
    a_b(P) in C[P,P^-1].                        (10)

Discard ONLY the negative powers of P in these Laurent coefficients,
producing the polynomial G_i. Every discarded term has actual source
degree at most

    (sum_(l<i)b_l*nu_l-d)D
        <=(S_(i-1)-d)D.                         (11)

The same bound holds in abstract evaluation at Phi. Since
`nu_i>=S_(i-1)-d+1`, (11) is strictly below the scalar leading degree.
Thus G_i is an actual polynomial, monic of degree q_i, with the desired
nonzero initial form. This uses the already produced key basis, not
raw powers of Q; truncating raw Laurent coefficients can fail.

For the FINAL key replace Phi_<i in (8) by the FULL Phi. Its stabilizer
is mu_h; let `A_fin` be its monic degree `d/h` Laurent relation. The
matching source factor is exactly `-delta`. Every other conjugate factor
has a nonzero leading difference above delta. Hence

    A_fin(P,Q)=const*xy*rho^(S_m-d)+lower degree,
    const!=0.                                  (12)

All replacements of a second factor by delta are lower, since delta
lies strictly below every differing exponent. Expand A_fin in the FULL
digit basis and discard negative P powers as in (10). Every discarded
term has degree at most BD by (11), while (12) has degree BD+2.
The resulting ACTUAL polynomial Z is monic of Q-degree d/h and has
precisely the transverse leading form claimed in (3).

## Canonical algebra and exact infinity invariants

Monic division makes R free over `C[P,Z]` with basis
`1,Q,...,Q^(d/h-1)`. The monic digit keys change this to the triangular
basis in (4), because their mixed-radix Q-degrees range from zero to
`d/h-1`. Each actual basis monomial has source initial form

    const*M^(d*k+sum_i b_i*nu_i+B*l)*(xy)^l.      (13)

These are pairwise distinct. The two source exponents first determine l
because `p!=q`. The scalar exponent equality then determines the last
digit modulo h_(m-1), the next digit modulo h_(m-2), and so on; finally
it determines k. No leading cancellation is possible in ANY finite
canonical expansion. This proves the complete equality (5).

For ordinary infinity valuation `v=-deg` on L, define
`G=gcd(hD,2)`. Equation (13) and Bezout integer combinations give
EXACT restricted value group `G Z`, hence `e0=G`. The degree-zero
homogeneous fraction field of (5) is exactly

    C((M^h)^(2/G)/(xy)^(hD/G))
      =C((x/y)^(h*(p-q)/G)).

It is realized by homogeneous fractions of actual source elements.
Thus `f0=h*(p-q)/G`, `e0*f0=h*(p-q)`, and the fundamental valuation
inequality gives ONLY `mu>=h*(p-q)`. Other extensions of this valuation
remain; no upper bound on mu, finite graded source extension, properness,
or polynomial inverse is inferred.

The theorem retains h>1 explicitly. It does not force primitive
Hamiltonian N=1 or h=1. It produces polynomial target key elements, but
no key is asserted to be a target coordinate or a Keller output. A legal
descent still needs a unit Jacobian pair and noninverse transport.

## Frozen proof inputs

Base `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`; full
`git diff --binary HEAD` SHA256
`31a7f3ee00ca6a84949d7df5ebccca468bbf65946164c7dfa19e3de41531778e`.
Every consulted mathematical input is hashed in
`/tmp/jc2-sol-general-n-algebra-20261002/freeze.json`, with an exact
tracked patch and a byte copy of the one untracked mathematical input.
The source producer used is `general-hamiltonian.md` section 1 and the
reviewed double-gap derivation in `two-infinity-gap.md` sections A--C.

This is a source-faithful finite characteristic construction over the
unbounded Phi domain. No finite search, delay/prefix extrapolation, local
branch evaluation, source-cover substitution, host or cluster work,
shared edit, commit, or push was used. Independent review is pending.
