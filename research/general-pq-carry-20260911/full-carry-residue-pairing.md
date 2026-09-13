# Full scalar-window residue pairing and moving-root rigidity

13 September 2026. **PROVED HERE at the stated scope; independently audited.** The terminal
unrestricted JC2 claim remains OPEN. This is a constructive description of
the *full* coefficient linearization, not a proof that local invertibility
forces polynomial descent or eliminates the scalar carrier.

## 1. Inputs, purpose and prior art

Work over a characteristic-zero field K. Let

    A(t)=t^n+sum_(k=0)^(n-2) u_k t^k,  n>=2,
    U(A)=sum_(r in I) lambda_r A^(r/p),  p|n,
    B=[U]_+,  deg_t B=m>=1,

where I is finite, every lambda_r is held fixed in a coefficient variation,
and the selected roots have monic Laurent leading terms. All zero choices of
lambda and all repeated-root strata are retained. The theorem applies at a
state with the **entire pre-scalar shape**

    U-B=O(t^(1-n)).                                      (1)

Thus G_j=[t^(-j)]U is zero for 1<=j<=n-2; G_(n-1)=sigma
need not vanish. Let G=(G_1,...,G_(n-1)). Its variables are the n-1 ordinary
coefficients u_0,...,u_(n-2), not just the digits with D frozen.

The finite packet in `finite-magnus-transverse-packet.md` supplies exactly
these inputs on an actual signed-strip Keller branch. Here n=beta*p,
m=beta*q, K=C(z), and

    A_z B_t-A_t B_z=c(z)=kappa*beta*z^(Delta-1),
    sigma=kappa*z^Delta/(p*Delta),  Delta=beta-alpha.

The construction also interfaces with the full chart/scalar calculation on
`max` at `ad405fc3f6d85293508ba4702a10aa721a375b7c`, particularly
`signed-strip-keller-chart-application.md`. It does not use the auxiliary
one-row square/bracket systems there as though they were actual Keller pairs.

**Prior art.** Guccione--Guccione--Valqui, *A system of polynomial equations
related to the Jacobian Conjecture*, arXiv:1406.0886v3 (7 April 2024),
Theorem 2.3, prove invertibility of their full root-coefficient system under
a polynomial Bezout hypothesis. Their canonical-system and finiteness
results are upstream context, not new theorems claimed here. Primary source:
https://arxiv.org/html/1406.0886v3 . The present proof independently gives the
reduced n-1 by n-1 residue matrix, its determinant with normalization, an
inverse from the literal Keller equation, and its consequences for the
repository's moving-D kernel. No historical novelty claim is made.

## 2. The exact reduced Jacobian

Put f=A_t, g=B_t and a=n-1. Rows are indexed by 1<=j<=a and columns by
0<=k<=a-1. Then on (1),

    H_jk = partial G_j/partial u_k
         = [t^(-j-k)] g/f.                              (2)

**Proof.** For an arbitrary delta A of degree at most n-2, the literal finite
packet differentiates as

    delta U=U_A delta A=(U_t/A_t)delta A.

Condition (1) gives U_t-B_t=O(t^(-n)). Since A_t has degree n-1 and leading
coefficient n, the error in replacing U_t/A_t by B_t/A_t, after multiplication
by delta A, is O(t^(-n-1)). It contributes nothing to rows 1,...,n-1.
Taking delta A=t^k proves (2). All later Laurent terms remain present; they
have been bounded, not set to zero. This argument is not valid at an arbitrary
D-preblock state whose scalar block still has higher powers of t.

In particular, H is the Hankel matrix of the negative coefficients of g/f.
Its entries can be computed by polynomial remainders alone.

## 3. Perfect pairing, resultant and constructive inverse

For any polynomial h define

    L_f(h)=[t^(-1)]h/f
          = (coefficient of t^(a-1) in rem_f(h))/n.

This descends to K[t]/(f). In the basis 1,t,...,t^(a-1), put

    Q_f=(L_f(t^(i+j)))_(0<=i,j<a),
    M_h=matrix of multiplication by h modulo f.

Then, with row i=j-1 in (2),

    H=Q_f M_g.                                          (3)

The pairing Q_f is perfect whether or not f is squarefree. Indeed its entries
are zero for i+j<a-1 and equal 1/n on i+j=a-1. Reversing the columns makes
it triangular, hence

    det Q_f=(-1)^(a*(a-1)/2)/n^a.                        (4)

Its inverse is polynomial in the coefficients of f after inverting the
already nonzero integer n. No discriminant or root difference is inverted.

Write b=deg_t g=m-1, and take the f-first resultant convention

    Res_t(f,g)=n^b product_(f(theta)=0) g(theta),

with multiplicities. The determinant of M_g is this product. Equivalently
this is the determinant/norm in the finite quotient algebra; the identity
extends to repeated roots as a polynomial identity. Thus

    det H=(-1)^((n-1)*(n-2)/2)
          *Res_t(A_t,B_t)/n^(n+m-2).                    (5)

The resultant sign is part of this statement. The checker constructs its
Sylvester matrix explicitly and does not depend on a library's handling of
argument-order swaps.

Now suppose A and B are actual polynomial-in-t functions over C(z), with

    A_z g-f B_z=c(z)!=0.                                 (6)

In K[t]/(f), g has the explicit inverse A_z/c. Consequently

    H^(-1)=M_(A_z/c) Q_f^(-1).                           (7)

