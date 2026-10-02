# Complete q=1 terminal y facet and every finite unit residue

Public job B0/whole-source-completion-sol-20261002/q1-complete-terminal-facet;
consumer B0_NEW_GLOBAL_INPUT. Exact facet theorem candidate; fresh independent
review required. No unit-edge exclusion or inverse is promoted.

## Freeze and quantified source

HEAD `a85f42fba21617d29fa86724766b9cb65f26665a`.
Full staged+unstaged `git diff HEAD --binary` SHA256 at capsule admission:
`3e83d68e0edc8d92cd6553262d02869cc236a2cc880f6895e87c01e9f9c4ce68`.
Final support-input snapshot HEAD:
`71ee03fef92c6170a1cfb046ac8cf2dbf0798586`, tracked diff empty with SHA256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The preceding source-read snapshot had empty tracked diff SHA256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Exact read input SHA256:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md`:
  `6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4`.
- Sibling `sol-source-audit.md`:
  `d8014f429b44ec7b6b3e8d570d5c90f05b775355b357a570ad83dfa5557e3152`.
- `research/jobs/B0/sol-global-descent-20261002/sol-20261002-q1-key-algebra.md`:
  `e533670769ed076c573a493fff9342b4d0c271b11b2d52dd26244ce399009947`.
- Preceding `sol-20261002-general-n-algebra.md`:
  `06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0`.
- Sibling `sol-20261002-q1-key-support.md`, sections 1-3 read:
  `405506d1a2b35358d5ec01e9cf69970e67305bd810ea455d1bd9c2645ed53872`.

Ran public status and the authoritative job command. The actual source
adapter is accepted; the separate all-N key/support candidates remain
subject to their own reviews. The polynomialization and facet arguments
needed here are explicitly reconstructed below. Only this file is written.

Fix ONE actual P,Q in S=C[x,y], J(P,Q)=kappa!=0, with complete rectangles
(rgp,rg),(sgp,sg), p>=2,g>=3,coprime 1<r<s. Put d=rg,e=sg,
M=x^p y, X=1/x,Y=1/y. Use the admitted source y translation only.
The entire top-y rows are A^r and beta A^s, A monic of degree gp.
Use the SAME common root and finite source Phi:

    rho^d=P, rho=M*f^(1/d), f in 1+X*C[X,Y],
    Phi(T)=sum_(j=1-d)^e c_j*T^j,
    delta=Phi(rho)-Q
      =X^(dp-1)*Y^(d-1)*(S0(X)+XYG),
    c=c_(1-d)=b_infinity,
    [y^(1-d)]delta=(c*a-B_edge)/A^r,
    a^g=A, a~x^p, b=B_edge/a, b'=-kappa/(d*a).

The actual polynomial B_edge uses both FULL P and Q via the accepted
finite residue formula; it is not an independently chosen edge control.
At EVERY root alpha of A, multiplicity k_alpha!=g, B_edge has order one.
Set h_A=gcd(g,{k_alpha}), m_A=g/h_A, and A0=A^(1/h_A), monic polynomial.
The chosen branch satisfies a^m_A=A0. Every exponent above 1-d with
nonzero c_j is divisible by m_A; c need not vanish.

## 1. Full stabilizer, not just the minimal edge group

Define Phi_+ by retaining EVERY term j>1-d and put

    H=gcd(d,{j>1-d:c_j!=0}), m_A divides H.

The stabilizer of Phi_+ in mu_d is mu_H. For each nonidentity coset
omega in mu_d/mu_H let j(omega) be its HIGHEST differing exponent.
Define

    S_+=sum_(omega!=1) j(omega), T=S_+-d.

Equivalently S_+ is the characteristic digit maximum through all stages
above 1-d; no resonant coefficient is discarded in this definition.
The telescopic conductor is S_+-d+H>=2H, hence T>=H>0 and H divides T.
For clarity this inequality follows from the same coefficient cutoff:
initial conductor g(rs-r-s+1)>=2g; at each characteristic step the new
value S_previous+j exceeds the previous gcd, its multiple by the drop
index lies above the previous conductor, and the digit maximum gives
the new conductor. This arithmetic uses d,j only, not strict y support.

Let h=gcd(d,{j:c_j!=0}) be the FINAL stabilizer. Then

    c=0: h=H, B_terminal=T;
    c!=0: h=1, B_terminal=H*(T+1)-1.               (1)

The second assertion uses gcd(d,1-d)=1. H can exceed m_A: minimal
edge characters only prove divisibility, not equality of these groups.

## 2. Proved polynomialization and exact weak-y support

With independent target variables U,V and t^d=U, first form the RAW norm

    A_fin(U,V)=product_(omega in mu_d/mu_h)
                      (V-Phi(omega*t)).

This is monic in V and belongs to C[U,U^-1,V] by finite cyclic invariance.
It is NOT yet asserted polynomial. The scalar characteristic keys are
constructed from corresponding truncated norms by expansion in the prior
monic digit basis and deletion of negative U powers in its coefficients.
This immediately produces elements of C[U,V], monic in V; source
evaluation gives actual G_i in C[P,Q].

The necessary coordinate support is proved inductively. Every rho power
is M to that power times 1+X*C[[X,Y]]. For each retained j>=1-d,

    delta/rho^j belongs to
    X^(p*(d+j)-1)*Y^(d+j-1)*C[[X,Y]],

whose X exponent is >=p-1>0 and Y exponent >=0. Thus EVERY scalar
characteristic key has x-strict/y-WEAK support relative to M^nu_i:
G_i=alpha_i M^nu_i*(1+X*formal), so deg_y G_i<=nu_i.
For each negative-P digit term P^-a product G_i^b_i, a>=1, its leading
y exponent is at most sum b_i nu_i-a*d. At an intermediate step this
is <=S_previous-d<nu_new; deleting it preserves the stated support.
This includes a possible characteristic step exactly at 1-d.

For the terminal norm, write its Laurent coefficients in the FULL digit
basis, and delete ONLY their negative U powers. The resulting target
polynomial is Z in C[P,Q], monic of Q degree d/h. Every deleted source
term has y exponent <=S_final-d=B_terminal. Consequently it cannot
change the coefficient of y^(B_terminal+1), EVEN when several root
factors tie at y order 1-d. Raw-Q coefficient truncation was not used.

The source terminal matching product and the deletion estimate also give

    Z=alpha_Z*xy*M^B_terminal*(1+X*formal),
    lower x exponents <p*B_terminal+1,
    all y exponents <=B_terminal+1.                 (2)

Thus finite-root evaluation below concerns polynomial coefficients of
the actual Z, not evaluation of the double formal carrier at finite x.

## 3. COMPLETE highest-y coefficient

Let L_Z(x)=[y^(B_terminal+1)]Z. There is a nonzero scalar gamma with

    c=0:
      L_Z=gamma*B_edge*a^T
         =gamma*B_edge*A0^(T/m_A);

    c!=0:
      L_Z=gamma*a^(H*T)*(B_edge^H-c^H*a^H)
         =gamma*A0^(H*T/m_A)
                    *(B_edge^H-c^H*A0^(H/m_A)).     (3)

Both expressions are PROVED in C[x]. The actual terminal is proved in
C[P,Q] before (3) is interpreted at a finite root.

Proof of (3): outside the mu_H block, every factor first differs above
1-d, with y coefficient a^j times a nonzero constant. If c=0 the
distinct norm has one critical factor, with coefficient B_edge/A^r;
the other factors contribute a^S_+. If c!=0 the norm has ALL H critical
factors, not only the m_A phase block. Their coefficients are

    (B_edge-c*eta*a)/A^r, eta in mu_H.

Their complete product is (B_edge^H-c^H*a^H)/A^(rH). Every nonmatching
higher coset has H copies and contributes a^(H*S_+). This proves (3)
and the y exponents in (1). No factor coefficient is identically zero:
b'= -kappa/(d*a) excludes b constant and excludes b^H=c^H.

The infinity expansion gives B_edge-c*a~kappa*x/[d*(p-1)]. Hence
deg_x L_Z=p*B_terminal+1 exactly, in both cases, recovering the ordinary
corner while retaining the ENTIRE nonmonomial facet.

## 4. Exact gcd/resultant at EVERY finite residue

At EVERY root alpha of A of multiplicity k, put t_alpha=H*k/g in Z.
For c!=0 the two norm summands in (3) have orders H and t_alpha.
Since k!=g, they are unequal: there is NO hidden mixed norm cancellation.
Therefore the exact coefficient multiplicity is

    ell_alpha=t_alpha*T+min(H,t_alpha), c!=0;
    ell_alpha=(k/g)*T+1,              c=0.          (4)

In the second case B_edge has degree one from its infinity expansion;
since it vanishes simply at every A root, A has one distinct root and
k=gp, so ell_alpha=p*T+1. The rational-looking exponents in (4) are
integers because m_A divides H and T.

With monic gcd normalization the full exact answer is

    gcd(A^r,L_Z)=product_(alpha:A(alpha)=0)
                      (x-alpha)^min(r*k_alpha,ell_alpha),
    Res_x(A^r,L_Z)=0.                            (5)

Thus EVERY A root survives simultaneous top-row vanishing; none of its
finite nonzero roots can be excluded by this facet test. Roots outside A
cannot simultaneously vanish in the complete top row of P. The shared
top row of Q is beta A^s, so it vanishes at exactly the SAME candidates.
All root phases and the full tied characteristic block were retained.

The remaining roots of L_Z must also be retained for the unit-edge
selector; they are NOT ruled out by failure of simultaneous P-row
vanishing. For c!=0 the complete factorization is

    B_edge^H-c^H*a^H
      =product_(xi^(H/m_A)=1)
               (B_edge^m_A-xi*c^m_A*A0).           (7)

At every root alpha AWAY from A, all these blocks are units except
exactly one. Its root is simple: write the norm as a^H*(b^H-c^H) and
use b'=-kappa/(d*a), b!=0 at its zero. Distinct blocks cannot overlap
away from A. These are full mixed P,Q critical-coefficient cancellations,
not roots of a single retained edge primitive.

## 5. Full mixed-row residual, specified without a cutoff

For EVERY alpha!=0 among the complete roots of A*L_Z, set u=x-alpha,t=1/y
and form
the actual finite polynomials

    P_hat=t^d P(alpha+u,t^-1), Q_hat=t^e Q(alpha+u,t^-1).

Also retain Z_hat=t^(B_terminal+1) Z(alpha+u,t^-1), the actual target
polynomial substitution, not an independent output. At A roots the
full P,Q first rows can both mix. At the simple norm roots away from A,
P,Q top rows are units, but Z_hat's entire first row has a simple u zero;
this is precisely the extra terminal cancellation missed by using (5)
alone. Every lower row of Z_hat is also retained.

They retain EVERY row of BOTH original outputs. Their source determinant
is exactly

    t*J_(u,t)(P_hat,Q_hat)-e*Q_hat*partial_u P_hat
      +d*P_hat*partial_u Q_hat=-kappa*t^(d+e-1). (6)

For a candidate unit-x/pole-y place let v(u)=m>0,v(t)=n>0. Put
L_P=min(i*m+j*n) over the full monomial support of P_hat, and similarly
L_Q. Its exact first cancellation polynomials are

    I_P(z)=sum_(i*m+j*n=L_P) [u^i t^j]P_hat*z^i,
    I_Q(z)=sum_(i*m+j*n=L_Q) [u^i t^j]Q_hat*z^i.

Whenever BOTH P,Q first leading terms must cancel, simultaneous FIRST
leading cancellation requires a common root in C*;
equivalently gcd(I_P,I_Q) is nonunit in C[z,z^-1]. The saturated
resultant, after removing powers of z from each polynomial, gives the
same test. A surviving common root requires subsequent exact Puiseux
refinement; the first resultant alone does not certify a branch.
Apply the same full-weight initial construction to Z_hat for terminal
mixed ties. At outside-A norm roots no P,Q leading cancellation is
required, so the first P,Q gcd is not an exclusion test there.
This formulation includes EVERY positive rational m/n, every finite
nonzero alpha, and every mixed tie from the full polynomials. It is not
a degree cutoff, selected strip, or single-edge surrogate. Equation (6)
is retained throughout any refinement, not replaced by two independent
row conditions.

The exact gain is (1)-(5), polynomiality before finite evaluation, and
the precise full-row cancellation carrier (6). The first unsupported
bridge would replace L_Z by its ordinary corner monomial and exclude
the common roots in (5) or the phase blocks (7), or declare the full mixed-row tests empty
without a source theorem. No such emptiness or branch exclusion is
proved here. New y-pole/x-UNIT places at EVERY nonzero root of A*L_Z
remain in the complete boundary obligation, together with x-zero places;
the q>=2 strict-y consumer does not transfer. No genus assumption,
finite search, source inverse, or legal descent is asserted.
