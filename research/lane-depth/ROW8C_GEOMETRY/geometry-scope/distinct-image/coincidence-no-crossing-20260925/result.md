# Coincident branch: the all-at-infinity source restriction

25 September 2026. **AUTHOR-PROOF; independent review pending.** This is a
source-conditional restriction on the complete all-at-infinity profile. It
does not exclude the coincident branch or construct a Keller source.

## Exact source and claim

Fix one unchanged hypothetical polynomial Keller pair
\[
 F=(P,Q):X=\mathbb A^2_{x,y}\longrightarrow\mathbb A^2_{P,Q},
 \qquad J(P,Q)=1,
\]
and its full finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\). Use the same
target frame and the reviewed split chart with \(d=0\). The two actual
missing primes remain distinct, \(M_0\ne M_1\), and the full-J coefficient
identities give their common reduced image
\[
 \Gamma=(g=0),\qquad
 g=(Y-\theta X-\zeta)^2
       -\lambda^2(X-\beta)(X+\alpha+\beta/2)^2,
 \quad \lambda\ne0.
\tag{1}
\]
For each \(i=0,1\), the same source calculation gives
\[
 (\epsilon_{M_i},\delta_{M_i},a_{M_i})=(3,1,1),
 \qquad (v_{M_i}(x),v_{M_i}(y))=(-2,3),
\tag{2}
\]
where \(\epsilon_C=\operatorname{ord}_C(g\circ\pi)\),
\(\delta_C=[\kappa(C):\kappa(\Gamma)]\), and
\(a_C=\operatorname{ord}_C(xy)\). Equality of the image equations does not
identify these primes or their valuations.

Assume there is another **actual active** image component
\(\Gamma_3\ne\Gamma\) of this same \(F\), and suppose it has no finite
intersection with \(\Gamma\). Under the reviewed same-output projection
hypothesis, its same-frame Chau normalization is an actual birational
polynomial map
\[
 \nu_3(z)=(p(z),q(z)),\qquad \deg p=2n,\quad \deg q=3n,
 \quad n\ge1,
\tag{3}
\]
whose leading coefficient ratio is the same \(\lambda^2\). The conclusion
is that this complete all-at-infinity profile forces
\[
 n=1,\qquad
 \Gamma_3=\left(g=\kappa\right),\qquad
 \kappa=\frac{4\lambda^2}{27}
       \left(\alpha+\frac32\beta\right)^3\ne0.
\tag{4}
\]
Thus an actual source with no finite \(\Gamma\)-\(\Gamma_3\) contact would
have to realize this one specific nodal cubic in the original target frame.

## Proof of the new restriction

Put \(s=X-\beta\) and
\(V=Y-\theta X-\zeta\), and write
\(\rho=\alpha+\tfrac32\beta\). Equation (1) becomes
\[
 g=V^2-\lambda^2s(s+\rho)^2.
\tag{5}
\]
Because \(\Gamma_3\) is disjoint from \(\Gamma\) in the affine target,
\(g(p(z),q(z))\) has no zero in \(\mathbb A^1_z\). It is not identically
zero, since \(\Gamma_3\ne\Gamma\). Over \(\mathbb C\), it must therefore
be a nonzero constant \(\kappa\). Hence \(\Gamma_3\subset V(g-\kappa)\).
The irreducible curve \(\Gamma_3\) is therefore an irreducible component of
\(V(g-\kappa)\). Its degree is \(3n\), while the total degree of
\(g-\kappa\) is three; hence \(n=1\). A degree-three component uses the
whole degree, so there is no other component or multiplicity and
\(\Gamma_3=V(g-\kappa)\).

The projective cubic \(g=\kappa\) is smooth at its unique point at
infinity: in coordinates \((s:V:Z)\), its equation is
\[
 V^2Z-\lambda^2s(s+\rho Z)^2-\kappa Z^3=0,
\]
whose \(Z\)-derivative is nonzero at \([0:1:0]\). Its affine singularities
must satisfy
\[
 V=0,\qquad (s+\rho)(3s+\rho)=0.
\]
Their corresponding level values are \(0\) at \(s=-\rho\), and
\(4\lambda^2\rho^3/27\) at \(s=-\rho/3\). The actual Chau normalization
in (3) is rational, so this plane cubic cannot be smooth (a smooth cubic
has genus one). Since \(\kappa\ne0\), it follows that
\(\rho\ne0\): when \(\rho=0\), the only affine singularity is at level
zero, contrary to \(\kappa\ne0\). For \(\rho\ne0\), the nonzero singular
level is exactly \(\kappa=4\lambda^2\rho^3/27\), proving (4). The forced
curve has the polynomial normalization
\[
 X=\beta+z^2-\frac{4\rho}{3},\qquad
 Y=\theta X+\zeta+\lambda z(z^2-\rho).
\tag{6}
\]
Indeed,
\[
 s(s+\rho)^2+\frac{4\rho^3}{27}
       =(s+\rho/3)^2(s+4\rho/3),
\]
and (6) substitutes \(s=z^2-4\rho/3\) into this factorization.
The map in (6) is generically one-to-one: replacing \(z\) by \(-z\) fixes
\(X\) and reverses the nonzero generic value of \(Y-\theta X-\zeta\).
Thus (6) is the normalization of the forced nodal cubic.
This is a restriction on the image of the same original source: (3) is the
normalization of its actual active component, and (1) is obtained from the
full-J source chart. It is stronger than selecting an arbitrary rational
curve satisfying the chart coefficient equations.

