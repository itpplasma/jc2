# D0-12: all-root, all-degree obstruction to ramified polynomial repair

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, continuing the user-assigned D0 lane.
Novelty: NOVELTY-UNRESOLVED; no historical priority claim.
No polynomial Keller counterexample or unrestricted JC2 proof is claimed.

Initial live main in this continuation:
`1301534c0c05c21ef4069a14b618a2baed319dfa`.
Checkpoint/pre-write main:
`a33366bfbadf4702cc4ad25a535e3544552613f8`.
The intervening comparison and changed PLAN were read. No D0 source or review
changed. Repository integration is performed in the present handoff; the exact remote
commit SHA is recorded in the integration note. No independent review is claimed.

## 0. Contract and genuinely changed construction

SOURCE: the commutative surface ring

    R_n = C[u,q,r]/(q^n-u-u^2 r),  n>=2,
    {u,q}=u^2, {u,r}=n q^(n-1), {q,r}=1+2ur.

D0/06 excludes quasi-finite pole repair. Here the attempted repair is NOT
quasi-finite: it contracts entire affine curves. Thus that earlier theorem
does not reject this mechanism, and is not used to prove the result below.

For a nonconstant b in C[u] with b(0)=1, define the polynomial morphism

    psi_b(u,q,r) = (u,v,s),
    v=b(u)q,
    s=b(u)^n r + (b(u)^n-1)/u.                         (1)

The quotient in (1) is a polynomial, including at u=0. It obeys

    v^n=u+u^2s.

For u!=0, v=bq is a birational change of field coordinates; no global
polynomial inverse is asserted. Every curve u=alpha at a root alpha of b
is contracted to (alpha,0,-1/alpha). The Jacobian/Poisson factor is

    {psi_b^*H,psi_b^*K}=b(u) psi_b^*{H,K}.             (2)

This follows on u!=0 from the tensor u^2 partial_u wedge partial_q,
and everywhere by polynomial identity. Also psi_b composed with psi_c is
psi_(bc). Arbitrary finite chains of these ramified modifications therefore
remain in the family; their degrees and root multiplicities are unrestricted.

CONSTRUCTION: pull back a monic coordinate through psi_b, then seek an
unrestricted rational/polynomial mate, NOT necessarily another pullback.
The coefficient b can have arbitrarily many roots with arbitrarily high
multiplicity. These are precisely cases left outside D0/08's multiplicity
bounds and D0/09's at-most-n-distinct-root critical-point argument.

NEW OBJECT: the leading p=infinity coefficient of a residue of the ACTUAL
canonical time form at a contracted curve. It is a scalar multiple of

    nu_b = u^(2/n-2) du / b(u).                        (3)

The exponent is independent of the monic degree. At least one finite,
nonzero root of b has a nonzero residue of (3), on a local algebraic branch.
Lower coefficients of the chosen coordinate cannot change that leading
residue coefficient.

INPUTS: the exact surface/decoder of D0/04. The reciprocal lemma below is
an elementary rederivation of the rational lemma used in U4 and D0/03.
The proof does NOT consume D0/07's parameter-onset theorem, D0/08, any
unreviewed finite-symmetry statement, or a universal RNS/source adapter.

CONSUMER: the R_n bracket-one producer loses this whole ramified-repair
family, at AUTHOR-PROOF scope. All A0/B0/C0/E universal parents stay open.

## 1. Quantified theorem

Let n>=2, M>=1, a in C*, and choose arbitrary polynomials h_(j,i)(u).
In a second copy of R_n, with coordinates u,v,s, put

    H = a*s^M + sum_(j=0)^(M-1) sum_(i=0)^(n-1)
                    h_(j,i)(u) v^i s^j.              (4)

Let b be ANY nonconstant polynomial with b(0)=1. Define the literal source
polynomial F=psi_b^*H using (1), with its polynomial quotient expanded.

THEOREM RM. There is no G in Frac(R_n) with

    {F,G}=kappa,  kappa in C*.

There is no bound on n, M, deg b, the number or multiplicities of roots of b,
the coefficient degrees of H, or the mate. In particular the native
polynomial F(phi_n)/n has no rational Jacobian mate in C(x,y).

The scalar-leading monic condition in (4) is a real hypothesis. The result
does not assert that arbitrary coordinates of R_n can be put in this form.
For b=1 the residue proof here has no finite root to use; that case belongs
to the separately authored monic theorem D0/07 and is not silently included.

## 2. Rational reciprocal lemma

LEMMA 1. If a nonzero polynomial R(z) has at least two distinct roots,
the rational differential dz/R(z) is not exact in C(z).

