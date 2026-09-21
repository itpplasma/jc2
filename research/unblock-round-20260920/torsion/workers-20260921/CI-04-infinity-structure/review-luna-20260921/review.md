# Independent Luna review of CI-04 infinity structure

Review date: 21 September 2026.  This is an independent review packet; it
does not edit or promote the author packet or any registry entry.

## Frozen candidate and source dossier

The review checkout was frozen at
`8b4e104bf3ed96a57f30479b6194e21bf9383a4f`.  The author packet records its
own start/end heads as `f722792290bc7e65c05bffe755ed9c5e4664a112` and
`fdf2434e82d11b8590d3d1642e4152945b0dbc01`; neither is substituted for the
review base.  Current packet SHA-256 values are:

```
README.md             8752b444c85996bca555d7b6f53eb663740306c206af2040167d762b46bb4247
01-target-and-bridge  4ba61e1bd0cf971181d9fd1637bb4f270e685e1e91e3cdde7f66081dbab5f8cd
02-result.md          74526c70128243549739eeccfff25bc5296f208164b8ecfae6a6ce91763f7da3
receipt.txt           47c5c1013756c93d8241b0fa97feda64cb11d3e9dfeeb9829331bb3a015b08bf
check_local_orders.py d71867fa019dc60d82f26841dc3e4d0b122d6b7d905e4f699c6930d54015bc4c
check_graph_ledger.py b598a725ee0c0b01abfac20997fa49658152f5d39b6d5ff34d68f0f784356757
check_controls.py     da1fb0cd3c06af45bf959df77efb4f6d394a0e2aceafd0d2dd6b05109f158fa4
```

The selected dependency slice was indexed with
`python3 scripts/proof_context.py --node R19_FIBRE_AT_INFINITY --all-deps`:
857 indexed nodes, no unknown dependencies, and the repository remains OPEN.
CI-04 itself is not an indexed proof node.  I read `PLAN.md`,
`docs/agent/research-workflow.md`, `docs/target.md`, the complete CI-04
packet, the named R1/H_B/Route-A/R30 and CI-03 files, and the relevant
literature statements.

The cited Le--Weber PDF was not present at the packet's path in this checkout.
I checked the primary eight-page publication online, Lê Dung Tráng--Weber,
*A geometrical approach to the Jacobian conjecture for n=2*, Kodai Math. J.
17 (1994), 374--381, DOI
<https://doi.org/10.2996/kmj/1138040028>, especially pp. 376--380.  The
source says: (f) has no critical point (p. 377), constructs the minimal
compactification and its bamboo/connectedness structure (pp. 376--377),
states the strongly-non-equisingular Main Theorem (p. 379), and proves that

\[
 \operatorname{div}(d\phi\wedge d\psi)
\]

is a canonical divisor confined to infinity (p. 380), followed by its
corollary.  It does **not** state the packet's degree-one pole-section
theorem.  Keller implies both (dP\ne0) and (dQ\ne0), so the registry
caveat that Le--Weber's no-critical-point assumption is strictly stronger
than Keller is wrong; the degree-one claim is nevertheless a new argument,
not a Le--Weber import.

## Verdict and first bad bridge

**VERDICT: REPAIR** (the central high-|Q| mechanism is sound after an
exact local analytic repair; several pointwise/minimal-model wordings need
scope repairs).

**REVIEWED SCOPE:** Theorem A's λ/local-order dictionary and generic fibre
ledger; Lemma C; Theorem E and (E.1)--(E.4); Proposition D(iv); and the
residual R1--R4.  The review does not audit unrelated source adapters or
claim JC2.

**FIRST BAD BRIDGE:** In the proof of Theorem E, the sentence

> components of (U) correspond to those of (U\cap\mathbb A^2) because
> (U\cap\Delta_{\bar X}) is nowhere dense

