# q>1 beta admission after the exact-J residue

Disposition: **AUTHOR PROOF / CONDITIONAL**. This is a sharpened necessary
condition on an already admitted source chart, not a source-class exclusion
or a W16 promotion. The inputs and this uncommitted result are frozen at
base `bb3bd1a3ab9a2deb78917c37715110999ae7828f`.

## Admitted frame and inputs

Assume an actual Keller pair \((P,Q)\in\mathbb C[x,y]^2\),
\(J_{x,y}(P,Q)=\kappa\ne0\), and an actual admitted chart supplied by the
reviewed BGV adapter. Its hypotheses are a connected affine normal surface
\(V\) containing the open source \(\mathbb A^2\), with irreducible reduced
boundary \(\mathbb A^1\), in characteristic zero. BGV Theorem 11.2(1),(3.a),(3.c)
gives the retained chart after the degree-\(q\) Kummer base change; it does
not assume \(V\) is smooth. Write
\[
 q>1,\quad e\ge1,\quad n=q+e,\qquad
 x=u^{-q}=w^q,\quad y=u^n(c-\beta(u^{-1})),\quad
 \beta(w)=\sum_{j\ge1}b_jw^j\in w\mathbb C[w].
\]
For \(A=P\circ\lambda, B=Q\circ\lambda\), actual admission gives
\(A,B\in\mathbb C[u,c]\) and
\(J_{u,c}(A,B)=-q\kappa u^{e-1}\).

The fields remain distinct:
\[
 K_{\rm source}=\mathbb C(x,y)=\mathbb C(w^q,y)
 \subsetneq K_{\rm cover}=\mathbb C(w,y)=\mathbb C(u,c),
 \qquad [K_{\rm cover}:K_{\rm source}]=q.
\]
In particular \(u\notin K_{\rm source}\), while \(u^q=1/x\in K_{\rm source}\).

The exact-J residue adapter is independently reviewed PASS WITH EXACT SCOPE.
On the common chart field, the coefficient of \(u^{-1}du\) in \(x\,dy\)
is \(-q b_e\); \(A\,dB\) has no pole there, and the pulled-back exact
polynomial differential contributes no such residue. Therefore
\[
                              b_e=0.                 \tag{1}
\]
This use for \(q>1\) is valid in the separable common extension; it does not
identify the cover field with the source field.

The repaired BGV chart adapter also proves that at least one interior beta
coefficient is nonzero: \(b_k\ne0\) for some \(1\le k<n\). Its reductio
uses a cover-coordinate change to contradict affineness if all these
coefficients vanish. That change is not an original-source coordinate
change and is not used below to normalize \(\beta\). The admission result
places no upper bound on \(\deg\beta\).

## Uniform sharpened necessary condition

Let
\[
 S_{\rm int}=\{k:1\le k<n,\ b_k\ne0\},\qquad
 g=\gcd\bigl(q,\{n-k:b_k\ne0\}\bigr),
\]
where the gcd uses every nonzero coefficient, including terms of degree at
least \(n\). Combining the reviewed admission conditions with (1) gives
\[
 \boxed{\ \varnothing\ne S_{\rm int}\subseteq
      \{1,\ldots,n-1\}\setminus\{e\},\quad
      \gcd(g,e)=1,\quad
      g=1\ \text{or}\ e\ge g+1.\ }                 \tag{2}
\]
The middle condition is generic normal etaleness
\(\gcd(g,n)=1\), using \(g\mid q\) and \(n=q+e\). The last condition is
the reviewed invariant-monomial consequence of the exact chart Jacobian,
and is required only when \(g>1\). Thus for \(e=1\), every actual admitted
chart has \(g=1\). Condition (2) sharpens the BGV nonzero-interior
requirement by forbidding the single interior index \(k=e\); it is
necessary, not a sufficient source-admission test.

## The two q=2 cells

For \(q=2,e=1\), \(n=3\). Admission initially requires \(b_1\ne0\) or
\(b_2\ne0\); (1) kills \(b_1\), so it forces \(b_2\ne0\). This term has
\(n-2=1\), hence \(g=\gcd(2,1)=1\), regardless of any higher terms.
The profile \(\beta(w)=w^2\) meets every condition in (2). No legal marked
coordinate change can turn it into \(w\), because it preserves the zero /
nonzero pattern below degree \(n\).

