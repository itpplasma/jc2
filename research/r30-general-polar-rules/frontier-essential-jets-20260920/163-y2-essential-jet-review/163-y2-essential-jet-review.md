# Independent review 163: exact essential-jet depth and polynomial shadows

20 September 2026. Fresh Luna Max review of
`frontier-essential-jets-20260920/01-exact-jet-depth-and-polynomial-shadows.md`
and the concurrent Astra note
`frontier-survivor-gluing-20260919/156-astra-essential-jet-contraction-author.md`.
Observed current main was `38f93c9b`. The review reconstructs Theorems 1--2,
the weight/divisibility/averaging steps, beta moments, coherence, the
nonpositive-jet contraction, and the scope of the positive-essential control.

## Verdict

**PASS WITH SCOPE after a local proof repair.** Theorem 1 and Theorem 2 are
correct at their stated all-parameter scope. The proof of the divisibility
equivalence (9) should explicitly invoke the invariant-ring argument described
below; without that sentence, the implication from divisibility in
(\mathbb C[x,y]) to divisibility in (\mathbb C[b]) is under-justified.

The Astra nonpositive-jet contraction is correct under the supplied finite
Laurent normal-form hypotheses. Its associated-graded paragraph is not
promoted: the filtration and the symbol (T) are not defined in the note.
The positive-essential control remains a non-Keller compatibility control,
not an exclusion theorem.

## Frozen input hashes

```text
01-exact-jet-depth-and-polynomial-shadows.md
  fb660be8029047dbcbaaac607762c3e187f8784acfdf212a077fc3d4de556494
156-astra-essential-jet-contraction-author.md
  35a95cabe4a50e0829233ed0962e916c6bcd8f16544e7dcd498cdfab46c79727
```

No repository checker is supplied for these proofs. Independent exact spot
checks were performed with SymPy for small ((r,s,k)), yielding the stated
degrees and nonzero constants, and for the displayed positive-essential map;
these checks are not a universal proof or a replacement for the written
arguments.

## Theorem 1 audit: finite degree threshold

Let (D=\deg P) and (H=J(P,T)-1). If (H\ne0) and
(H\in(P-p)^k\mathbb C[x,y]), then

\[
\deg H\ge kD,
\qquad
\deg H=\deg J(P,T)\le D+\deg T-2.
\]

The equality in the second display is valid because a nonzero (H) divisible
by ((P-p)^k) has degree at least (D\), so the subtraction of (1) cannot
alter the top degree. Hence

\[
\deg T\ge(k-1)D+2.
\]

If degrees (d_k) were uniformly bounded, choose (kD>D+d-2); a solution of
degree at most (d) at that depth must have (H=0). Conversely an exact
mate solves every depth. This proves the equivalence, including (D=1),
without compactness or an unstated stabilization theorem.

The endpoint interpretation is correctly limited: a Keller mate bounds all
(d_k), but an endpoint has not been shown to make (d_k) diverge.

## Theorem 2 audit: arbitrary (P=x^r y^s-y)

Put (a=x^r y^{s-1}), (g=\gcd(r,s-1)),
(r=gr'), (s-1=gs'), and give (x,y) weights (s-1,-r). Then (P)
has weight (-r), (J(P,-)) lowers weight by (s-1), and the weight-(0)
part of a solution comes only from the weight-((s-1)) part of (T). The
nonnegative monomials of that weight are exactly

\[
x^{1+r'n}y^{s'n}=x b^n,
\qquad b=x^{r'}y^{s'}, n\ge0.
\]

Projection cannot increase total degree. Direct differentiation gives

\[
J(P,xf(a))=(1-sa)f+r a(1-a)f'=:Lf,
\]

and

\[
L(a^n)=(1+rn)a^n-(s+rn)a^{n+1}.
\]

With (alpha=1/r), (eta=(s-1)/r), the normalized beta moments

\[
\Lambda(a^n)=\frac{(\alpha)_n}{(\alpha+\beta)_n}
\]

satisfy (Lambda(Lf)=0) and (Lambda(1)=1). Thus (Lf=1) has no
polynomial solution.

### Divisibility and averaging repair

For (H\in\mathbb C[b]), the required equivalence is

