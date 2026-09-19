# Astra author note: essential jets and polynomial-source contraction

20 September 2026. **AUTHOR-DERIVATION; not independently reviewed or promoted.**
Frozen against main@0b9e4ce609b20cc5c39275f0c05c3e05b3d21e6c. This is a red-only
follow-up to the reviewed Y2 endpoint adapter and the unreviewed
boundary-cancellation packet. No JC2 proof or counterexample is claimed.

## 1. Three candidate mechanisms

Use the generic endpoint chart
\[
x=z^{-m},\qquad y=\phi(z)+z^{m+e}w,\qquad m,e\ge1
\]
for the same polynomial source S=C[x,y]. Let A_v be the source elements
whose pulled-back z-valuation is nonnegative, and let rho_0 be specialization
at w=0.

### A. Specialization algebra and contracted polynomial curve

For every f in A_v, generic regularity kills each negative-power coefficient
before specializing, hence
\[
\rho_0(A_v)\subseteq C[z]\cap C[z^{-m},\phi(z)]. \tag{1}
\]
If phi has no positive exponent, the right side is contained in both
C[z] and C[z^{-1}], so it is C. Therefore P and Q specialize to constants.
The resulting nonconstant polynomial curve in the original plane contradicts
the nonzero-Jacobian condition. This mechanism survives and is selected.

### B. Associated graded algebra and completed units

For
\[
x=z^{-1},\qquad y=c z^e+z^{e+1}w,\qquad e\ge2,\ c\ne0,
\]
put R=x^e y-c. The proposed exact calculation is
\[
\operatorname{gr}_v C[x,y]\simeq C[X,Y,T]/(X^eY-c)
\simeq C[X,X^{-1},T]. \tag{2}
\]
Also G=x^{e-1}y/c gives xG=1+R/c, hence in the R-adic completion
\[
x^{-1}=G\sum_{j\ge0}(-R/c)^j. \tag{3}
\]
This kills the claims that finite generation of the associated graded or a
completed unit forces a source unit. It does not exclude positive jets.

### C. Polynomial membership of the polar primitive

From the global primitive identity Q dP+x dy=dR_0 and regularity of P,Q,
the negative part must satisfy
\[
B_\phi(z):=\sum_{r<m}\frac{r c_r}{r-m}z^{r-m}
\in\operatorname{pp}_v(S). \tag{4}
\]
The same polynomial R_0 must realize this membership simultaneously at all
missing primes. This is a source-global compatibility law, but the control
below satisfies it, so it is not an exclusion.

## 2. Proved new lemma: nonpositive jets are impossible

**Theorem (nonpositive-jet contraction).** Suppose P,Q are polynomials with
nonzero constant Jacobian and, at a finite-target divisorial chart of the
displayed form, both have nonnegative z-valuation. If
\(\phi\in C[z^{-1}]\), then a contradiction follows. Thus every missing prime
requires a positive essential coefficient after the already excluded
polynomial-shear class:
\[
0<r<m+e,\qquad r\ne m,\qquad c_r\ne0. \tag{5}
\]

**Proof.** Since P,Q are polynomial in x,y, their substitutions are finite
Laurent polynomials in z, polynomial in w. Nonnegative valuation means each
negative-power coefficient vanishes identically in w; specialize w=0. If
\(\phi\in C[z^{-1}]\), then
\[
P(z^{-m},\phi(z)),\ Q(z^{-m},\phi(z))
\in C[z]\cap C[z^{-1}]=C.
\]
Define the genuine polynomial curve in the original source
\[
\gamma(t)=(t^m,\phi(t^{-1}))\in A^2. \tag{6}
\]
It is nonconstant, and its first derivative component is nonzero at t=1.
Both P gamma and Q gamma are constant, so
\[
DF(\gamma(1))\gamma'(1)=0,
\]
contradicting det DF=J(P,Q) nonzero. No retained-curve finiteness,
special-point chart extension, or trace regularity is used.

## 3. Exact positive-essential control

Consider the polynomial-plane map
\[
P=x^3y-x,\qquad Q=y^4P-y. \tag{7}
\]
Its exact Jacobian is
\[
J(P,Q)=(1-3x^2y)(1-4y^3P)\ne1. \tag{8}
\]
It is a composition of two quasi-finite maps and has generic degree 12. Its
nonproper image is P=0 union Q=0. The following missing branches over the
same finite node (P,Q)=(0,0) have positive essential jets:
\[
\begin{array}{c|c|c|c}
\text{branch}&\text{source expansion}&m&\text{boundary }J\\ \hline
E_A\text{ over }Q=0&x=z^{-1},\ y=z^2+z^3P&1&-2\\
E_B\text{ over }P=0&y=z^{-1},\ x=-z^3-z^4Q+O(z^8)&1&-3\\
E_C\text{ over }P=0&y=z^{-2},\ x=z+\frac12z^6+\frac12z^8Q+O(z^{11})&2&6
\end{array}
\]
The source curve R={x^2y=1} is retained over P=0 and ends at E_A over the
node. The same source polynomial R_0=2xy cancels the full polar part of x dy
at every displayed missing branch; PQ-xy supplies the companion primitive.
Nevertheless
\[
d(Q\,dP+x\,dy)=(1-J)\,dx\wedge dy\ne0. \tag{9}
\]
Thus positive essential jets are compatible with the full polynomial source,
finite normalization, multiple missing primes, a retained/missing endpoint,
and simultaneous primitive principal parts. This control is not Keller and
does not satisfy the full finite-cycle hypothesis.

## 4. Controls, scope, and first gap

The localized Jacobian-one node family defeats arguments that silently use
inverses as source polynomials; its completion explains (3). Cyclic and
separate-cyclic germs pass local tests but do not supply one global source.
Cusp and unibranch controls do not create an ordinary two-cycle. Automorphisms
have no missing prime. The P=x^2 y^2-y normal-order shadow remains only a
finite/coherent approximation control. Boundary-unit and B_* examples have
extra units or rational target functions and are not polynomial Keller pairs.

The exact remaining implication is
\[
\boxed{
J(P,Q)=1\text{ on the same polynomial source and full endpoint record}
\Longrightarrow
\rho_{0,E}(C[P,Q])=C\text{ for some missing }E
} \tag{10}
\]
for the positive-essential class. No proof of (10) is supplied. The note does
not claim that all positive jets are impossible, nor that (7) is a JC2
counterexample.

## 5. Finite Luna review tasks

1. Check (1) and the specialization argument: generic nonnegative valuation
   must annihilate every negative coefficient before w=0.
2. Verify the associated-graded normal-monomial calculation (2) and the
   completed inverse (3).
3. Replay (7)--(9), including degree 12, completeness of P=0 union Q=0, the
   three branches, the retained curve, and both simultaneous primitives.
4. Test whether any genuinely Keller-specific identity forces (10), without
   reusing trace regularity, completion descent, or target-only monodromy.

**Verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**