For \(q=2,e=2\), \(n=4\). Equation (1) kills \(b_2\), so the nonzero
interior condition forces \(b_1\ne0\) or \(b_3\ne0\). Either supported
index contributes an odd number \(n-k\), so \(g=1\), including in the
presence of higher terms. Both \(\beta=w\) and \(\beta=w^3\) satisfy the
beta and stabilizer conditions. If \(b_3\ne0\), a legal marked change
cannot normalize that chart to \(w\).

## Legal changes and surviving profiles for all q,e

The reviewed marked source automorphisms preserving \(\mathbb C[x]\) and
the chart have the form \(x\mapsto ax, y\mapsto d y+h(x)\), with
\(a,d\ne0\). Choose \(\alpha^q=a\) and put \(W=\alpha w\). Their exact beta
action is
\[
 \beta_{\rm new}(W)=\alpha^n d\,\beta(W/\alpha)
                    -W^n h(W^q/a).
\]
Thus the shear increments are exactly \(W^n\mathbb C[W^q]\), and for
\(j<n\), \(b_{j,\rm new}=d\alpha^{n-j}b_j\). Every zero/nonzero status
below \(n\), in particular (1), is invariant. Requiring the literal target
ring \(\mathbb C[P,Q]\) to be preserved within this marked group only takes
a pair-dependent subgroup and cannot enlarge this orbit. No arbitrary
degree-\(\ge n\) tail is removed unless its exponents lie in
\(n+q\mathbb Z_{\ge0}\).

There are beta profiles satisfying all the named beta, stabilizer, and
exact-J necessary conditions for every \(q>1,e\ge1\):

* If \(e>1\), take \(\beta=w\). Then \(b_e=0\), \(S_{\rm int}=\{1\}\),
  and \(g=\gcd(q,n-1)=\gcd(q,e-1)\). This is coprime to \(e\); if \(g>1\),
  it also has \(e\ge g+1\).
* If \(e=1\), take \(\beta=w^2\). Since \(q\ge2\), degree 2 is interior;
  \(b_1=0\) and \(g=\gcd(q,n-2)=\gcd(q,q-1)=1\).

Nontrivial stabilizers are not uniformly eliminated: for example
\(q=4,e=3,n=7,\beta=w\) gives \(b_3=0\) and \(g=\gcd(4,6)=2\), with
\(\gcd(g,e)=1\) and \(e=g+1\). The reviewed isolated quotient point is
therefore compatible with these necessary conditions.

These are profile-level compatibility witnesses only. They are not
constructed pullbacks of any polynomial Keller pair.

## Exact limitation

For \(q>1\), the source/chart intersection is
\[
 I_{\rm source}=\Phi_q(\mathbb C[X,Y])\cap\mathbb C[u,c],\qquad
 \Phi_q(F)=F\bigl(w^q,w^{-n}(c-\beta(w))\bigr),
\]
inside \(K_{\rm cover}\). The reviewed q>1 result gives an all-coefficient
criterion for this intersection. Neither (1) nor (2) verifies it for
candidate chart functions, constructs \(P,Q\), or proves any literal source
ring equality. The precise missing premise for a source-class exclusion is
a source-side argument showing that no actual \(P,Q\) can realize a
profile satisfying (2) while their pullbacks pass every
\(I_{\rm source}\) coefficient predicate and the exact Jacobian identity.
No source-wide q>1 exclusion, universal frame selector, or classification
of unmarked automorphisms of \((\mathbb C[x,y],\mathbb C[P,Q])\) follows.

## Evidence record

The residue theorem, q>1 chart algebra/quotient consequences, and marked
beta orbit were each independently reviewed with scope. This package's
additional implication is direct support arithmetic from those inputs; it
has not received its own independent review. No CAS or finite scan is used.
BGV was read locally: Theorem 11.2(1),(3.a),(3.c), printed pp. 52--54, in
`literature/borisov-gabber-vasiu-2026-endomorphisms.pdf`.
