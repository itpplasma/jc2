# A forced fourth-order obstruction at fixed source degree

2026-10-04. **AUTHOR ARGUMENT; independent mathematical reconstruction NOT RUN.**
Read base: `e90a7c31dc7a1cfb6c04061e6eca586ea87c3199` in `itpplasma/jc2`.
Controller investigation requested by the user, not a dispatched worker or an
acceptance of the pending parent review. Consumer: `B0_NEW_GLOBAL_INPUT`.

## Outcome and limits

For every integer m >= 2, the Hamiltonian tangent

    H1=(x^m,-m x^(m-1)y)

admits a constant-Jacobian lift through parameter order three with all source
coefficients in S_(2m-1), but admits NO lift through order four in that same
space. The coefficient m^4/4 of x^(4m-4) is forced in the fourth-order Jacobian
error, independently of all available lower terms and homogeneous correction
parameters. This is a uniform obstruction, not a census of finite cases.

This does not exclude a polynomial Keller source. It excludes a prescribed
coefficient tangent with a prescribed degree budget and parameter order.
The third-order witness is not an exact Keller pair. Larger budgets and
ramified parameters give exact polynomial automorphisms, written below.
The general all-order and arbitrary-source closing implications remain open.

The calculation strengthens the parent second-order test in its own scope.
It also corrects a possible strategic overinterpretation: failure of the
AUTONOMOUS Hamiltonian exponential to be polynomial does not imply failure
of every polynomial automorphism arc with that tangent.

## 1. The exact fourth-order theorem

Work over C. Write S_d=C[x,y]_(degree<=d), and fix

    m>=2, k=2m-1, U=x^m, V=-m x^(m-1)y.

Parameter order and total degree in x,y are different gradings. Consider

    F_t=(x,y)+t(U,V)+t^2(A,B)+t^3(C,D)+t^4(E,G) modulo t^5,
    A,B,C,D,E,G in S_k.

The coefficients of det J(F_t)-1 are precisely

    t:   U_x+V_y,
    t^2: A_x+B_y+J(U,V),
    t^3: C_x+D_y+J(U,B)+J(A,V),
    t^4: E_x+G_y+J(U,D)+J(C,V)+J(A,B).                 (1)

No normalization, residue field, completion of a boundary carrier, or inverse
of a hypothetical source map is used in this expansion.

### Existence through order three

Take

    A=m^2/(2k) x^k, B=m^2/2 x^(k-1)y, C=D=0.

Direct differentiation gives the FULL identity

    J(x+tU+t^2 A, y+tV+t^2 B)
      =1+(m^4/4)t^4 x^(4m-4).                       (2)

Thus (2) solves the equations modulo t^4 within source cap k. It is NOT a
constant-Jacobian polynomial map over C[t,x,y].

### Impossibility through order four

Let A_k,B_k denote the degree-k homogeneous parts of an arbitrary purported
solution. Write

    A_k=sum_(i=0)^k a_i x^(k-i)y^i,
    B_k=sum_(i=0)^k b_i x^(k-i)y^i.

The highest-degree part of the t^2 equation and the t^3 equation gives

    div(A_k,B_k)=m^2 x^(2m-2),
    J(U,B_k)+J(A_k,V)=0.                             (3)

The second equality is compulsory because its degree is 3m-3, strictly
larger than k-1=2m-2, the maximum degree of div(C,D).
Extract the first two powers of y in (3). Their coefficients are

    k a0+b1=m^2,             b1-k a0=0,
    (k-1)a1+2b2=0,          2b2+(m-k)a1=0.            (4)

The last pair has difference [2k-m-1]a1=3(m-1)a1=0. Hence

    a0=m^2/(2k), b1=m^2/2, a1=b2=0.                 (5)

Other parameters are not assumed zero. In particular b0 is allowed, and
resonant homogeneous solutions of the full equations are retained.
Nevertheless the coefficient of x^(2k-2) in J(A_k,B_k) is

    k(a0 b1-a1 b0)=m^4/4 != 0.                     (6)

Only the degree-k parts of A,B can contribute to this source degree.
In the t^4 equation, div(E,G) has degree at most 2m-2, and each mixed term
with H1 and (C,D) has degree at most 3m-3. Both are less than 4m-4=2k-2.
They cannot cancel (6). This proves the impossibility for every m>=2.

**Exact quantifiers.** The obstruction is to the existence of ANY corrections
through t^4 with these same caps and this first tangent, not merely to extending
the particular witness (2). The independent coefficient solver in verify.py
keeps all degree-k coefficients; it confirms that (6) is unchanged by the full
linear solution space, including its resonances. The written degree argument
handles every lower homogeneous term and every m, without finite testing.

## 2. Larger-degree exact curves: the obstruction must not be overstated

