# The actual-source origin coefficients form a strict Stieltjes moment sequence

Status: AUTHOR PROOF; independent review pending. This is an all-index theorem proved below, not a finite-pattern extrapolation. Its B16 use is limited to the exact q-free origin window. The companion oracle is `check_one_drop.py` (to be checkpointed with the coefficient theorem).

## 1. Source recurrence and its exact window

In the m0=0 actual source write k=ord_0 q>=2. Let E0 denote the full source residual with q set to zero but the SAME A,b,c retained. Expansion gives

    E-E0=(-3A+3by/2)q^2+3q^4/8.

Since A=by+O(y^2) and b!=0, this difference has exact order 2k+1. Thus the rows through degree 2k are the source-free rows, with no assumption on any other coefficient of q.

Put x=(c/b)y, A=by F(x), F(0)=F_x(0)=1. Then

    E0=2b^2 y^2*(F^2-2xFF_x-F+x).

Comparing coefficients gives positive rational numbers

    f_1=1,
    f_n=(n-1)/(2n-1)*sum_(i=1)^(n-1) f_i f_(n-i)  (n>=2),

and F(x)=1+sum_(n>=1)(-1)^(n-1)f_n x^n in the source-free window. In the ACTUAL source c=-3b, therefore

    [y^j]A=-3^(j-1) f_(j-1) b, 2<=j<=2k-1.             (1)

This repeats the needed R9-07 origin recurrence by direct derivation. Extending (1) to j=2k while ignoring q is false.

## 2. A positive-operator closure lemma, with proof

Call a series m(t)=sum a_n t^n a bounded positive-operator moment series if

    a_n=<v,T^n v>

for a bounded positive self-adjoint operator T on a Hilbert space and a vector v of norm one. For this paragraph only, t is a formal variable; all resolvents may also be read near t=0.

If m is such a series, then

    g(t)=1/(1-t*m(t))                                    (2)

is another such series.

Proof. On C direct-sum H set

    B(alpha,h)=alpha*v+sqrt(T)*h,
    S=B*B=[[1, <sqrt(T)v, .>], [sqrt(T)v, T]].

S is bounded, positive and self-adjoint. The (0,0) Schur complement of I-tS gives

    <e0,(I-tS)^(-1)e0>
       =1/[1-t-t^2 <sqrt(T)v,(I-tT)^(-1)sqrt(T)v>]
       =1/[1-t <v,(I-tT)^(-1)v>].

The last equality uses (I-tT)^(-1)=I+t*T*(I-tT)^(-1) and ||v||=1. This is (2), proving the claim. No assumption about roots of a B16 polynomial is involved.

Furthermore

    Phi(m)(t)=integral_(s=0)^1 g(t*s^2) ds               (3)

is again such a series. Indeed take the positive bounded operator M_(s^2) tensor S on L^2([0,1]) tensor (C direct-sum H) and unit vector 1 tensor e0. Its nth moment is g_n/(2n+1), exactly the nth coefficient of (3).

For any positive-operator moment sequence a_n, Cauchy-Schwarz gives

    a_n^2 <= a_(n-1)*a_(n+1), n>=1.                     (4)

Apply it to T^((n-1)/2)v and T^((n+1)/2)v. The positive square root is sufficient to interpret the half-integer powers. This proves the required log-convexity directly; no spectral-classification result is quoted.

## 3. Construct the source sequence by coefficientwise positive iteration

Let f(t)=sum_(n>=1) f_n t^n. Its recurrence is equivalent to

    2t(1-f)f_t=f(1-f)+t,

or 2t f_t=f+t/(1-f). Coefficient comparison/integration gives

    f(t)=t*integral_0^1 1/[1-f(t*s^2)] ds.

Thus m(t)=f(t)/t is a fixed point of Phi in (3), with m(0)=1.

Start with m_0(t)=1, represented by T=0,v=1, and set m_(r+1)=Phi(m_r). Every iterate is a positive-operator moment series by Section 2. If two inputs agree modulo t^N, their outputs agree modulo t^(N+1): the input difference is multiplied by t inside (2), while inversion of constant-unit series and the coefficientwise integral preserve this order. Consequently every coefficient stabilizes after finitely many iterations, and the unique formal fixed point is m=f/t.

For each fixed Hankel quadratic form, choose an iterate at which all its finitely many coefficients have stabilized. Its positivity therefore passes exactly to the fixed sequence. In particular the source sequence (f_1,f_2,...) is a Stieltjes moment sequence in the positive Hankel-form sense, and inequality (4) holds at every index. This is a proof for ALL indices, not a limit of numerical tests.

## 4. Strict quantitative log-convexity

Let a_n=f_(n+1) and let g=1/(1-t*m). The same coefficient-stabilization argument makes g a Stieltjes moment sequence. The fixed-point relation says g_n=(2n+1)a_n. Apply (4) to g:

    (2n+1)^2 a_n^2 <= (2n-1)(2n+3) a_(n-1)a_(n+1).

All source f_n are strictly positive by their original convolution recurrence. Therefore, for EVERY N>=2,

    f_N^2 <= [(2N-3)(2N+1)/(2N-1)^2] f_(N-1)f_(N+1)
            < f_(N-1)f_(N+1).                            (5)

Equivalently,

    f_(N-1)f_(N+1)/f_N^2 >= (2N-1)^2/[(2N-3)(2N+1)] >1.

The strict gap is furnished by the explicit s^2 integral; it is not inferred from strictness in a Cauchy-Schwarz equality case.

## Scope

This gives a uniform, explicitly positive determinant for any three consecutive coefficients of A lying inside (1). It does NOT say that all coefficients of A have this property, nor that q, A, U, or their roots are real. In particular when k=2 the source-free window ends at [y^3]A and a longer Hankel block cannot be used. The next note uses (5) only where its exact window overlaps five fully source-independent high rows.
