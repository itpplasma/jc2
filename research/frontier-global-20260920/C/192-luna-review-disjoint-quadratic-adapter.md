# Independent audit: disjoint quadratic-parameter nodal pairs

VERDICT: PASS (scoped to the stated geometric adapter)

REVIEWED SCOPE:

- Frozen packet
  /home/ert/proj/jc2-scratch.WuqWEE/codex-disjoint-quadratic-nodal-pairs.md,
  SHA-256
  9488e94a7890527b14ddf86cb1bb729a46472d851d3ea46322df8af84f3f842b.
- I audited the complete claimed adapter: birational normal forms,
  nodality/squarefreeness, disjointness-to-pencil divisibility and degree
  equality, the Pell identity and ODE/Chebyshev conclusion, and transport of
  a Keller map and its exact nonproper set.
- Suzuki, the downstream Chebyshev source obstruction, and any exclusion
  theorem consuming this adapter are out of scope.

FIRST BAD BRIDGE: none under the packet's hypotheses.

EVIDENCE:

1. Completing the square in each quadratic parameter is legitimate over C:
   an affine reparametrization makes \(p_i(t)=t^2+a_i\), without changing
   the common target x-coordinate or the odd degree \(r_i\) of q_i.  Even/odd
   decomposition gives

       q_i(t)=A_i(t^2+a_i)+t B_i(t^2+a_i),

   with \(\deg A_i\le (r_i-1)/2\) and
   \(\deg B_i=(r_i-1)/2\).  Since \(r_i\) is odd, \(B_i\ne0\), and on the
   generic locus \(t=(y-A_i(x))/B_i(x)\).  Thus the parametrization is
   birational and its kernel equation is

       F_i=(y-A_i(x))^2-(x-a_i)B_i(x)^2.

   The right side is not a square in C(x), because x-a_i has odd valuation
   at x=a_i, so this monic quadratic in y is irreducible.  Its total degree
   is \(r_i\): the product term has degree \(1+2\deg B_i=r_i\), while
   \(A_i^2\) has degree at most \(r_i-1\).

2. The finite nodality test is exact.  After \(Y=y-A_i(x)\), the equation is
   \(Y^2=(x-a_i)B_i(x)^2\).  At x=a_i, a root of B_i of multiplicity m gives
   \(Y^2=(x-a_i)^{2m+1}\) times a unit, a singular unibranch point; hence
   ordinary nodality forces \(B_i(a_i)\ne0\).  At a root
   \(\alpha\ne a_i\) of multiplicity m, the local unit has a square root and
   the two branches have intersection multiplicity m.  They form an
   ordinary node exactly when m=1.  There are no other singular points,
   since a singular point must have Y=0 and either x=a_i or B_i(x)=0.
   Thus the hypotheses are equivalent to \(B_i(a_i)\ne0\) and B_i
   squarefree, giving exactly \(\deg B_i\) nodes.

3. Disjointness really yields a common pencil, not merely equal degrees.
   The polynomial \(F_2(p_1(t),q_1(t))\) has no complex zero, hence is a
   nonzero constant \(c_1\).  The parametrization kernel is (F_1), so
   \(F_1\mid(F_2-c_1)\).  Interchanging the curves gives
   \(F_2\mid(F_1-c_2)\).  Total degree is additive for nonzero products;
   the two divisibilities force \(\deg F_1=\deg F_2\) and constant
   quotients.  The monic \(y^2\)-coefficients make the quotient 1, so

       F_2=F_1+\lambda,\qquad \lambda\ne0,\qquad r_1=r_2=:r.

   The nonzero constant follows from distinct supports.  Comparing y
   coefficients gives \(A_1=A_2\), so one common shear gives

       Y^2=g(x),\qquad Y^2=g(x)+\lambda,
       g=(x-a)B^2=(x-b)C^2-\lambda.

   Here B,C are squarefree of degree \(\nu=(r-1)/2\), \(B(a)C(b)\ne0\),
   and \(a\ne b\): otherwise evaluating the second identity at the common
   point would force \(\lambda=0\).  A common root of B and C likewise
   forces \(\lambda=0\), so their \(2\nu\) roots are distinct.

