# Plane fibers, the fixed carrier, and every resolved boundary valuation

8 September 2026. PROVED HERE with the explicitly cited standard inputs; author/self-audit only. No terminal JC2 proof or historical priority claim. The generic-fiber statements below apply to EVERY original plane Keller map after choosing a proved nonempty open set of lines, not by imposing genericity on the map.

Use proof.md and finite-boundary-carrier.md. Let C_F=(A^vee/A) direct-sum A/I_Z be the fixed finite entire-boundary module.

## 1. Irreducibility of a generic linear-combination fiber

Let H=alpha P+beta Q with (alpha,beta)!=0, and choose a linearly independent combination T=gamma P+delta Q. Their Jacobian is a nonzero constant. The gradient of H never vanishes.

H is not a composite h(G) with deg h>1. Otherwise h' has a complex root a, and the nonconstant polynomial G takes that value: G-a is a nonunit of C[x,y], so has a zero. At that zero dH=h'(G)dG vanishes, a contradiction.

The noncomposite/generic-geometric-irreducibility theorem of Arzhantsev-Petravchuk, math/0608157v2, Theorem 1, therefore makes H-t irreducible for all but finitely many t. Such a fiber C is a smooth connected affine curve. The result is invoked only with characteristic zero and the noncompositeness just proved; it is not an assumption that every special fiber is irreducible.

Shrink the set of t further as necessary using the finite-etale open of proof.md. Then T:C to A^1 is generically of degree mu. Indeed a generic point of the target line H=t lies in that finite-etale open, so has exactly mu original source preimages. The derivative of T on C never vanishes by the Keller condition.

## 2. Riemann-Hurwitz with ALL punctures

Let Cbar be the smooth projective completion of C, of genus g. The nonconstant function T extends to a finite morphism Cbar to P^1 of degree mu. Let B=Cbar minus C be the finite puncture set, partitioned into B_infinity over infinity and B_finite over finite T-values. Write e_b for the full ramification degree at each puncture.

There is no ramification at a point of C. In characteristic zero the Riemann-Hurwitz formula (Stacks 0C1B) is therefore

    2g-2=-2mu+sum_(b in B)(e_b-1),
    sum_(b in B_infinity) e_b=mu.

Since chi(C)=2-2g-|B|, subtraction gives the exact identity

    chi(C)=mu-sum_(b in B_finite) e_b.                  (F1)

In particular an UNRAMIFIED missing finite puncture contributes one, not zero. Omitting such punctures would replace the actual boundary by only the ramification locus and invalidate (F1).

## 3. The finite carrier has the same total defect on a generic line

**Theorem F.** For a generic target affine line H=t,

    dim_C C_F/(H-t)C_F
       =sum_(b in B_finite) e_b
       =mu-chi(C).                                    (F2)

Here generic means avoiding an explicit finite collection of proper conditions depending on the fixed map: directions parallel to a boundary-image component, lines through the finitely many singular/intersection points of those images, images of singular points of X, and exceptional points of the finite maps of boundary curves. Also impose the nonempty finite-etale and irreducible-fiber conditions of Section 1. Generic smoothness in characteristic zero and finiteness of the boundary components leave a nonempty open set of choices. No boundary component is discarded; the line meets every nonconstant image component transversely in its affine part when it meets it.

The support of C_F is a pure curve. For such a line H-t is a nonzerodivisor on it and its quotient has finite length. At a generic smooth point of a target boundary curve, the module is a finite free module over that curve after retaining its fixed normal thickness. A transverse slice has length equal to the generic DVR length times the local intersection multiplicity, which here is one. This follows directly in a local parameter z for the curve by filtering the finite module by z-powers: each nonzero successive quotient is generically free on the curve, and slicing away its finite exceptional set preserves its rank. There are only finitely many successive quotients and curve components. Thus the total slice length is the sum of the generic lengths in (2) of finite-boundary-carrier.md, over all intersections.

At such an intersection a boundary prime of residue degree f has f distinct geometric points above it. Transverse restriction has degree e at each, in the local form z=u^e with a tangential coordinate held fixed. Their contribution is e f, exactly the contribution of that prime to C_F. The finite normalization is proper over the affine target line, so its missing points are precisely the finite-T punctures of C. Singular-point images and contracted exceptional curves have been avoided for this GENERIC identity; they remain part of the full X and the resolved model below. This proves the first equality of (F2); (F1) proves the second.

