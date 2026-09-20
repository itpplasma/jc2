# B0: generic ramification, genus, and source-degree obstruction

20 September 2026. **AUTHOR PROOF; independent review required.**

This packet combines the generic contact-degree floor with the independently
reviewed meridian-generation inequality.  It gives a lower bound on the
finite ramification of the actual source curve and then converts it into a
plane-curve degree obstruction.

## 1. Ramification floor

Use one centre in the simultaneous generic open of B0/35, B0/36, and B0/44.
For every nonproper component `D_alpha`, write

    d_alpha=deg G_alpha,
    kappa_alpha=sum_(j over alpha) f_j(e_j-1).

Clean transverse contact gives

    R_fin=sum_alpha kappa_alpha d_alpha.                  (1)

B0/44 gives

    d_alpha >= m'_alpha r(s-1).                           (2)

The reviewed complement-generation theorem gives

    r sum_alpha m'_alpha kappa_alpha >= mu-1.             (3)

All summands are nonnegative.  Substitution of (2) into (1), followed by
(3), proves

    R_fin >= (s-1)(mu-1).                                 (4)

This is strictly stronger than the previous universal conclusion
`R_fin>=1` whenever `s>2` or `mu>2`.

## 2. Genus and ends of the source factors

Let

    T=prod_(i=1)^N T_i

be the squarefree source factorization.  On the smooth projective
normalization of `T_i=0`, write `g_i` for the genus, `f_i` for the degree of
the cusp parameter `z`, and `n_inf,i` for the number of points over
`z=infinity`.  Put

    G=sum_i g_i,       N_inf=sum_i n_inf,i.

Riemann--Hurwitz and absence of affine ramification away from missing points
give

    R_fin=sum_i (2g_i-2+f_i+n_inf,i)
         =2G-2N+mu+N_inf.                                 (5)

Combining (4) and (5) yields the necessary source-topology inequality

    2G+N_inf-2N >= (s-2)mu-(s-1).                         (6)

Thus a nonbirational RNS source must pay for the generic translated cusp by
genus or by branches over cusp infinity; finite ramification cannot remain a
small local defect.

## 3. Ordinary source-degree obstruction

Let `delta_i=deg T_i` and `delta=deg T=sum_i delta_i`.  Each `T_i=0` contains
`f_i` distinct affine `(r,s)` cusps above the generic centre.  Their delta
invariant is

    (r-1)(s-1)/2.

The plane arithmetic-genus formula therefore gives, with
`M=(r-1)(s-1)`,

    2g_i <= (delta_i-1)(delta_i-2)-f_i M.                 (7)

Moreover `n_inf,i<=delta_i`, since the number of normalization branches over
the line at infinity is at most the total intersection multiplicity with
that line.  Hence

    R_fin,i
      =2g_i-2+f_i+n_inf,i
      <=delta_i^2-2delta_i-f_i(M-1).                      (8)

Sum (8), use `sum f_i=mu`, and use
`sum delta_i^2<=delta^2`:

    R_fin <= delta^2-2delta-mu(M-1).                      (9)

Combining (4) and (9) gives the source-degree obstruction

    mu (r(s-1)-1) <= delta^2-2delta+s-1.                  (10)

For the literal RNS cancellation of B0/01,

    delta=k(p+q),

so (10) is an explicit necessary inequality in the native corner data:

    mu (r(s-1)-1)
       <= k^2(p+q)^2-2k(p+q)+s-1.                        (11)

The degenerate coefficient `r(s-1)-1=0` occurs only for `(r,s)=(1,2)`;
there (10) reduces to the tautology `(delta-1)^2>=0`.  In every other
coprime sector it gives an actual upper bound on `mu` for a fixed surviving
RNS corner.

## 4. Scope

Equations (4), (6), and (10) are unconditional necessary conditions at the
current reviewed/author dependency scope.  They do not by themselves exclude
all native corner sizes: the right side of (10) grows quadratically with the
source degree.  A universal closure still needs the RNS boundary valuation
sign isolated in B0/42--43, or a sharper native upper bound on the genus/end
capacity in (6).