4. The derivative and Pell steps are sound.  Every root of B or C is a
   root of \(g'\), and there are \(2\nu=r-1=\deg g'\) distinct such roots.
   Therefore \(g'=\kappa BC\) with \(\kappa\ne0\).  For
   \(G=1+2g/\lambda\),

       G^2-1=(4/\lambda^2)(x-a)(x-b)B^2C^2,
       G'=(2\kappa/\lambda)BC.

   The leading coefficients of g and g+\lambda agree; hence the leading
   coefficients of B and C differ by a sign after squaring, and comparison
   in these identities gives \(\kappa^2=r^2\).  Thus

       r^2(G^2-1)=(x-a)(x-b)(G')^2.

   Since G is nonconstant, cancellation of \(2G'\) in C[x] after
   differentiation is valid and gives

       (x-a)(x-b)G''+(x-(a+b)/2)G'-r^2G=0.

5. With \(X=(2x-a-b)/(b-a)\), the equation is

       (X^2-1)G_{XX}+XG_X-r^2G=0.

   For a polynomial of degree k the highest-term coefficient is multiplied
   by \(k^2-r^2\).  Hence no nonzero solution has degree below r, and the
   difference of two degree-r solutions with matched leading coefficient
   vanishes.  The standard Chebyshev polynomial \(T_r\) is a degree-r
   solution, so the degree-r polynomial G is \(\gamma T_r(X)\).  At x=b,
   \(G=-1\) and \(X=1\), hence \(\gamma=-1\).  Since r is odd, replacing
   X by -X changes \(-T_r(X)\) to \(T_r(X)\).  This also verifies why the
   common degree remains odd in the final normal form.

6. The final coordinate change is a genuine polynomial automorphism:
   the common shear, affine \(x\)-change, and \(W=\sqrt{2/\lambda}\,Y\)
   all have polynomial inverses and nonzero constant Jacobian.  Equation

       W^2-T_r(X)=(2/\lambda)(Y^2-g(x))-1

   sends the two members \(Y^2=g\) and \(Y^2=g+\lambda\) to the values
   \(-1\) and \(+1\).  Postcomposition of a Keller map by this automorphism
   preserves a nonzero constant Jacobian and generic degree.  If \(N_F\)
   denotes the nonproper-value set, compactness and the polynomial inverse
   give \(N_{\Phi\circ F}=\Phi(N_F)\) exactly, so completeness of the
   two-component divisor is preserved.  No source exclusion is inferred
   unless that completeness hypothesis is separately supplied.

REPLACEMENT ARGUMENT: none required.  The packet's compressed leading-term
step should be read as \(\kappa^2=r^2\), which follows because the leading
coefficients of g and g+\lambda agree; this is an explicit justification,
not an extra hypothesis.

CONDITIONAL SUFFIX THAT SURVIVES:

Any independently proved all-degree obstruction for the complete pair
\(W^2-T_r(X)=\pm1\) transports to this class.  The adapter does not cover
additional nonproper components, affine intersections, nonordinary finite
singularities, or pairs lacking one common degree-two parameter coordinate.

UNNECESSARY DEPENDENCIES:

The cited external common-pencil/Suzuki manuscript is not needed.  All
steps above use only elementary polynomial divisibility, local factorization,
and the Chebyshev differential equation.

NON-CLAIMS:

This report does not audit or establish the downstream Chebyshev source
obstruction, Suzuki saturation, or existence/nonexistence of a Keller map.
It also does not classify arbitrary nodal polynomial curves without the
common quadratic parameter hypothesis.

REOPENING CONDITION:

Reopen if the parametrizations are not polynomial/birational under the
stated degree hypotheses, if the two curves are not genuinely disjoint in
the affine plane, or if the target divisor is not the complete nonproper
set of the map to which the adapter is applied.

No canonical repository or Git state was edited.