One immediate numerical consequence is dim_C C_F/(H-t)C_F>=mu-1, because a smooth connected affine curve has chi<=1. This is a lower bound on a defect, not the needed upper bound zero. None of these formulas forces mu=1.

## 4. Resolve the ACTUAL rational map, not an abstract graph

Extend F rationally from the source projective plane to the target projective plane. Resolve its base points by successive blowups on the source line at infinity and subsequent infinitely near base points. Let

    p:W -> P^2_source,
    q:W -> P^2_target

be the resulting smooth projective source modification and actual generically finite morphism. Further blowups may make the source boundary a simple-normal-crossings divisor without changing the following identities. All exceptional curves and all their divisorial valuations are retained.

On q^{-1}(A^2_target), the morphism factors through X, since rational elements integral over the target ring are regular on the normal W wherever q is defined over that affine target. The resulting W-open to X is proper and birational: q is proper and X is finite over the target, and the graph description gives properness over X. It is an isomorphism over the original U. Some exceptional curves can be contracted to points of X; they are not silently renamed boundary curves of the finite map.

Let H_s,H_t be the respective lines at infinity. The rational differential equality is exactly

    q^*(dr wedge ds)=kappa p^*(dx wedge dy).

Taking divisors gives

    -3 q^*H_t + R_q = -3 p^*H_s + K_(W/P^2_source),
    R_q=K_(W/P^2_source)-3p^*H_s+3q^*H_t.              (F3)

Here R_q is the zero divisor of the generically nonzero determinant of dq, including its orders on contracted curves. It is effective. The factor kappa changes no divisor. This is the actual canonical/discrepancy identity on the resolved map.

For a prime E mapping to an affine target curve, the order of the pulled-back target form is e_E-1, with its separate residue degree f_E entering fiber counts. For a curve contracted to a point one must instead use the order of the full local Jacobian in (F3); the expression e_E-1 for a finite DVR extension is NOT asserted there. Curves mapping into the target line at infinity retain the -3q^*H_t term.

## 5. Exact boundary recurrences, without a realizability shortcut

Let a_E be the coefficient of the divisor of p^*(dx wedge dy) at a source-boundary curve. The initial source line has coefficient -3. Direct local pullback under a blowup gives:

- blowing up a smooth point on one boundary component of coefficient a creates an exceptional coefficient a+1;
- blowing up a crossing of coefficients a,b creates a coefficient a+b+1;
- blowing up a point off the support creates coefficient 1.

For example at a crossing a form unit times u^a v^b du wedge dv becomes unit times s^(a+b+1)t^b ds wedge dt in the chart u=s,v=st. This proves the recurrence, including negative coefficients.

For the full simple-normal-crossings tree of rational source-boundary curves, adjunction gives

    (a_E+1) E^2 + sum_(E' adjacent to E) a_(E')=-2.     (F4)

Indeed the divisor of the rational two-form represents K_W and is supported on the entire boundary; intersecting it with E and using (K_W+E).E=-2 proves (F4).

A dicritical curve mapping to an affine target curve must have a_E=e_E-1>=0. Thus sufficiently many blowups can change the initially negative coefficient to a nonnegative one; (F3)-(F4) do not themselves forbid dicritical curves. No abstract numerical tree satisfying these equations is promoted to a realizable polynomial map, nor is a permitted numerical graph used as a counterexample.

## 6. First remaining implication and dimension gate

The fixed finite carrier and its generic-line length now match the true Riemann-Hurwitz defect, with every missing sheet included. The remaining producer would need an additional plane-geometric constraint forcing that length to vanish, or forcing the branch part Q_F to vanish, for the SAME original map.

The current proof does not establish such a constraint. Removing a component on a newly chosen auxiliary cover would require proving that the auxiliary source is again A^2, or legitimately strengthening the induction class. Merely changing coordinates or moving the line changes neither mu nor the original boundary defect.

The fiber route is genuinely two-dimensional because a single target hyperplane cuts the original source to a curve and Riemann-Hurwitz applies. On the exact three-variable control a target hyperplane instead cuts a surface; its boundary carrier is a surface-supported module. The local ramification and trace formulas nevertheless remain valid there. This identifies the dimension gate without claiming that it already closes the plane obstruction.