Proof. A simple root has a nonzero residue. Otherwise write the distinct
roots with multiplicities m_1,...,m_l>=2, l>=2, and D=sum m_i.
If W'=1/R, then W has exactly poles of orders m_i-1 at those roots and
no other finite poles. At infinity its polynomial part is constant, and
W-W(infinity) has zero order D-1. But its rational-map degree is the total
finite pole order D-l, smaller than D-1. A nonconstant rational function
cannot have a zero of order exceeding its degree. Contradiction. QED.

This is a characteristic-zero statement. The one-root case is a mandatory
negative control: dz/z^m is exact for m>=2.

## 3. A finite nonzero-root residue cannot disappear

LEMMA 2. For every n>=2 and nonconstant b with b(0)=1, some root alpha
of b has a nonzero residue of nu_b in (3), on a local branch of u^(1/n).
All roots alpha of b are nonzero.

Proof. Substitute u=z^n. The pullback becomes the rational differential

    rho_b = n z^(1-n) dz / b(z^n).                    (5)

It has no pole at infinity: its coefficient has degree
1-n-n deg b <= -3. Its possible finite poles are z=0 and the roots of
b(z^n).

If n=2, Res_0 rho_b=2 because b(0)=1. The sum of all residues on P^1
is zero, so a root of b(z^2) has nonzero residue.

If n>2, expand 1/b(z^n) at zero. Its exponents are nj, j>=0. A residue
would require 1-n+nj=-1, or nj=n-2, impossible. Thus Res_0 rho_b=0.
If every root of b(z^n) also had zero residue, rho_b would be an exact
rational differential: this follows directly by partial fractions, since
no simple-pole terms remain. But its denominator, up to the nonzero scalar,
is

    z^(n-1)b(z^n),

a polynomial with at least two distinct roots. Lemma 1 rules out exactness.
This proves a nonzero residue away from z=0 in all cases.

The map z->u=z^n is unramified at these nonzero roots. Therefore this
nonzero residue is the residue of (3) on a local algebraic branch at a
nonzero root alpha of b. Changing the chosen root u^(1/n) only multiplies
(3) by a nonzero root of unity, so the nonvanishing is unaffected. QED.

For a root alpha of b of multiplicity k, the decisive residue is the finite
algebraic expression

    1/(k-1)! * (d/du)^(k-1)
      [u^(2/n-2)/(b(u)/(u-alpha)^k)] at u=alpha.        (6)

The proof above guarantees that not all these expressions vanish. It is
not an unbounded CAS search, and it does not assume roots are simple.

## 4. Actual generic fiber and time form

Put p=F. In the actual field C(u,v)=C(u,q), set N=nM and

    H0(u,v) = a(v^n-u)^M
      + sum_(j<M,i<n) h_(j,i)(u) u^(2M-2j) v^i(v^n-u)^j,
    K(u,v,p)=H0(u,v)-p u^(2M).                         (7)

The polynomial H0 has degree N in v and leading coefficient a; every term
in the sum has v-degree at most N-1. Equation (7) is the generic F-fiber,
not an auxiliary leading equation.

On u b!=0, the source tensor in coordinates u,v is

    b(u)u^2 partial_u wedge partial_v.

Consequently a rational bracket mate would give, on the generic fiber,

    dG=-kappa eta,
    eta= u^(2M-2) du / [b(u) K_v].                     (8)

Indeed at fixed F one has dG/du=-{F,G}/[b u^2 F_v], and
F_v=K_v/u^(2M). The sign is irrelevant to nonvanishing but is fixed here.

Fix a root alpha of b furnished by Lemma 2. Since alpha!=0, K(alpha,v,p)
is a degree-N polynomial with scalar leading coefficient a and with p
appearing only as the nonzero constant term -p alpha^(2M). It is separable
over C(p): a common root with its derivative would make p one of finitely
many constant critical values. Thus on the generic fiber the N points over
u=alpha are unramified for the u-projection, and K_v is a unit locally.
These are legitimate places of its smooth projective normalization, even
though they need not lie on the original affine source after psi_b.

Every rational exact differential has zero residue at EVERY such place.
We now prove that the residues of eta at these places are not all zero.

## 5. The leading p-coefficient is an exact residue obstruction

Make the algebraic constant-field substitution p=t^(-N). In a neighborhood
of u=alpha choose a local analytic/formal branch of u^(2/n), which exists
because alpha!=0. The N roots of the FULL equation (7) have expansions

    v=t^(-1) V(t,u),
    V(0,u)=zeta a^(-1/N)u^(2/n),  zeta^N=1,            (9)

with V in C[[u-alpha,t]] and V(0,alpha)!=0.