does not follow from nowhere density alone.  This is the first unsupported
sentence in the written proof.  It has an exact repair: (U_i) is a connected
complex surface and (U_i\setminus(U_i\cap\Delta_{\bar X})) is connected by
the standard path-avoidance lemma for a closed analytic subset of real
codimension at least two.  Thus it equals one covering component (T_i).
This lemma must be written, rather than replaced by “nowhere dense.”

The next two handwaves are also repaired below: bounded Riemann extension of
the root (w=Q^{-1/n_i}), and properness of ρ.  With those repairs the
Stein-factor/ZMT step and degree-one conclusion go through.  Without them,
Theorem E is not an independently checked proof.

## Claim-by-claim audit

### 1. Standing source facts and compactification — PASS, scoped

For a Keller pair, (F) is etale and quasi-finite; over the complete
nonproper-divisor complement it is a finite covering of degree μ.  After the
allowed source shear used to put both coordinates in Chau's
\(\deg=\deg_y\) frame, CHAU04-C2 gives the needed asymptotic relation for
every branch of (D).  In particular, no component of (D) is a vertical or
horizontal affine line, and (D\cap(B\times\mathbb C)) is bounded for a
bounded (B\subset\mathbb C_U).  The source/target transport is lawful,
but the packet should say explicitly that (P,Q) and the Jacobian are both
transported by the source automorphism.

The existence of a smooth SNC compactification resolving both (P) and (Q)
by boundary blowups is standard and is enough for the local calculations.  No
Le--Weber Main Theorem is needed here.

### 2. The λ dictionary and resonance ledger — REPAIR to generic scope

The identity

\[
 dP\wedge dQ=\kappa\,dx\wedge dy,
 \qquad \lambda_E=\operatorname{ord}_E(dx\wedge dy)+1
\]

is exact.  The divisor is supported on the boundary because the affine form
has no zero or pole there.  In local coordinates (E=(t=0)),

\[
 P-a=t^\alpha u_1,
 \qquad Q-v=t^\beta u_2,
\]

the coefficient of (ds\wedge dt) has a factor
\(t^{\alpha+\beta-1}\); its first coefficient is the logarithmic derivative
of (u_1^\beta/u_2^\alpha).  Hence

\[
 \rho_E:=\lambda_E-\alpha-\beta\ge0,
\]

and, for \((\alpha,\beta)\ne(0,0)\), ρ=0 exactly when the ratio on (E)
is nonconstant.  The \((0,0)\) case only gives \(\lambda_E\ge1\).  At the
line at infinity this recovers the common-power leading-form relation.

For a (P)-dicritical, α=0.  A Q-pole of order (n) gives
\(\lambda_E=-n\); a regular nonconstant Q restriction gives
\(\lambda_E=e\ge1\).  A regular constant restriction would map a boundary
component onto a forbidden horizontal component of (D).  This dichotomy is
correct, using the stated CHAU04 no-line adapter and the reviewed missing-prime
index identity.

The pointwise wording in A.4 is too strong.  At a generic smooth point of a
D-type dicritical, the normal coefficient is a unit and the fibre order is
exactly \(e=\lambda_E\).  At a special smooth point the leading normal
coefficient can vanish, so the local order can be (e_p>e), even without a
boundary crossing.  The correct statement is

\[
 e_p=\operatorname{ord}_t(Q|_{P=a}-Q(p)),
 \quad e_p=e\text{ off a finite exceptional set};
\]

at all points it is the relevant local intersection/order.  The generic
version is exactly what B.3 and the Riemann--Hurwitz ledger use.  The author
checker tests local models and does not prove the “unit at every p” sentence.

The graph calculation in B.4 is valid for a boundary tree of a compactification
of \(\mathbb A^2\): the boundary classes form a unimodular basis, and
adjunction (K\cdot E=-2-E^2) recovers the coefficients of the canonical
form.  The equality with an R30 valuation follows directly at a generic
place from the Gelfand--Leray form (\(c=-\lambda_E\)); the two hand trees
are controls, not the general proof.

