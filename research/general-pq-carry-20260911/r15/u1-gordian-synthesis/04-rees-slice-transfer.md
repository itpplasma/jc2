# Native Rees transport: the unit survives, but the scalar no-slice pivot does not

Status: AUTHOR-PROOF identities and falsification analysis. There is NO theorem here excluding every supplied native terminal record, and NO promotion of arbitrary-counterexample coverage.

## 1. The original polynomial rows

For ANY integer weights wt(x)=a, wt(y)=b, decompose the actual finite polynomials P=sum P_i and Q=sum Q_j. The full Keller equation is equivalent to

    sum_(i+j=k+a+b) J(P_i,Q_j)=kappa*delta_(k0)       (R1)

for every integer k. Signed weights do not make the supports infinite. If p=max wt(P), q=max wt(Q), define honest homogenizations with a NEW variable zeta:

    P^h=sum zeta^(p-i)P_i, Q^h=sum zeta^(q-j)Q_j.

Then

    J_xy(P^h,Q^h)=kappa*zeta^(p+q-a-b).             (R2)

The exponent is nonnegative because the nonzero source occurs in (R1). This is an identity of polynomials before setting zeta=0. Its proof expands the left side and groups by i+j. Setting zeta=0 prematurely can erase the only nonzero source row.

The leading Hamiltonian in (R1) generally has a kernel containing powers of P_p. Hence its last coefficient is not automatically multiplied injectively by a nonunit. Composed shears P=x+y^d, Q=y+P^k satisfy all source rows and terminate polynomially for arbitrarily large d,k; they test this assertion on actual source polynomials, not on a contact-only model.

## 2. The ACTUAL supplied positive-contact chart

Use precisely R14-P1's native dictionary, note 01 at 47883e8100dfb765a3f5799d71ea57018c9d0a67:

    x=A(t)+z*t^R, y=t^-H, S=alpha+beta=R-H,
    F=Phi(P), G=Phi(Q), deg_t F=alpha, deg_t G=beta.

Here the capital R in the chart exponent is not the ring. The chart Jacobian gives

    J_(z,t)(F,G)=-H*kappa*t^(S-1).                 (R3)

Set tau=1/t and reverse the FINITE Laurent supports:

    f(z,tau)=tau^alpha F(z,tau^-1)=sum f_j(z)tau^j,
    g(z,tau)=tau^beta G(z,tau^-1)=sum g_j(z)tau^j.

Direct differentiation of (R3), without passing to an associated graded ring, gives

    beta f_z g-alpha f g_z
      +tau(f_tau g_z-f_z g_tau)=-H*kappa.           (R4)

Thus every coefficient is retained, and the unit appears at j=0:

    sum_(i+l=j)((beta-l)f_i' g_l-(alpha-i)f_i g_l')
        =-H*kappa*delta_(j0).                      (R5)

The inherited support bounds N_F=alpha+H*mV and N_G=beta+H*nV bound j on a supplied record; they do not themselves contradict (R5). At its largest possible row, (R5) is a weighted Wronskian of terminal coefficients. Such a Wronskian can vanish for nonzero coefficients, unlike multiplication by q^n in the fixed-q model.

## 3. Native decoding is not a rowwise operation

For F=sum f_(a,k)z^a t^k the exact decoder is

    D_(i,ell)(F)=sum_(a>=i,k) binom(a,i) f_(a,k)
                    *[t^(ell-k+R*a)](-A(t))^(a-i).  (R6)

Native polynomiality requires D_(i,ell)=0 unless ell=-H*j with (i,j) in the original support, followed by EVERY actual source, face and opposite-endpoint mark. Different radial rows contribute to the same native row. Therefore a final radial row is not an isolated individual native coefficient.

In the capped reconstruction the canonical rows are

    U_j=u_j-B*W_j, V_j=V0_j+B'*W_j/M,
    f_j=h'*U_j+alpha*h*V_j,
    g_j=k'*U_j+beta*k*V_j.                          (R7)

The W_j high lift is determined, not optional. R14-P1's construction first uses the squarefree Bezout identity B'I_B+BJ_B=1, then polynomial division by an operator with nonzero COMPLEX-SCALAR leading pivots. The Toeplitz response pivots k-theta_j are also complex scalars, or zero on a retained resonance. Consequently this construction has not produced an injective last coefficient multiplied by an analogue of q^n. Declaring B to be that analogue would disregard the other summands in (R7), the resonant kernel, and (R6).

## 4. A finite, fully sourced radial control that fails the native decoder

Take alpha=2, beta=3, H=3, R=8, kappa=1 and

    h=z^2+1, k=z^3+(3/2)z,
    F=t^2 h, G=t^3 k.

Then 3h'k-2hk'=-3, so (R3)-(R5) hold EXACTLY with finite support. Also

    k^2-h^3=-(3/4)z^2-1

is squarefree. There is no infinite correction chain in this raw sourced system. Choose, for example, A(t)=t^9, so even a nonzero high-centre coefficient is present.

The native inverse substitution produces

    F=(x-t^9)^2*t^-14+t^2,
    G=(x-t^9)^3*t^-21+(3/2)(x-t^9)*t^-5.

The first contains forbidden positive t-powers and a coefficient x^2*t^-14 of the wrong character for y=t^-3. It is NOT an original polynomial P. Therefore this is a falsifier of 'finite radial support plus sourced contact and squarefree B forces a last-row contradiction', not a Keller counterexample or a complete native terminal record. The angular h,k are the same useful control appearing in P1's R15 eigenfunction packet; no novelty for that angular pair is claimed.

R14-P1's independent automorphism control P=x^d+y, Q=-x, A=t^L, L>R>H supplies the complementary lesson: all d+1 binomial rows can contribute to one forbidden native coefficient and cancel exactly, including at the LAST row. That control fails the positive-contact degree condition and is not used to refute an exclusion restricted to actual positive-contact records.

## 5. What the successful theorem used instead

Note 05 does obtain an injective final-row argument, but only after an ACTUAL affine source restriction forces Q(0,y)=lambda*y+mu. That forces the lowest Q-weight strictly below the source-compatible range, where (T4)/(T5) has no kernel. Its second stage uses a squarefree quadratic discriminant on the original generic P-fibre, and keeps the two terminal pole branches separate.

No result read here proves either the affine restriction (T3), quadratic generic-fibre structure, or an analogous injective range for every mixed-weight prepared H6 record. Nor does a bound on the angular degree of h bound the full original degree in a coordinate: lower radial rows may have larger angular degree and (R6) must be applied to their sum. Thus the scoped theorem cannot be applied merely to h in place of P.

## 6. Exact transfer status

The Rees transport is established in (R1)-(R7); the requested universal nonunit/last-row transfer is NOT established. The first remaining mathematical issue is the behavior of the complete native image under resonant reductions, not whether the unit source was retained. Existing source/endpoint conditions must prove injectivity on a specified quotient or a well-founded simultaneous descent before the fixed-q termination pattern can close the general case. Those conditions have not been proved here, and calling them a new abstract slice lemma would not shrink the terminal problem.