Both projective cubics have the sole infinity point \([0:1:0]\), smooth
there. Since their affine parts are disjoint, Bézout gives
\[
 D_{\rm fin}=0,\qquad I_\infty(\overline\Gamma,\overline\Gamma_3)=9.
\tag{7}
\]

## Complete actual-prime and signed-norm ledger

Let \(\mathcal C\) be **all** actual height-one primes of \(Y\) over the
generic point of \(\Gamma\), and let \(\mathcal B\) be **all** actual
height-one primes over the generic point of \(\Gamma_3\). For every prime
retain its retained/missing status. For \(B\in\mathcal B\), put
\[
 \epsilon_B=\operatorname{ord}_B((g-\kappa)\circ\pi),\quad
 \delta_B=[\kappa(B):\kappa(\Gamma_3)],\quad
 a_B=\operatorname{ord}_B(xy).
\]
The two prime sets are independent; no prime is identified across them.
Since \(\Gamma_3\) is active, \(\mathcal B\) contains at least one
missing prime. Every retained prime, if present, is also kept.

The full finite-normalizer degree and norm identities on the two target
curves are
\[
 \boxed{\mu=\sum_{C\in\mathcal C}\epsilon_C\delta_C
       =6+\sum_{C\in\mathcal C\setminus\{M_0,M_1\}}
                    \epsilon_C\delta_C,}
\qquad
 \boxed{\operatorname{ord}_{\Gamma}N_{L/K}(xy)
       =2+\sum_{C\in\mathcal C\setminus\{M_0,M_1\}}\delta_Ca_C,}
\tag{8}
\]
and separately
\[
 \boxed{\mu=\sum_{B\in\mathcal B}\epsilon_B\delta_B,}
 \qquad
 \boxed{\operatorname{ord}_{\Gamma_3}N_{L/K}(xy)
       =\sum_{B\in\mathcal B}\delta_Ba_B.}
\tag{9}
\]
Here \(K=\mathbb C(P,Q)\), \(L=\mathbb C(x,y)\), and
\(\mu=[L:K]\). The norm sums are signed and weighted by residue degree
only. The remaining \(a_C,a_B\) are not assigned a sign or set to zero.

For each actual \(B\in\mathcal B\), its normalization map
\(q_B:\widetilde B\to\widetilde\Gamma_3\simeq\mathbb P^1\) has degree
\(\delta_B\). The complete finite-contact identity inherited from the
resolved full divisor of \(g\circ\pi\) becomes
\[
\boxed{0=
 3I^{\rm fin}_{0B}+3I^{\rm fin}_{1B}
 +\sum_{C\in\mathcal C\setminus\{M_0,M_1\}}
       \epsilon_C I^{\rm fin}_{CB}
 +\sum_{E\in\mathcal E_{\rm fin}}c_E I^{\rm fin}_{EB}.}
\tag{10}
\]
Every \(I^{\rm fin}\) sums local multiplicities at finite points;
\(\mathcal E_{\rm fin}\) contains every finite exceptional component with
its actual coefficient \(c_E\). Disjoint target images force every term
in (10) to be zero, so (10) is consistent and supplies no crossing.

All nine units of target intersection remain at infinity. For every actual
\(B\), the pullback and complete projective section ledgers are
\[
 \sum_{b\mapsto\infty}9e_b(q_B)=9\delta_B,
 \qquad
 \boxed{9\delta_B=\mathcal T^\infty_B.}
\tag{11}
\]
Here \(\mathcal T^\infty_B\) is the full boundary and exceptional
contribution from the same projective resolution: it retains every
actual-prime strict-transform term with its coefficient \(\epsilon_C\),
all exceptional terms with their coefficients \(c_E\), and every other
boundary correction in the chosen compactification. None is discarded.
The complete Riemann--Hurwitz equation for each actual \(B\) remains
\[
 R_B^{\rm marked}+R_B^{\rm other,fin}+R_B^\infty
       =2g(\widetilde B)-2+2\delta_B.
\tag{12}
\]
The finite simple-crossing marks from the prior adapter are absent in this
profile; all other finite and infinity ramification terms in (12) remain.

## Frontier

**Result:** absence of every finite intersection forces \(n=1\) and the
actual third component to be the critical level (4); its entire degree-nine
contact is at infinity. Equations (8)--(12) retain both distinct marked
primes, all other actual primes, signed norm terms, and finite, boundary,
and exceptional contributions.

**First gap:** no source theorem yet excludes an actual active component
with this exact critical-level image and complete prime ledger. The ledger
does not bound the residual \(\epsilon\delta\), signed \(a\)-terms, or
infinity/Riemann--Hurwitz contributions. In particular this result does not
show \(d=0\) impossible or force a finite crossing.

**Non-claims:** no actual Keller pair is constructed; the polynomial
normalization (6) is forced only conditionally on such an actual component.
No prime marking is transferred by target coincidence, and no JC2
conclusion follows.
