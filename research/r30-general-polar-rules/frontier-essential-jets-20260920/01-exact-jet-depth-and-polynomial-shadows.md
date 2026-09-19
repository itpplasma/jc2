# Exact jet-depth thresholds and a uniform polynomial-shadow family

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial current-main read: `0b9e4ce609b20cc5c39275f0c05c3e05b3d21e6c`.
This continues the essential-jet assignment and independently derives the
normal-jet-depth criterion in SG note 155. It also proves a stronger
parameter-uniform family theorem. It does NOT prove endpoint-implies-growth
or unrestricted JC2. No historical novelty claim is made.

## 1. A finite degree threshold, not an appeal to stabilization

Let B=C[x,y], let P be nonconstant of total degree D>=1, and fix p in C.
For k>=1 define

    d_k(P,p)=min {deg T : J(P,T)-1 belongs to (P-p)^k B},

with infinity for an empty solution set. Use J(P,T)=P_x T_y-P_y T_x.

**Theorem 1.** If T satisfies this congruence, then either J(P,T)=1
exactly, or

    deg T >= (k-1)D+2.                                      (1)

Consequently

    sup_k d_k(P,p)<infinity
        iff P has an exact polynomial Jacobian mate.         (2)

More quantitatively, a solution of degree <=d at a single depth with
kD>D+d-2 is already an exact mate. If no exact mate exists, every finite
value d_k obeys the lower bound (1).

**Proof.** Put H=J(P,T)-1. A nonzero H divisible by (P-p)^k has degree
at least kD. Since kD>=1, it is nonconstant. T is then nonconstant, and

    kD <= deg H <= D+deg T-2.

This is (1). If all d_k<=d, choose kD>D+d-2 and apply (1). Conversely an
exact mate is a solution at every depth. This proves (2), including D=1.
No infinite-dimensional compactness, Noetherian limit or degree bound
independent of P is being asserted. QED.

**Interpretation for the endpoint programme.** For an actual Keller pair,
d_k(P,p)<=deg Q at every k. Proving unbounded d_k from an actual missing
endpoint is therefore still a substantive contradiction theorem. The
criterion itself cannot manufacture that geometric input. In particular,
linear growth once nonexistence of an exact mate is known is automatic,
not a new source obstruction.

## 2. Exact minimum for every P=x^r y^s-y

Let r>=1 and s>=2 be arbitrary integers, and put

    P=x^r y^s-y=y(a-1),     a=x^r y^(s-1),
    ell_k=ceil(k/(s-1)),    n_k=k+ell_k-1.

**Theorem 2.** This P has no polynomial Jacobian mate, but at every normal
depth k it has polynomial solutions. Their exact minimum total degree is

    d_k(P,0)=1+(r+s-1)(k+ceil(k/(s-1))-1).                  (3)

Minimum-degree representatives Q_k may be chosen coherently:

    Q_(k+1)-Q_k belongs to P^k B.                           (4)

This is an all-parameter polynomial-source control, not a truncated
non-Keller field substituted for a Keller source. The maps (P,Q_k) do not
have constant Jacobian. The first component is a submersion: P_x and P_y
never vanish simultaneously, as is checked immediately from their formulas.

### 2.1 Exact differential operator

For f in C[a], direct differentiation gives

    J(P,x f(a))=L f,
    L f=(1-s a)f+r a(1-a)f'.                              (5)

In particular

    L(a^n)=(1+r n)a^n-(s+r n)a^(n+1).                      (6)

Let alpha=1/r and beta=(s-1)/r, both positive. Define a linear functional
on polynomials by the exact beta integral

    Lambda(f)= integral_0^1 f(a) a^(alpha-1)(1-a)^(beta-1) da
               / Beta(alpha,beta).

This is equivalently the rational moment formula

    Lambda(a^n)=(alpha)_n/(alpha+beta)_n.

An integration by parts, with vanishing endpoint terms because alpha,beta>0,
or directly (6), gives

    Lambda(L f)=0,     Lambda(1)=1.                        (7)

Thus L f=1 has no polynomial solution.

### 2.2 Why the reduction covers arbitrary source polynomials T

This step is essential: an obstruction only for the ansatz x f(a) would
not prove (3).

Give x weight s-1 and y weight -r. P is homogeneous of weight -r,
and J(P,-) lowers weight by s-1. The ideal (P^k) is homogeneous. Therefore
projecting an arbitrary solution T to its weight-(s-1) component preserves
the congruence with right-hand side 1 and cannot raise total degree.

Let g=gcd(r,s-1), r'=r/g, s'=(s-1)/g and b=x^r' y^s', so a=b^g.
All nonnegative-exponent monomials of weight s-1 have exactly the form

    x b^n,   n>=0.

Thus the projected T is x f(b). Its residual is

    J(P,x f(b))-1=L_g f-1,
    L_g f=(1-s b^g)f+(r/g)b(1-b^g)f'.                     (8)