### 3. The global fibre ledger — PASS, with the above generic-order scope

The degree \(\deg(Q|_{G_a})=\mu\) follows by taking a generic point on the
line (U=a), since no vertical component of (D) is present.  Filling the
finite-value boundary places gives

\[
 \mu=\#F^{-1}(a,v)+\sum_{\beta\mapsto v}e_\beta,
 \qquad
 \sum_v m_{(a,v)}=\mu-\chi(G_a).
\]

The strict \(\le\mu-1\) budget is only for a target point that has an affine
preimage; a point of (D) omitted by the image can carry the full missing
degree.  This distinction is present in the packet and must remain.

The generic (P)-fibre is connected: a disconnected generic fibre gives a
Stein factor (P=h(P')) with \(\deg h\ge2\), and (dP=h'(P')dP')
vanishes over a root of (h').  Riemann--Hurwitz then gives, for a connected
generic fibre,

\[
 \sum_{D\text{-places}}(e_\beta-1)=
 \mu+2g+b_p-2,
 \qquad \sum_{\text{pole places}}k_\beta=\mu.
\]

Writing these by dicritical components is valid generically:
\(b_p=\sum d_E\), \(\mu=\sum d_E n_E\), and the finite-end sum is
\(\sum d_E(e_E-1)\).  It is not a topology exclusion by itself.

### 4. Lemma C — PASS after an explicit source-hypothesis repair

Every finite-valued boundary point maps into the complete nonproper divisor
(D).  If a D-type dicritical (E) had a point with (P) finite and (Q)
infinite, its image would have bounded (U) and unbounded (V), contradicting
CHAU04-C2/D2.  For the converse (P infinite, Q finite), “symmetrically for
P” is not a consequence of D2 alone; it needs the full CHAU04-C2 Puiseux
relation in the same transported frame (every branch has (V\to\infty) and
(U\sim cV^{d/e})).  With that explicit invocation,

\[
 E\cap\{Q=\infty\}=E\cap\{P=\infty\},
\]

and every intersection with the P-polar subtree is a corner where both
coordinates are polar.  No quotient or selected support is used.

### 5. Theorem E (pole dicriticals are sections) — REPAIR

The conclusion is correct under the packet's actual hypotheses, but the proof
must include the following details.

Fix a disc \(\Delta\Subset\mathbb C\) and
\(W_R=\{|v|>R\}\cup\{\infty\}\subset\mathbb P^1\).  D2 gives
\(T=\Delta\times\{|v|>R\}\) disjoint from (D), so
\(F^{-1}(T)\to T) is a finite covering.  Since \(T\) has fundamental group
\(\mathbb Z\), a connected component (T_i) has a holomorphic coordinate
\(w) with

\[
 (P,Q)=(a,w^{-n_i}),
 \qquad |w|<R^{-1/n_i},\quad w\ne0.
\]

Let (U=\bar\phi^{-1}(\Delta)\cap\bar\psi^{-1}(W_R)).  Every point of
(U\cap\partial\bar X) has \(\psi=\infty\): a finite value there would be
a point of (D\cap T).  Apply the path-avoidance lemma mentioned above to
identify the component (U_i) containing (T_i) with
\(T_i=U_i\cap\mathbb A^2\).  The bounded holomorphic (w) extends across
the analytic boundary curve by the Riemann extension theorem on the smooth
surface (U_i), with value zero there.

The omitted properness argument can be supplied exactly.  Put

\[
 \rho=(\phi,w):U_i\longrightarrow
 \Delta\times\{|w|<R^{-1/n_i}\}.
\]

For a compact (K) in the target, a sequence in \(\rho^{-1}(K)\) has a
subsequence in the compact \(\bar X\).  Its \(\phi\)-limit remains in
\(\Delta\).  If the limiting (w\ne0), the identity
\(\psi=w^{-n_i}\) gives a finite value with \(|\psi|>R\); if (w=0), the
same identity and continuity into \(\mathbb P^1\) give \(\psi=\infty\).
Thus the limit is still in (U_i), and the preimage is closed in \(\bar X\),
hence compact.  This proves properness.

Over \(w\ne0\), ρ is the original covering coordinate and is
biholomorphic.  Stein factorization gives a finite map from the Stein factor
to the normal disc product, which is finite birational and an isomorphism
because it is already an isomorphism on \(w\ne0\).  Hence every fibre of
ρ is connected.  The central fibre is finite for generic (a): contracted
boundary components occur only over finitely many constant P-values, while a
dicritical component meets a generic P-fibre in finitely many points.
Therefore a generic central fibre is one point, not several points.

It follows that exactly one dicritical boundary piece lies in (U_i), and
its P-map has degree one over Δ.  If (E) is any P-dicritical on which Q
has a pole, its finite-P pieces lie in such (U_i)'s.  Thus \(P|_E\) has no
finite branch point.  Since \(E\) is a rational boundary component,
\(E\setminus\phi^{-1}(\infty)\to\mathbb C\) is a connected finite etale
cover.  The complex line is simply connected, so its degree is one:

\[
 d_E=1.
\]

This is an exact repair, not an added source hypothesis.  If the component,
extension and properness lemmas are omitted, the written argument stops at
the first bad bridge above.

Consequently (E.1) follows: each pole component contributes one pole place
on every fibre, its order is (n_E=-\lambda_E), and
\(\mu=\sum_E n_E\).  The high-Q ends form a product over every sufficiently
small Δ.  (E.3) follows from CHAU99-THMA only after remembering that its
“two poles” are normalized places on (P=0), not merely two set-theoretic
points.  OREV87 excludes μ=2,3, so a genuine counterexample has μ≥4.

### 6. Theorem E.2 and E.4 — REPAIR / PASS-WITH-SCOPE

For (E.2), \(P_\infty\cdot E=d_E=1\) gives one transverse intersection with
a reduced P-polar component (E').  The minimal-P-model assertions need a
separate contraction sentence: Q-resolution blowups over a P-resolved model
are P-constant and do not create a new P-dicritical; in the Le--Weber minimal
model a non-dicritical hanging (-1)-curve would be contractible, so a degree
one pole dicritical is a leaf with (E^2=-1).  Adjunction then gives

\[
 \lambda_{E'}=\lambda_E-1=-n_E-1.
\]

At (E'), β cannot be 0 because A.2 would force
\(\lambda_{E'}\ge-1\); it is therefore a Q-pole.  The ratio
\(Q/P^{n_{E'}}\) has a pole at (E\cap E'), so ρ=0 and
\(n_{E'}=n_E).  This makes E.2 correct after the missing minimal-model
adapter, but E.2 is not needed for the section theorem itself.

(E.4) is valid as a local statement over each finite disc: the high-Q part is
the disjoint product of punctured discs just constructed, so any change in
the topology of P-fibres at infinity is in the Q-bounded complement.  It
does not prove a global fibration over all of ℝ or a vanishing-cycle
classification without the additional proper/stratified family hypotheses.

### 7. Proposition D(iv) — PASS after extending the written proof

The author text proves four cases and leaves the general statement conditional
on (S(\zeta)\ne0).  That condition is automatic for every (b,m\ge2): if
\(\zeta^b=-1\), then

\[
 S(\zeta)=\int_0^\zeta(1+t^b)^{m-1}dt
 =\zeta\int_0^1(1-u^b)^{m-1}du\ne0.
\]

With (w=x^my), (H=1+x^{bm}y^b), and
\(P=xH\), the fibre primitive is

\[
 R=-S(w)/P^m=-y\,(S(w)/w)/H^m,
 \qquad dP\wedge dR=-dx\wedge dy.
\]

The generic fibre is geometrically irreducible, so from
\(dP\wedge d(Q+\kappa R)=0) one gets
\(Q+\kappa R=h(P)) with (h\in\mathbb C(P)).  The nonzero value of
S at a root of (H) gives a genuine pole of R on a component of (H=0),
whereas R is regular along (x=0).  A pole of (h) at (P=0) gives an
uncancellable pole along (x=0); no pole at 0 leaves the H-pole of R.  A
pole of (h) at any other value gives a pole along that whole P-fibre.
Thus Q cannot be polynomial.  This proves the family for all (b,m\ge2),
not only the four scripted values.

The independent exact oracle in this review checks the parametrisation, the
Gelfand--Leray form, (dP\wedge dR), denominator/coprimality and the ledger
for (2\le b\le6,2\le m\le5), and runs non-Keller, localized-Keller and
Broughton mutations.  See `independent_oracle.py` and `oracle-receipt.txt`.
These checks validate algebra only; they certify no compactification topology.

### 8. Residual R1--R4 — FAIL WITH SCOPE as a universal exclusion, valid as a
necessary residual

R1--R3 are the correct conditional consequences of the repaired claims:

* pole-type P-dicriticals are degree-one sections with
  \(\lambda=-n_i\), \(\sum n_i=\mu\), and the reduced-component/corner
  information above;
* D-type dicriticals have generic \(e_j=\lambda_j\in[1,\mu-1]\) under the
  strict finite-value budget, with the stated Riemann--Hurwitz sum;
* all finite-P atypicality not visible in the product high-Q ends is in the
  Q-bounded region.

The genus \(g\ge2\) clause is conditional on the Kaliman irreducible-fibre
target reduction and FRIEDLAND99-C52; it is not an unrestricted source
hypothesis because that reduction changes the target/source degree frame.

R4 (“the fibrewise time is regular on the plane”) is not a new consequence:
when a rational primitive R exists, regularity is essentially the polynomial
mate condition itself (up to adding (h(P))).  It is the remaining
source-faithful input, not an established independent obstruction.

The statement in the author packet that the P-only invariant is “exactly
(N1)--(N4) plus Le--Weber equisingularity” and is already satisfied by
\(P_{3,2}\) should be deleted or narrowed.  The packet itself notes that the
atypical value of \(P_{b,m}\) lies at its pole end and that the Le--Weber
corollary excludes it.  What \(P_{b,m}\) refutes is the N1--N4 / generic
ledger-only route, not every Le--Weber infinity condition.

## Exact source-sector conclusion

No actual Keller source sector is removed by this packet.  Theorem E rules out
the abstract boundary profile having a P-pole dicritical of degree (>1),
but it does not produce or exclude a complete Keller source.  The family
\(P_{b,m}\) is P-only and has no polynomial mate; it is not an actual Keller
pair.  The localized Keller and non-Keller examples are deliberately outside
the plane-Keller producer.  Thus the packet supplies necessary structural
conditions and a P-only falsification of an overbroad ledger argument, not a
source exclusion or JC2 proof.

## Conditional suffix and reopening condition

After the stated repairs, the surviving suffix is the joint problem: prove an
incompatibility between the pole-section/corner tree, the resonance ledger,
and plane regularity of the fibrewise time, or construct a genuine polynomial
counterexample.  Reopen the section theorem only if the component-correspondence
lemma fails for a non-normal compactification, if D2 is unavailable in the
chosen frame, or if a boundary component with finite target value survives in
the high-Q tube.  Reopen Proposition D only if the generic-fibre constant
field is not C(P); the displayed irreducible parametrisation rules that out.

## Evidence limits and unnecessary dependencies

The finite scripts and the independent oracle do not certify the topology,
Riemann extension, properness, or universal tree statements.  Le--Weber's
Main Theorem is unnecessary for Theorem E; only its minimal compactification
geometry and canonical-divisor proposition are relevant to E.2/A.1.  R30 is
an equivalent local time-order adapter, not an additional proof of the
section theorem.  No gate, Lean run, commit, or promotion was performed.