Proof of this precise expansion: multiply K(u,t^(-1)V,t^(-N)) by t^N.
The t=0 equation is a V^N=u^(2M), and its derivative in V is a nonzero
unit at the selected root. Formal implicit recursion gives (9). No
assertion of polynomial termination is made or used.

The derivative in (8) therefore satisfies

    K_v = t^(1-N)[N a V(0,u)^(N-1)+O(t)],

where the bracketed leading coefficient is a unit at u=alpha. Hence

    eta = (zeta a^(-1/N)/N) t^(N-1)
                   [u^(2/n-2) du/b(u)] + O(t^N).     (10)

In (10) the coefficients of the remainder have u-pole order bounded by
ord_alpha(b). This uniform bound matters: K_v after factoring t^(1-N)
is a unit in C[[u-alpha,t]], and b is fixed. Residue extraction therefore
commutes with this t-expansion. It is not an illicit interchange of an
unbounded principal-part series and an infinite limit.

Taking the actual residue at the branch (9) gives

    Res eta = (zeta a^(-1/N)/N) t^(N-1) Res_alpha nu_b
                     + O(t^N).                       (11)

Its leading coefficient is nonzero by Lemma 2. Thus the residue, an
algebraic function of p, is not identically zero. If eta were dG, its
residue would remain zero under every algebraic constant-field extension,
contradicting (11). This proves Theorem RM.

The use of p=infinity is coefficient extraction from the actual generic
curve and its actual residue. It is not a finite-jet candidate being
promoted to a rational or polynomial mate. Geometric connectedness after
constant-field extension is unnecessary: an exact differential restricts
to an exact differential on each component and still has zero residues.

## 6. Complete original-plane adapter

Use the original finite polynomials

    D=1+x^n y, u=x^n, q=xD,
    r=sum_(j=1)^n binom(n,j) x^(n(j-1))y^j.

They obey q^n=u+u^2r and the decoder identity

    J_xy(A(phi_n)/n,B(phi_n))={A,B}(phi_n).

The extension L=C(x,y) over K=phi_n^*Frac(R_n) has degree n and is
separable. The native derivation for P=F(phi_n)/n restricts to X_F on K.
If an arbitrary rational native Q satisfied J(P,Q)=kappa, then
(1/n)Tr_(L/K)(Q) would satisfy the same equation in K, because field trace
commutes with derivations in a finite separable characteristic-zero extension.
This would contradict Theorem RM. Polynomial regularity of the trace is
not assumed. All native polynomials are obtained from the finite sum above
and (1), not by evaluating a rational formula at a forbidden denominator.

## 7. Controls, scope, and independent Luna obligations

Mandatory controls:

- n=2 in Lemma 2 must use its nonzero residue at zero and the global residue
  sum. The n>2 zero-residue argument does NOT apply to n=2.
- b=1 has no contracted finite root. This proof deliberately does not apply.
- The one-root reciprocal control dz/z^m is exact for m>=2.
- Multiple roots of b are allowed: evaluate (6), not just 1/b'(alpha).
- A polar rational function on the target need not become regular after
  psi_b; this map contracts curves and is outside the quasi-finite theorem.
- Exactness of eta would imply zero residues even at places MISSING from
  the original affine source; discarding these places destroys the proof.

Finite fresh-Luna obligations:

1. Independently verify (1), (2), the composition law, and the contraction
   of u=alpha. Inspect the polynomial quotient at u=0.
2. Rebuild Lemmas 1 and 2, checking all poles at zero and infinity and the
   transformation of local residues under u=z^n.
3. Derive (7)--(8) from the original bracket and full h-normal form. Keep
   every lower coefficient and confirm the scalar highest-v coefficient.
4. Rebuild (9)--(11), especially the bounded u-pole order that licenses
   coefficientwise residue extraction and the extension of actual places.
5. Recheck the finite native decoder and rational trace adapter. Do not
   infer that a rational field change is a polynomial automorphism.
6. Test simple b, repeated b=(1-u)^k, and b=(1-u^(n+1)/c)^k; compare a
   separately derived local residue with (6). Test b=1 as an out-of-scope
   mutation. These are replay requests, not executed receipts.

FIRST REMAINING GAP: arbitrary regular coordinates in R_n need not be a
monic-r coordinate pulled through any psi_b. Neither arbitrary leading
coefficients nor every nonlinear transverse coefficient lattice is covered.
No bracket-one pair and no universal reduction to this family is supplied.

Actually performed: written algebra, live GitHub reads/comparisons, and
repository integration through the authorized GitHub connector. NOT performed:
mathematical CAS, repository gate, Lean, or independent review. New results
remain AUTHOR-PROOF.