For a polynomial H(b), divisibility H(b) in (P^k)B is equivalent to

    b^ceil(k/s') (b^g-1)^k divides H(b) in C[b].            (9)

Indeed b^g-1 is coprime to xy, and divisibility by y^k demands
s' ord_b H>=k. Conversely these two divisibilities explicitly supply a
polynomial quotient by y^k(b^g-1)^k.

The ideal in (9) is preserved by b -> zeta b for zeta^g=1, and L_g
commutes with this action. Averaging f over these g substitutions leaves
only powers b^(gn), hence gives f_0=h(a). It still solves the congruence,
and deg(x h(a))<=deg(x f(b)). On C[a], (9) becomes precisely

    a^ell_k(a-1)^k divides L h-1.                         (10)

The finite averaging is a projection on the displayed polynomial algebra;
no polynomial change of source coordinates is being asserted. Every
arbitrary T has now been reduced without increasing its degree to the
one-variable problem (10).

For an exact mate the same projection gives Lh=1, contradicting (7).
Thus no polynomial mate exists at ANY total degree.

### 2.3 Sharp lower bound

For h of degree n, Lh has degree n+1, since its leading coefficient is
multiplied by -(s+r n), which is nonzero. By (7), Lh-1 is nonzero.
Equation (10) therefore implies

    n+1 >= ell_k+k.

Consequently

    deg T >= deg(x h(a)) >= 1+(r+s-1)n_k.                 (11)

The first inequality uses the degree-nonincreasing projections above.
This treats every source polynomial T, not just a bounded search or ansatz.

### 2.4 Matching upper bound and explicit residual

Write D_k(a)=a^ell_k(a-1)^k and set

    C_k= -1/Lambda(D_k)
        =(-1)^(k+1) Beta(alpha,beta)
                         /Beta(alpha+ell_k,beta+k).        (12)

The denominator is nonzero: the integrand for (-1)^k D_k is strictly
positive on (0,1). The image of L on polynomials of degree <=n_k has
dimension n_k+1 inside the space of degree <=n_k+1. It equals the kernel
of Lambda there by (7) and injectivity from the leading coefficient in (6).
Therefore there is a unique f_k of degree exactly n_k such that

    L f_k=1+C_k a^ell_k(a-1)^k.                           (13)

Set Q_k=x f_k(a). Then

    J(P,Q_k)-1
      =C_k x^(r ell_k) y^((s-1)ell_k-k) P^k,              (14)

which is a polynomial multiple of P^k. Its degree is exactly the lower
bound (11), proving (3).

### 2.5 Coherence, including the ceiling jumps

L preserves the ideal (D_k). In fact

    L(D_k h)=D_k{[(1+r ell_k)-(s+r(ell_k+k))a]h
                          +r a(1-a)h'}.

The induced operator on C[a]/(D_k) is invertible. By the Chinese remainder
decomposition, at a=0 its triangular diagonal entries are 1+r i,
0<=i<ell_k; at a=1 they are 1-s-r i, 0<=i<k. None is zero.
Since D_k divides D_(k+1), equations (13) at k and k+1 give
L(f_(k+1)-f_k)=0 modulo D_k. Invertibility gives

    D_k divides f_(k+1)-f_k.

Multiplication by x and the same y-divisibility calculation as in (14)
prove (4). Thus the Q_k define a genuine formal solution in the P-adic
completion, although they have no polynomial limit in B. QED.

## 3. Recovery and audit of SG note 155

For r=s=2, alpha=beta=1/2, ell_k=k, and (3) is

    d_k(x^2y^2-y,0)=6k-2.

Formula (12) reduces exactly to

    C_k=(-1)^(k+1)16^k/binom(2k,k).

The original binomial functional is Lambda(a^n)=binom(2n,n)/4^n.
The all-support projection, exact minimum and coherence are justified by
Theorem 2, rather than by extrapolation from finite rows.

The two primitive formulas in note 155 also follow directly. With
T_k=2xy[(a-1)f_k+1] and eta=2y dx+x dy, differentiation gives

    Q_k dP+x dy-dT_k=(L f_k-1) eta
                    =C_k[a(a-1)]^k eta.

Adding the identity d(PQ_k+xy) proves the companion formula for P dQ_k+y dx.
These are approximate primitive identities, with the explicitly NONZERO
error retained. They are not exact Keller potentials on the full source.

## 4. Controls and first remaining implication

For an automorphism, its polynomial mate makes d_k uniformly bounded and
Theorem 1 is respected. For the polynomial submersions in Theorem 2, all
finite normal orders are possible and the sharp degrees diverge. For the
localized endpoint family in the boundary-cancellation packet, rational
mates do not count as members of B=C[x,y]; using a Laurent-degree convention
would change the theorem. No contradiction with that control is claimed.

The boundary-cancellation packet already solves generic local cancellation.
Theorems 1--2 show precisely why arbitrarily high normal compatibility is
not a substitute for a polynomial mate or for a global endpoint theorem.

Still OPEN:

    an actual nonproper Keller endpoint
        => a proved lower bound tending to infinity for d_k

without assuming in advance that P has no polynomial mate. Establishing
such a bound must use additional source geometry; Theorem 1 by itself is
not that additional input.

## 5. Provenance and review handoff

Input: `../frontier-survivor-gluing-20260919/155-astra-normal-jet-depth-author.md`
and the exact polynomial control from `../frontier-boundary-cancellation-20260919/`.
This note supplies written proofs, not a claim that an independent reviewer
or CAS ran. The repository-wide gate was not run in this connector-only
integration. Leave existing reviews, receipts and evidence classes unchanged.

Fresh Luna review should focus on the two degree-nonincreasing projections,
the divisibility equivalence (9), the beta-moment normalization, and the
Chinese-remainder coherence proof. A finite replay may check r,s,k examples,
but the stated all-parameter results depend on these proofs, not that replay.