\[
P^k\mid H(b)
\Longleftrightarrow
b^{\lceil k/s'\rceil}(b^g-1)^k\mid H(b)
\quad\text{in }\mathbb C[b].
\]

The (y^k) part is read from the monomial (y)-orders (s'n), and
(b^g-1) is coprime to (b). The missing sentence is why divisibility in
(\mathbb C[x,y]) stays in (\mathbb C[b]): the primitive monomial (b)
has (gcd(r',s')=1), and the one-dimensional torus preserving (b) has
invariant ring exactly (\mathbb C[b]). If (H(b)=A(b)q(x,y)) in
(\mathbb C[x,y]), then the quotient (q=H/A) is invariant under that
torus, hence (q\in\mathbb C[b]). This repairs the only load-bearing
divisibility omission.

The ideal is preserved by (b\mapsto\zeta b), (zeta^g=1), and (L_g) is
equivariant. Averaging therefore leaves (f_0=h(a)) without increasing
degree. The ceiling identity

\[
\left\lceil\frac{\lceil k/s'\rceil}{g}\right\rceil
 =\left\lceil\frac{k}{s-1}\right\rceil
\]

gives the claimed (a)-divisibility with
(ell_k=\lceil k/(s-1)\rceil).

### Sharp lower and upper bounds

For (n=\deg h), (Lh) has degree (n+1) with nonzero leading
coefficient (-(s+rn)). Since (Lh-1\ne0), divisibility by
(a^{\ell_k}(a-1)^k) forces (n+1\ge\ell_k+k). This yields

\[
\deg T\ge1+(r+s-1)(k+\ell_k-1).
\]

The image of (L) on degrees at most (n_k=k+\ell_k-1) is exactly the
kernel of (Lambda) in degrees at most (n_k+1): injectivity follows from
the leading coefficient, and dimensions agree. With

\[
C_k=-1/\Lambda\bigl(a^{\ell_k}(a-1)^k\bigr),
\]

the equation (Lf_k=1+C_ka^{\ell_k}(a-1)^k) has a unique degree-(n_k)
solution. Substitution gives

\[
J(P,xf_k(a))-1
 =C_k x^{r\ell_k}y^{(s-1)\ell_k-k}P^k,
\]

with nonnegative (y)-exponent. The lower and upper bounds therefore match.

### Coherence

The CRT check is valid. Modulo (a^{\ell_k}), the diagonal coefficients of
(L) are (1+ri); modulo ((a-1)^k), they are (1-s-ri). None vanishes.
Thus (L) is invertible modulo (D_k=a^{\ell_k}(a-1)^k). Since
(D_k\mid D_{k+1}), the difference (f_{k+1}-f_k) is divisible by (D_k),
and the displayed (Q_k) satisfy (Q_{k+1}-Q_k\in P^kB). The coherent
formal shadow has no polynomial limit because the exact-mate obstruction
already proved (Lf=1) impossible.

## Astra nonpositive-jet contraction

For the finite Laurent normal form

\[
x=z^{-m},\qquad y=\phi(z)+z^{m+e}w,
\]

if (P,Q\in A_v) have nonnegative (z)-valuation, every negative-power
coefficient vanishes identically in (w) before specialization. Hence

\[
\rho_0(A_v)\subseteq \mathbb C[z]\cap
\mathbb C[z^{-m},\phi(z)].
\]

If (phi\in\mathbb C[z^{-1}]), the right-hand ring lies in
(\mathbb C[z^{-1}]), so the intersection is (mathbb C). The polynomial
curve
(\gamma(t)=(t^m,\phi(t^{-1}))) is nonconstant and has first derivative
component (m\ne0) at (t=1). If both (P\circ\gamma) and (Q\circ\gamma)
are constant, the chain rule contradicts the nonzero constant Jacobian.
This theorem is correct under the stated chart and regularity hypotheses.

Combining it with the finite Laurent range (r<m+e) and (c_m=0) gives a
positive exponent (0<r<m+e), (r\ne m), whenever the nonpositive case is
excluded. That conclusion depends on the normal-form/exactness inputs; it is
not an independent endpoint theorem.

## Astra auxiliary mechanisms and positive-essential control

The associated-graded paragraph is not independently promotable: (T) and
the valuation filtration are not defined, so the displayed graded
presentation is at most a repair target. The completed identity

\[
x^{-1}=G\sum_{j\ge0}(-R/c)^j
\]

does correctly show, once (R=x^ey-c) is defined, that a completed unit does
not imply a polynomial source unit.

The polar-primitive membership condition is a compatibility condition, not an
exclusion. The positive-essential example is deliberately non-Keller. Direct
recomputation confirms

\[
J(x^3y-x,\ y^4(x^3y-x)-y)
 =(1-3x^2y)(1-4y^3P),
\]

and the composition through ((P,y)) and then ((P,Q)) has generic degree
(3\cdot4=12). The displayed (E_A,E_B,E_C) expansions are compatible with
the equations: (E_A) has (x=z^{-1}), (y=z^2+z^3P); (E_B) starts
(x=-z^3-Qz^4+O(z^8)); and (E_C) starts
(x=z+\frac12z^6+\frac12Qz^8+O(z^{11})). The retained curve
(x^2y=1) has (P=0,Q=-x^{-2}) and ends on (E_A).

These checks establish only a compatibility control. They do not show that
positive essential jets are impossible for a Keller pair, and they do not
prove the desired contraction

\[
J(P,Q)=1\Longrightarrow\rho_{0,E}(\mathbb C[P,Q])=\mathbb C.
\]

## First unsupported bridge and nonclaims

The first global gap remains

\[
\text{actual retained/missing endpoint}
\Longrightarrow
\sup_k d_k(P,P(q))=\infty,
\]

or, in the jet language, a Keller-specific exclusion of all surviving
positive-essential classes. Neither Theorem 1 nor Theorem 2 supplies this
endpoint adapter. No endpoint-implies-growth theorem, source-uniform
nonvanishing, polynomial Keller counterexample, or JC2 conclusion follows.

No PLAN, proof graph, or frozen file was modified.
