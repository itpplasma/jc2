# Independent whole-pencil rational control reconstruction

Exact non-Keller scope control supplied by pencil lead and independently reconstructed here. It retains constant Jacobian and full all-direction pencil mate coherence but deletes the source divisor x=0. No JC2 source exclusion follows.

On U=Spec C[x,x^-1,y], define

    q=y/(2x)-1/(2x^3), P=x^2-alpha,
    A=P+q^3, B=q.

The inverse carrier coordinate substitution is y=2xq+x^-2; thus U=Spec C[x,x^-1,q]. Direct differentiation gives J(P,q)=J(A,B)=1 in the ORIGINAL x,y coordinates. Direct expansion gives the coherent area primitive

    A dq-xdy=d[-xy/2-3/(2x)-alpha*q+q^4/4].

For every (a,b) nonzero, the pencil function L=aA+bB has a rational regular mate on U: M=q/a when a!=0, or M=-A/b when a=0. In both cases J(L,M)=1. The same-source convention gives dM=-dx/L_y on smooth fibre charts, extended across charts. These mates are restrictions of one target SL2 linear transformation at each pencil direction, not separately fabricated unrelated controls.

For a!=0 the fibre L=c is

    x^2+q^3+(b/a)q=c/a+alpha, x!=0.

When the cubic on the right of x^2=constant-q^3-(b/a)q has distinct roots, its projective smooth completion is a degree-two cover of the q-line branched at those three roots and infinity. Riemann-Hurwitz gives genus one. Exactly three affine x=0 points and the unique infinity point are omitted. For a=0 the fibre q=c/b is C*, hence genus zero. Positive genus therefore occurs on an open set of mixed directions and levels despite complete pencil mate coherence and global source area exactness.

First missing actual-source hypothesis: A,B have poles at x=0 in original C[x,y]; the carrier is U rather than all A2. The constant-J identity remains true on U, so this control isolates polynomial extension across the omitted SOURCE divisor, more sharply than a nonconstant-J family. It does not show a polynomial Keller pair with genus-one fibres. No universal B0 marked allocation follows.

Base d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa; full tracked HEAD patch fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825. Producer frozen artifact hash pending: this reconstruction is author/reviewer evidence only, not a promoted frozen-candidate review until that exact input is recorded.

## Full lifted affine Lie algebra

In carrier coordinates x,q the commuting lifted target partial derivatives are

    delta_A=(1/(2x))*partial_x,
    delta_B=partial_q-(3q^2/(2x))*partial_x.

Their commutator is zero by direct coefficient differentiation. Thus all polynomial target vector fields, including all affine Lie algebra generators and every centred weighted Euler field, lift regularly to U with brackets preserved. Nevertheless delta_A^n(x) is a nonzero constant times x^(1-2n) for every n>=1. The translation lift is neither locally nilpotent nor complete: its integral curve satisfies x(s)^2=x(0)^2+s and reaches the removed divisor. This identifies the same missing whole-source polynomial extension row for completeness arguments. It does not refute an actual polynomial-source integration theorem.
