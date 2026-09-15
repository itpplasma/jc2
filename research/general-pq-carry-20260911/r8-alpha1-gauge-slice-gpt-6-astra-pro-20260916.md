# R8-8 lemma 2: the exact target gauge and the corrected CI question

AUTHOR PROOF, awaiting independent review. Work over a characteristic-zero field with an admissible R4 label, m<n, P,Q>0, R=P+bQ, and fixed nonzero epsilon. Fix EVERY face coefficient, including its zeros, to an actual profile pair F0,G0 satisfying J(F0,G0)=chi*r^(b-2), chi!=0. Use precisely the unmarked coefficient envelope (8.1) of r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.md. Extra literal-descent marks are not assumed gauge invariant and are not covered unless transported explicitly. The statements below apply to every label, every profile root, and every intermediate zero stratum. They do NOT prove alpha=1 completion emptiness.

## 1. Definitions and the full, finite coefficient system

For d=m,n define

    S_d = {(d,bd)} union
          {(i,h): 0<=i<d, 0<=h<=bd-1, Ri-Qh<=Pd}.

The coefficient at (d,bd) is epsilon^d; all coefficients with Ri-Qh=Pd are the prescribed face coefficients. Every remaining coefficient is an independent variable, including its zero value. Denote the resulting polynomials by F,G and their coefficients by f_ih,g_jk. Absent coefficients mean zero.

For all u,w>=0 the exact Jacobian row is

    E_uw = sum_{i+j=u+1, h+k=w+1}(i*k-h*j)*f_ih*g_jk
           -chi*[r^u v^w](r+sigma*v+tau)^(b-2).           (1)

The finite bound 0<=u<=m+n-1, 0<=w<=b(m+n)-1 suffices; identically zero rows may be dropped, not nonzero source rows. Explicitly the source coefficient is

    (b-2)!/(u!w!(b-2-u-w)!)*sigma^w*tau^(b-2-u-w)

when u+w<=b-2 and zero otherwise. The physical alpha=1 system has sigma=tau=1 and chi=-kappa. This is a complete bilinear coefficient presentation, not a finite-row approximation.

Let N be the number of free coefficients after all tied coefficients are fixed, and put q=floor((n-1)/m).

## 2. Gauge-preservation theorem

For any A in the base field and H(T)=sum_{j=0}^q h_j*T^j, the changes

    F -> F+A,       G -> G+H(F)

preserve the entire envelope, every tied coefficient, and every Jacobian row. They may be applied successively, with the second polynomial evaluated at the translated F.

Proof. A has weight zero, strictly below Pm, and is an allowed constant coefficient. Every monomial of F has r-degree at most m, v-degree at most bm and rho-weight Ri-Qh at most Pm. Therefore F^j has r-degree at most jm<n, v-degree at most bjm<bn and rho-weight at most Pjm<Pn. Thus every monomial of H(F) is inside S_n strictly below the face, including the required upper transverse bound bn-1. The bracket identity follows directly from differentiation:

    J(F+A,G+H(F+A)) = J(F,G).

No profile coefficient was divided out. The leading scalar epsilon is the only nonzero coefficient used below.

## 3. Global polynomial slice, not just tangent directions

Impose the q+2 normalizations

    [r^0 v^0]F=0,
    [r^(jm) v^(bjm)]G=0,             0<=j<=q.             (2)

Every coefficient pair has a unique normalized representative under the target gauges. First subtract the constant of F. Next eliminate the displayed G coefficients in descending j. The coefficient at r^(jm)v^(bjm) in F^j is epsilon^(mj); a lower power F^k, k<j, has r-degree km<jm and cannot alter this pivot. Hence descending elimination exists and is unique. Each step is polynomial in the coefficients with denominators only powers of the fixed scalar epsilon. The inverse reconstruction is F=F_slice+A and G=G_slice+H(F_slice). This proves an isomorphism of affine coefficient spaces

    X_raw = X_slice x A^(q+2).                            (3)