For m>=2 and parameter tau, put

    L=x+tau*y+tau^2*x^m,
    P=x+tau^2 L^m,
    Q=y+tau*x^m-tau L^m.                            (7)

These are the composition of two exact shears. First apply
(x,y)->(x,y+tau*x^m); then apply the shear associated to x+tau*y with
coefficient -tau. Thus J(P,Q)=1 identically. The polynomial inverse is

    W=X+tau*Y,
    u=X-tau^2 W^m,
    v=Y+tau W^m-tau u^m.                            (8)

For a direct check, P+tau Q=L. Substitution in (8) returns x,y. Conversely,
for (u,v) in (8), u+tau v+tau^2 u^m=W, and (7) returns X,Y.
These are both inverse compositions, not a one-sided verification.

The first nonzero parameter term of (7)-id is

    tau^2 (x^m,-m x^(m-1)y).

The generic source degree is exactly m^2, greater than 2m-1. Both changes
matter: this is a larger degree cap AND a ramified first nonzero parameter
order. Replacing tau^2 by t is not automatically an arc in C[[t]][x,y], since
odd powers of tau need not vanish. Consequently (7) is a positive control,
not a counterexample to Section 1.

## 3. Every polynomial Hamiltonian tangent has a polynomial integration
##    if the source budget may be enlarged

This elementary shear construction is known-type approximation mathematics,
not a historical-priority claim. It distinguishes an arbitrary integrating
curve from the exponential of a fixed autonomous vector field.

Let H=(U,V) be divergence-free, with degree<=m. Polynomial integration gives
K with U=-K_y, V=K_x, deg K<=m+1. Split K into homogeneous pieces K_n.
For each n>=1 the forms (x+j y)^n, j=0,...,n, are a basis of the binary forms
of degree n: their coefficient matrix is the Vandermonde matrix (j^i)
multiplied by the nonzero row factors binomial(n,i). Thus

    K_n=sum_(j=0)^n c_(n,j)(x+j y)^n.

The vector field associated to one summand is

    W_(n,j)=n c_(n,j)(x+j y)^(n-1)(-j,1).

It fixes ell=x+j y. Therefore id+t W_(n,j) is an exact polynomial shear,
with inverse id-t W_(n,j) and determinant one. Compose all these finitely
many shears in any fixed order. At t=0 the product is id and its derivative
is the sum H. Reversing the factors and replacing t by -t gives an exact
polynomial inverse over C[t]. A crude explicit source-degree upper bound,
for both the curve and its inverse, is

    B(m)=product_(r=2)^m r^(r+2), B(0)=B(1)=1.       (9)

Zero factors can of course be omitted. There are at most r+2 shears of
source degree r; affine factors do not change the bound.

For m=2 the example is especially concrete:

    -x^2 y=-(x+y)^3/6+(x-y)^3/6+y^3/3.

The three corresponding quadratic shears give an exact degree-eight polynomial
automorphism curve whose TRUE first derivative is (x^2,-2xy). The constant
source-degree-three obstruction in Section 1 therefore cannot be enlarged
into a prohibition of every polynomial integration of that tangent.

### Finite parameter jets can always be matched, with growing degree

Let F_t=id+sum_(j>=1)t^j H_j be a formal constant-Jacobian curve whose H_j are
polynomial. Inductively suppose the polynomial automorphism curve Phi agrees
modulo t^j. Then Phi^(-1) o F_t=id+t^j W+O(t^(j+1)), where W is a polynomial
divergence-free vector field. Construct a polynomial shear-product curve
Psi_z=id+z W+O(z^2) as above and replace Phi by Phi o Psi_(t^j).
This agrees through order j, since 2j>=j+1. Every finite step has an actual
polynomial inverse. If each coefficient of F has source degree<=d, and both
Phi and its inverse have degree<=D, the new degree is bounded by

    D_new <= D * B(max(1,d D)).                      (10)

Indeed the coefficient W of Phi^(-1) o F has source degree<=dD. Formula (10)
is a bound for the displayed construction, not a lower bound or a sharp
minimum. It generally grows with the matching order. It supplies no single
bound for all orders. This is consistent with Anick's tame approximation,
whose primary statement concerns the spatial formal-power-series topology;
we have supplied the separate parameter-jet adapter rather than identifying
the two topologies without proof.

## 4. The actual-source scaling test and the remaining global implication

Any Keller map can be normalized for this test by explicit affine target
operations: if a=F(0), L=DF(0), then Fbar=L^(-1)(F-a) has Fbar(0)=0,
DFbar(0)=I and Jacobian one. This is an actual polynomial source/target
isomorphism; if G inverts Fbar, then w->G(L^(-1)(w-a)) inverts F.
We do NOT assume an inverse in making this normalization.

