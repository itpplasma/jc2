# Polynomial weighted-Wronskian obstruction

17 September 2026. AUTHOR-PROOF, independent review pending. Terminal JC2 remains OPEN. All coordinates and fibres below are in the original polynomial plane. No novelty claim is made.

## Theorem W

Let P,Q in C[x,y], J(P,Q)=kappa!=0, and let r,s>1 be coprime integers. Suppose deg_x P>=2 and deg_x Q>=2. Then

    C=s Q P_x-r P Q_x

cannot belong to C[y]. In particular C cannot vanish.

### 1. The zero case

If C=0, unique factorization in C(y)[x] gives P=a H^r and Q=b H^s for a,b in C(y)* and a nonconstant H in C(y)[x]. Indeed the logarithmic derivative of P^s/Q^r is zero, and coprimality gives the displayed factor multiplicities. Direct differentiation gives

    J(P,Q)=(r a b'-s a' b) H^(r+s-1) H_x.

It is zero or has positive x-degree, not kappa.

### 2. Every zero of c(y) is a polynomial-fibre zero, with a positive residue label

Now suppose C=c(y)!=0. Fix a root a of c and specialize p(x)=P(x,a), q(x)=Q(x,a). The line map x -> (p(x),q(x)) is immersive: p',q' cannot vanish simultaneously, because the original Jacobian is nonzero everywhere.

The identity s q p'-r p q'=0 implies that p and q cannot both be nonzero polynomials. If both were nonzero, they would be constant multiples of h^r,h^s. A nonconstant h has a zero in C, violating immersion since r,s>1; a constant h makes both derivatives zero. Consequently exactly one of p,q is identically zero.

If p=0, write P=(y-a)P1. On the line,

    -P1(x,a) Q_x(x,a)=kappa.

Both factors are nonzero constants in C[x]. Hence P1_x(x,a)=0, and expansion of C at y=a gives

    c'(a)=r kappa.

If q=0, the same calculation gives c'(a)=s kappa. Both cannot vanish identically on the line. Thus every root of c is simple, and its derivative is one of the two displayed nonzero constants. This argument explicitly includes all zero-specialization strata.

If deg c>=2, the partial-fraction expansion of 1/c at infinity gives

    0=sum_(c(a)=0) 1/c'(a)
      =(number of P-zero lines)/(r kappa)
       +(number of Q-zero lines)/(s kappa),

which is impossible: after multiplying by kappa it is a nonempty sum of positive rational numbers. Therefore deg c<=1. This is an algebraic residue identity; no real ordering of complex coefficients is assumed.

### 3. The remaining constant/linear cases contradict leading coefficients

Put D=s Q P_y-r P Q_y. Direct differentiation and elimination give

    C_y-D_x=(r+s)kappa,
    c P_y-D P_x=r kappa P,
    c Q_y-D Q_x=s kappa Q.

Hence D=[c'-(r+s)kappa]x+d(y). If M=deg_x P and p_M(y)!=0 is its leading coefficient, and similarly N=deg_x Q with q_N(y)!=0, then

    c p_M'=[M(c'-(r+s)kappa)+r kappa]p_M,
    c q_N'=[N(c'-(r+s)kappa)+s kappa]q_N.       (W1)

If c is a nonzero constant, the first equation is p_M'=lambda p_M with lambda!=0, impossible for a nonzero polynomial.

If c=r kappa(y-a), compare degrees in the second equation:

    r deg(q_N)=s(1-N)<0,

impossible since N>=2. If c=s kappa(y-a), the first equation similarly gives s deg(p_M)=r(1-M)<0. These exhaust all cases. QED.

## Corollary G: strict power-difference gap in each original variable

Suppose deg_x P=ru, deg_x Q=su with u>=1, r,s>1 coprime, and J(P,Q)!=0 constant. Let

    Delta=Q^r-P^s.

Then

    deg_x Delta >= (rs-r-s)u+2.                    (Gx)

Indeed the exact identity

    Q^(r-1) C=s P_x Delta-P Delta_x                (G0)

shows that deg_x Delta <= (rs-r-s)u+1 would force C in C[y], contrary to Theorem W (including C=0). The zero Delta case is also excluded by its zero-case proof. Exchange x and y to get the corresponding inequality in y. For RNS, first normalize Q by beta; then

    deg_x[(Q/beta)^r-P^s] >= (rs-r-s)u+2,
    deg_y[(Q/beta)^r-P^s] >= (rs-r-s)v+2.          (Gxy)

These are necessary conditions, not a proof that RNS is empty. The literal rectangle alone does not provide the opposite upper bounds.

## Falsification and computation contract

Hypothesis being checked: the identities and the polynomial-fibre/residue mechanism above are correct; the minimal remainder cap forces an obstruction only in the polynomial plane.
Expected result: symbolic curl/elimination/power-difference identities hold; known automorphisms evade at least one degree hypothesis; rational RNS controls can have C in C[y], displaying why polynomiality is essential. A failed identity or a polynomial Keller control satisfying all hypotheses defeats the theorem. A rational example does not.

Before larger checks, the following controls are fixed:

* Affine/triangular maps P=x+y^d,Q=y and P=x,Q=y+x^d. The second has C=s y when r=1,s=d; r>1 is essential.
* Composed automorphisms P=x+y^d,Q=y+P^k. No assertion that C is small is allowed without checking it.
* For arbitrary unequal u,v>0 and r,s>1,

      H=x^u y^v,
      P=H^r,
      Q=H^s+[kappa/(r(u-v))] x^(1-ru)y^(1-rv).

  Exact J(P,Q)=kappa and C=kappa[((r+s)u-1)/(u-v)]y. Q is not polynomial. At c=0 it has poles, so the positive residue labels in section 2 do not apply. This is a rational control, never a JC2 counterexample.
* Hostile multi-row polynomial common-power control:

      Z=x^2 y^3+x+y+1,
      P=Z^2, Q=Z^3+Z.

  It satisfies the literal (u,v;r,s)=(2,3;2,3) rectangles and all nonconstant Jacobian rows, but J=0. Delta=2Z^4+Z^2 greatly exceeds the minimal remainder cap. Therefore vanishing nonconstant rows or rectangular support alone must not be used to impose that cap. Even shifting P by 2/3 leaves Delta_new=-(1/3)P-8/27, whose bidegree (4,6) still exceeds the forbidden cap (3,4). Nonzero-Jacobian information must do additional work.

## Exact remaining arrow

To use Gxy terminally one must force a legal normalization with a power-difference cap at or below the forbidden threshold, or replace the cap by a theorem controlling the surviving lower resonance channels. This has NOT been proved. In particular the mixed bracket J(U,V) and the centralizer parameters have not been discarded.

The next composition tested is the actual original-fibre last-row equation for a sparse but arbitrary-rank sector, not a rerun of cubic coefficient elimination. A checker and executed results will be committed separately; no full repository gate or independent review is claimed here.