This is a slice-coordinate product; it need not be called a direct-product decomposition of the noncommutative gauge group. Since all E_uw are gauge invariant, the same product holds scheme-theoretically for the zero scheme of ANY selection of the Jacobian rows, with arbitrary fixed or variable sigma,tau. In coordinates the row ideal is the extension of the slice row ideal.

## 4. Homogeneity, Hilbert factor, and an obstruction to the raw CI proposal

Assign positive weights to the free coefficients:

    wt(f_ih)=Pm-Ri+Qh,  wt(g_jk)=Pn-Rj+Qk,
    wt(sigma)=R+Q,      wt(tau)=R.                         (4)

The arithmetic label identities imply

    P(m+n)-(R-Q)=R(b-2).

Consequently E_uw is weighted homogeneous of degree R(b-2)-Ru+Qw. Rows of negative degree vanish identically. Each source monomial has exactly the same degree, so this assertion includes every lower source row. The physical fiber sigma=tau=1 is a specialization, not a positively graded algebra in these coefficient variables.

The slice construction is homogeneous. The gauge weights are

    Pm, Pn, P(n-m), ..., P(n-qm),                         (5)

all positive. For any subset of rows, if B_raw and B_slice are the corresponding homogeneous coordinate rings, then

    Hilb(B_raw;t) = Hilb(B_slice;t) /
      ((1-t^(Pm))*product_{j=0}^q(1-t^(P(n-jm)))).        (6)

Proof. At every descending elimination step the pivot and the appropriate power of F have compatible coefficient weights. Alternatively the weight of [r^(jm)v^(bjm)]G is P(n-jm), and every product contributing to its transformation has that same weight. Apply the polynomial product (3).

There is a concrete positive-dimensional zero family, not merely an equation-count warning: set sigma=tau=0 and take

    F=F0+A,   G=G0+H(F0).                                (7)

These pairs satisfy ALL rows, preserve all ties, and have q+2 independent parameters. The face pair is already on the slice: its F constant is zero and its positive-rho-weight G face has none of the lower-weight pivots (2).

It follows that the full raw homogeneous ideal is never maximal-ideal-primary or finite-colength. In the N-variable coefficient ring at sigma=tau=0, no N Jacobian rows can be a regular sequence: the zero family (7) survives every selection. Even in the (N+2)-variable source-homogenized ring, no N Jacobian rows can be a regular sequence, since q>=1 and their zero set has dimension at least q+2>=3, whereas such a homogeneous regular sequence would give dimension two. This is an obstruction to the literal raw CI formulation, NOT to a gauge-fixed CI formulation and NOT a nonempty physical completion.

For both K=3 types proved in the companion label note, q=2 for every admissible Q. There are therefore FOUR mandatory gauge factors. For the smallest instances their weights are

    b=4,Q=2,P=1,m=7,n=18: 7,18,11,4;
    b=8,Q=1,P=5,m=5,n=13: 25,65,40,15.

These are exact all-Q formulas specialized for illustration, not experimental dimension estimates.

## 5. The corrected downstream problem

Use (1) together with (2), including every prescribed tied zero, then sigma=tau=1. The number of coefficient variables is N-q-2. For a homogeneous CI/MR approach retain sigma,tau instead and distinguish the source-zero fiber from the physical fiber. A finite-colength statement in coefficient variables alone cannot be imported from B16 merely by counting the original rows. No identification of this slice ideal with any C_d is proved here.

If literal-descent marks are supplied, either prove their gauge invariance or pull them back through the explicit reconstruction F=F_slice+A, G=G_slice+H(F_slice), keeping A and h_j as variables in the marked equations. Dropping such variables from noninvariant marks would change the problem.

## Controls and proof boundary

The face pairs themselves and their gauges (7) are exact hostile controls against raw primaryness. Jacobian-zero compositions are not confused with chi!=0 profiles. Target-shear automorphisms P=x+y^n, Q=y+P^k explain why a shear must not be mistaken for an obstruction. Nothing uses a finite-row sufficiency assertion, Newton support alone, a real-ray restriction, a nonzero middle coefficient, or division by a discriminant that would lose a leading root. No rational Groebner basis was run. See the companion checker for derivative-based tests, two concrete K=3 supports and the indexed source system.