For such a normalized F of degree d, the canonical family

    F_t(z)=t^(-1) F(tz)
          =z+sum_(r=2)^d t^(r-1) F_r(z)              (11)

is polynomial in t and z, has source degree<=d, starts at id, ends at F,
and has constant Jacobian one. For t!=0 it is explicitly conjugate to F
by dilations. This classical construction is also written in BGV,
Proposition 26.7(1), printed p.119; it is not a new theorem of this packet.

In particular, hypothetical noninverse Keller maps ALREADY supply exact
all-order degree-bounded curves from the identity. A theorem merely finding
such a curve or showing its coefficient equations are solvable is not a
source exclusion. Every tangent constraint must be imposed along the entire
curve and connected to a genuinely global consequence.

For precision, here is the exact limit step the approximation route would need.
Let G=sum_(r>=1)G_r be the spatial formal inverse of normalized F, with each
G_r homogeneous of degree r. Its scaled formal inverse is

    G_t(z)=sum_(r>=1)t^(r-1)G_r(z).                  (12)

Suppose polynomial automorphism curves Phi_N agree with F_t modulo t^(N+1),
and the SOURCE degrees of all Phi_N^(-1) are bounded by ONE integer M,
independent of N. Inverting in C[x,y][[t]] shows that Phi_N^(-1) agrees with
G_t modulo t^(N+1). For any source monomial of degree>M, all coefficients
of its formal series in G_t consequently vanish. Thus G_r=0 for r>M.
The spatial inverse G is polynomial. Both compositions equal the identity,
as follows first formally and then as polynomial identities. This proves
F is an automorphism.

Conversely, if F is an automorphism, take Phi_N=F_t for every N; (12) is then
polynomial with fixed source-degree bound. Therefore the existence of such a
UNIFORM inverse-degree bound on this canonical family is equivalent to
invertibility of F. It is not a premise derived in Sections 1-3.

**No uncontrolled conclusion.** We have not proved this uniform bound, a marked
nonescape theorem, R_fin<=0, I*T=0, or a new exclusion of a minimum-RNS source.
The whole all-order job remains open. The fourth-order calculation is a real
higher-order discriminator but does not finish the requested unrestricted proof.

## 5. Literature and anti-rediscovery audit

The directly relevant 2026 BGV paper was already in the repository literature
ledger, but its Section 26 is essential here. Printed pp.116-119 describe the
bounded-inverse/closed-locus framework and the scaling/connectedness result.
Theorem 26.17 and its proof on p.123 show why bounded-degree Keller moduli
need not be smooth. Its characteristic-zero example uses the same monomial
Hamiltonian tangent as the parent order-two obstruction, up to a nonzero
scalar. Therefore the order-two nonsmoothness mechanism is PRIOR ART, not a
newly discovered general rigidity principle. The present all-m order-four
coefficient argument concerns a larger cap 2m-1; no historical novelty claim
is made without a separate exhaustive priority search.

Anick (1983), Theorem 1, proves density of tame automorphisms in the nonzero
constant-Jacobian endomorphisms in the spatial formal topology. His conclusion
explicitly separates approximation from invertibility of the limit. Thus the
existence of arbitrarily deep tame approximations must not be rediscovered as
the missing JC2 theorem. Section 3 spells out our narrower parameter argument.

Neither connectedness of the bounded-degree Keller scheme nor closedness of
its automorphism locus implies equality. A connected variety can have a proper
closed subset. Nonsmoothness also says nothing by itself about the existence
of nonautomorphism geometric points. Do not conflate infinitesimal scheme
structure, reduced points, finite jets, parameter curves and global inverses.

The old coefficient-adic collision escape, and later whole-plane collision
countercontrols, are preserved in their original repository packets. They
are not presented here as new consequences of Section 4.

## 6. Verification and disposition

verify.py performs 140 exact supporting checks: full homogeneous coefficient
systems for m=2,...,8 (not only the four selected equations), a symbolic all-m
coefficient certificate, exact positive shears and both inverse compositions,
Vandermonde reconstruction, and the canonical scaling control. The full
coefficient oracles retain free parameters instead of selecting the displayed
witness. Their outputs and deterministic replay are frozen separately.

A preliminary control used syntactic equality between an expanded and a
factored polynomial. It was corrected to polynomial equality by subtracting
and expanding; the mathematical check was not removed or weakened.

Fresh independent mathematical reconstruction has NOT run. All prior graph
statuses, reviews, routes and target remain untouched. Publish the theorem as
an author-level scoped obstruction with its own review gate. Keep the general
higher-order job and the actual-source global closing law unproved; do not
create t^5,t^6,... descendants without a new uniform mechanism.