This is a supplied inverse, not a generic-rank argument. In the actual chart
all coefficients lie in R=C[z,z^(-1)], and c is a unit of R. Equations (3),
(4), (6), (7) therefore hold over R itself: H is unimodular on the punctured
source line. Individual digit coefficients may be zero, D may move, and f
may have repeated roots. None requires a separate rank case.

The singular locus of this *full scalar-window coefficient map* is exactly
Res_t(A_t,B_t)=0, within the stated fixed-degree/full-window setting.
It is not the discriminant of D or of A_t. Equation (6) excludes it for an
actual Keller branch at every z!=0. This does not exclude degenerations at
the two boundary points or singularities of other auxiliary maps.

## 4. Exact kernel and scalar flux, not false annihilation

Assume now that the packet constants lambda_r are also constant in z.
Differentiate its coefficients along an actual branch. By (6),

    (g/f)A_z=B_z+c/f.

The first negative term of c/f is (c/n)t^(1-n). Hence

    H*(u_0',...,u_(n-2)')^T=(0,...,0,c/n)^T.             (8)

In particular A_z is nonzero. Because H is invertible,

    ker d(G_1,...,G_(n-2)) = K*A_z,                     (9)
    ker d(G_1,...,G_(n-1)) = 0.                        (10)

The source-motion vector has scalar flux c/n, not zero. This explains why
unqualified annihilation of a coefficient-field pre-scalar kernel is the
wrong goal. It is also not an admissible-plane deformation theorem: a scalar
multiple of A_z need not obey the original-plane support conditions, the
fixed normalization, or the endpoint constraints. Those must be imposed on
the exact surviving direction rather than silently dropped.

For a general requested infinitesimal change v of the full window, the unique
coefficient change is H^(-1)v, given by (7). When packet constants vary as
parameters, retain their columns explicitly:

    H delta u + sum_r delta lambda_r
        *([t^(-j)]A^(r/p))_(j=1,...,n-1) = delta G.       (11)

There is no assertion that lambda variations vanish.

### D-adic dimensions and the missing scalar-shape rows

The map from a monic depressed D of degree beta together with all degree-less-
than-beta digits C_0,...,C_(p-2) to

    A=D^p+sum_(h=0)^(p-2) C_h D^h

is a polynomial coordinate isomorphism over Q. Its inverse is the monic
approximate-root algorithm followed by monic division; it uses only powers
of the integer p as denominators. Both spaces have n-1 coordinates.

At a full-window state, R_1=...=R_(p-1)=0 is equivalent to
G_1=...=G_(n-beta)=0. The conversions of these rows are triangular with unit
diagonal, so their derivatives have the same rank. Consequently:

    only D-preblocks fixed:             kernel dimension beta-1;
    also the higher scalar shape fixed: kernel dimension 1;
    also the scalar slope fixed:        kernel dimension 0.       (12)

All statements are over the coefficient field with packet constants fixed.
The additional beta-2 shape rows are the coefficients above t^1 in R_p.
They must not be omitted. The constant rho in R_p lies at ordinary Laurent
order -n, outside this square map. The a_(-p)/A mode can change rho without
changing B or any of G_1,...,G_(n-1), and is retained separately.

Equation (12) resolves the full local rank question without a fixed-D minor,
a sampling assumption, or an exclusion of digit-discriminant strata.
It does not prove that the original-plane constraints kill the remaining
source trajectory, nor that D_P^K(V) has no pole.

## 5. Unique formal reconstruction, with its exact boundary

Fix a regular source point z0!=0, the packet constants, an initial A0, and
specified formal values G(z) agreeing at z0. Suppose H0 is invertible.
Then there is exactly one coefficient series A(z0+h,t) through A0 realizing
these values. At order h^ell, after lower orders have been computed,

    H0 * u_ell = requested_coefficient - known_lower_order_terms. (13)

This proves existence and uniqueness inductively, because the G_j are
polynomials in the finitely many coefficients of the monic A and the fixed
packet constants. The coefficient u_ell enters linearly with matrix H0;
no fresh unconstrained root/digit jet appears.

Use exact coefficient arithmetic and the same H0 inverse at each order.
Do not rebuild an independent high-order row system after each step.
This does **not** imply that the resulting series is polynomial, rational,
or globally source-compatible. A constructive way to test a branch against
the finite source-degree bounds is the next application; invertibility alone
must never be promoted to that global conclusion.

## 6. Checks, scope and next executable question

`check_full_carry_residue_pairing.py` independently compares the actual finite
packet derivative with (2), checks (3)--(7) including repeated/common roots,
and checks (8)--(12). It includes literal automorphisms, a nondividing all-
active 3:5 coefficient state, and an off-full-window control where replacing
the true derivative by (2) is invalid. The latter coefficient state is not
claimed to have global source/endpoint attachment. Finite checks are self-
audit, not a substitute for the proofs above.

The next useful task is to impose the original-plane finite support on the
uniquely reconstructed branch, with all lambda parameters retained. In the
hatted source chart those support conditions are finite polynomial degree and
marked-divisibility conditions. This is more precise than another sampled
moving-root rank calculation. It remains a substantive global obligation.

No theorem here excludes the genuine automorphism control from the transverse
packet note. No unrestricted front-end reduction, terminal proof, degree-loss
transformation or Lean certification is claimed by the replay. The independent
proof audit is recorded in `source-euler-finite-reconstruction-20260913.md`.
