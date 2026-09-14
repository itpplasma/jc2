# H2(i): uniform family r-collapse from the first nonzero Jacobian weight

Reviewed 14 September (Claude Opus, independent, read-only, own oracle of 128 checks from the definitions at (2,3) and at m = 2, 3, 4, 5, 7; log `controller-uniform/reviews/h2i-family-astra-opusreview.md`): PASS at scope: an AUTHOR PROOF of the section-3 theorem for every m >= 1 and every squarefree cubic M, and of the assembled r-collapse deg_r F = m in the sheared d=4 chart under the audited inputs (H1) F = A^m + E with the seven-parameter A and deg_w E <= 3m-4, (H2) G = P_n + sum lambda_k P_k, (H3) J = -kappa (r+w), kappa != 0, gcd(m,n) = 1; the companion cone reduction (Lemmas 2.1-2.2, Theorems 2.3, 3.1) re-derived line by line; every hostile control survives (the n = 5 witness has e = b = f = 0 and satisfies the conclusion; the Jacobian-zero compositions have kappa = 0 and (3) reads 0 = 0; the Abhyankar pair has a nonconstant source; the repeated-root M = -v^3 is where the theorem correctly does not bite); the proof is n-independent beyond gcd(m,n) = 1 and covers every coprime (m,n) with m >= 2, re-proving the audited m = 2 and (3,4), (3,5) cases. Status after review: PROVED HERE at scope (A3 of the B16 skeleton closed on paper). JC2 remains OPEN.

14 September 2026, Astra, packet A3. **AUTHOR PROOF, unreviewed:** the
squarefree-face lemma is proved below for every m, and gives the requested
family r-collapse together with the frozen Opus cone proof. This is an
assembled proof candidate, with no project promotion. JC2 remains OPEN.
Reader: the controller and an independent referee.
Worktree base: `d6883b41af63b291b48a503fb146008ed0913fa9`.
Frozen complementary input: Opus commit
`85cc0737d850a42f89f684f9aec7c629c5a95a8c`,
`h2i-rcollapse-family-opus-20260914.md`, SHA256
`5f7e39369048f93cbaf2d9bdd565d79f2ae89a50cd8eedad2a86b4d844d62aa7`.
Its complete cone proof is incorporated as a proof dependency, at its
AUTHOR PROOF, unreviewed status. This packet supplies its missing Lemma P.

## Working packet

```text
TERMINAL CLAIM: for every integer j >= 2, m=2j+1, n=3j+1, every full
  shifted descended d=4 chart pair with the prescribed top forms and
  J(F,G)=-kappa(r+w), kappa != 0, has deg_r F=m.
ESTABLISHED: audited literal root and remainder spaces, uniform-chart-
  reduction-and-n5-witness.md sections 1, 2 and Complete remainder
  structure; chart shear, chart-system-m3-reduction.md P5; descent ring,
  h4-uniform-descent-support-opus-20260914.md Theorem 3; Opus's frozen
  AUTHOR PROOF cone reduction, Theorem 3.1 and Corollary 3.2.
FIRST GAP: none found inside the A3 candidate. Section 3 supplies the
  missing squarefree-face step; section 4 uses the supplied cone proof,
  retaining its unreviewed status and spelling out its infinity endpoint.
FALSIFIER: a rational solution of that source equation at any of the
  three squarefree weights, or a failure of the finite subtraction
  argument; no special remainder shape or nonconstant-digit assumption.
FORBIDDEN INFERENCES: the cut table generalizes; discarding resonances;
  reusing literal descent slices after shear; using collapse's endgame;
  using the first proper term alone or a fixed-j computation as proof.
CHECK: check_h2i_rcollapse_family_astra.py, independent reconstruction
  at (5,7), (7,10), exact source operators and every named control.
```

## 1. Prediction before computation

Give r,w weights a,b and put r=s^a, w=s^b v, D=a+3b. Suppose
`F=s^(mD) M(v)^m + lower weights`, with M a squarefree cubic.
For `U=F^(1/m)` expanded in decreasing s-degree, all coefficients lie
in C(v): U starts with s^D M. If a coefficient s^q phi(v) of G after
higher layers have been subtracted has zero leading Jacobian with F,
then `D M phi' - q M' phi=0`. Squarefreeness predicts
`q=kD, phi=c M^k`, k an integer. Subtract the COMPLETE c U^k,
including negative k; its Jacobian with F is zero.

For a>b the first nonzero source has weight a. Thus the finite
subtraction should reach q*=2a+b-mD and force

    (m/a) M^(m-1) (D M phi' - q* M' phi) = -kappa.

The predicted pole bound is `phi=R/M^(m-1)`, R polynomial, giving

    D M R' - (a-2b) M' R = -a*kappa/m.                 (S)

At (a,b)=(3,2),(2,1),(3,1), respectively, the coefficient a-2b
equals -1,0,1 and D equals 9,5,6. I predict (S) has no polynomial R
when kappa != 0. The argument would control all remainder digits and
all lower modes by treating the full G in a rational weight completion.
It requires neither a lower bound on wt(E) nor the first-tail l=2 term.

Outcome of the initial check: the source matrices at m=5 have ranks
12/13, 11/12, 12/13 before/after adjoining the constant source column;
at m=7 these are 18/19, 17/18, 18/19. All six predicted obstructions
held. With the repeated-root control M=-v^3, all six source equations
instead have a rational solution, as squarefreeness requires.
One separate counting prediction failed: the m=7 remainder dimension
was predicted to be 300. Original-coordinate substitution gives 351
ambient coefficients and descent rank 57, hence dimension 294; the
explicit slice basis independently has rank and cardinality 294.

## 2. Literal data and transport of the whole remainder space

Use the invertible normalization c=lambda_0=1 of
`uniform-chart-reduction-and-n5-witness.md` section 1. Its audited root
projection and high-row lemmas give, in literal coordinates (r,u),

    A_lit=r(r-u)^3-u^2+a_lit(ru^2+u)+b_lit r^2u+d_lit ru
          +e_lit r^3+f_lit r^2+g_lit r+h_lit,
    F=A_lit^m+E_lit,   G=P_n+sum_(k=0)^(n-1) lambda_k P_k,
    P_k=[F^(k/m)]_(u,+),   lambda_k in C.

With u=w+r, direct expansion gives

    A=-rw^3+(ar-1)w^2+(br^2+dr+a)w+er^3+fr^2+gr+h,
    (a,b,d,e,f,g,h)=(a_lit,b_lit+2a_lit,d_lit-2,
      e_lit+b_lit+a_lit,f_lit+d_lit-1,g_lit+a_lit,h_lit).

This is an invertible triangular relabeling, as required by
`chart-system-m3-reduction.md` P5. The Jacobian becomes -kappa(r+w).
The shear commutes with polynomial root projection: polynomial u-parts
stay polynomial, and u^-ell becomes w^-ell(1+r/w)^-ell, which has
strictly negative w-degree for ell>0. Each new coefficient receives
only finitely many old negative coefficients. Thus all P_k and their
unchanged constants lambda_k are transported as well.
The descent ring of `h4-uniform-descent-support-opus-20260914.md`
Theorem 3 becomes exactly

    C[r, 1+r(w+r), (w+r)(1+r(w+r)), (w+r)^2(1+r(w+r))].

The COMPLETE literal E-space, from the audited uniform-chart note's
section "Complete remainder structure", has the following basis.
Put B=3m-4 and T=4m-1. For ell>=0 take
`r^ell(ru)^d`, 0<=d<=min(B,floor((T-ell)/2)); for h>0 take
`u^h(1+ru)^ceil(h/2)(ru)^d`, where
`0<=d<=min(B-h,floor((T-h)/2))-ceil(h/2)`.
Its shifted space is the image of EVERY basis element under u=w+r.
The inverse u-r recovers the original space, with every coefficient
and zero stratum retained. Expansion of each monomial proves
deg_w E<=3m-4 and deg_total E<=4m-1 after this shear.

There is a counting discrepancy in the incoming Sonnet face-data note
section 3. Independent original-coordinate substitution gives:

| m | ambient E monomials | independent descent constraints | dim E | dim(A,E) |
|---|---:|---:|---:|---:|
| 3 | 57 | 7 | 50 | 57 |
| 5 | 174 | 26 | 148 | 155 |
| 7 | 351 | 57 | 294 | 301 |

The oracle substitutes each monomial by
`r^i u^j=sum_l binom(i,l)(-1)^(i-l) x^l y^(i+2l-j)` and kills the
negative y-powers, then compares its kernel with the displayed basis.
The counts 174 and 351 enumerate ambient monomials before descent.
For example E_lit=u obeys the support bounds but becomes 1/y; it is
not descended. The audited m=3 count is 7+19+31=57 for (A,B1,B0),
so E has dimension 19+31=50. This counting correction is independent
of the new theorem, which allows arbitrary lower coefficients.

## 3. A source-weight obstruction controlling the complete remainder

**Theorem (squarefree-face exclusion).** Fix positive integer weights
(a,b) in {(3,2),(2,1),(3,1)}, D=a+3b, an integer m>=1, and a squarefree
cubic M in C[v]. There are no polynomials F,G in C[r,w] such that

    F(s^a,s^b v)=s^(mD) M(v)^m + terms of smaller s-degree,
    J_(r,w)(F,G)=-kappa(r+w),  kappa in C*.

There is no assumption on the other coefficients of F or G in this
theorem. In particular it imposes no bound on the number of remainder
digits and no restrictions on lower projection modes.

**Proof.** Work in the field K=C(v)((s^-1)); its elements have a finite
upper s-degree. The substitutions of F,G belong to K. Write

    U=s^D M (1+Z)^(1/m),   Z=F/(s^(mD)M^m)-1 in s^-1 C(v)[[s^-1]].

The binomial series defines U in K, U^m=F, and U^k in K for EVERY
integer k. Each coefficient is rational in v, since a fixed s-degree
uses finitely many powers of Z. Differentiation in s and v is defined
coefficientwise and satisfies the product rule, so J_(s,v)(F,U^k)=0.
U is an auxiliary root in the weight completion; A remains the
polynomial part of the root at w=infinity. The argument starts from
the ACTUAL polynomial G, so all its lower modes enter automatically.
This completion is used to obtain a necessary identity; it asserts
neither polynomial descent nor an inverse map.

The coordinate Jacobian is a s^(a+b-1), so the actual source is

    J_(s,v)(F,G)=-a*kappa(s^(2a+b-1)+s^(a+2b-1)v).           (1)

Since a>b, its highest s-degree is 2a+b-1 and its angular coefficient
is the nonzero constant -a*kappa. Put q*=2a+b-mD. Suppose V in K is
G minus finitely many constant multiples of complete powers U^k,
and its largest s-degree is q>q*. If its leading coefficient is
phi(v)!=0, the coefficient at s^(mD+q-1) of its Jacobian with F is

    m M^(m-1)(D M phi' - q M' phi).                       (2)

It must vanish by (1); products involving a smaller degree of F or V
have smaller degree and do not enter (2). At a simple root z of M,
the logarithmic derivative identity D phi'/phi=q M'/M gives
ord_z(phi)=q/D. This is an integer, so q=kD for some integer k.
Dividing phi by M^k now gives a rational function with derivative zero,
hence phi=c M^k, c in C*. Subtract c U^k. The largest s-degree strictly
decreases and the complete Jacobian is unchanged.

Only finitely many integers lie between deg_s G and q*. Thus these
subtractions terminate with V of degree <=q*. Include phi=0 if its
q* coefficient is absent. Extracting s^(2a+b-1) in (1) gives

    M^(m-1)(D M phi' - q* M' phi)=-a*kappa/m.             (3)

All resonances encountered, including negative k and k=0, have been
subtracted as exact commuting series. They were never set to zero.
This is the step that continues past the Opus tail window q>-D.

We next bound the poles of the rational phi solving (3). At a finite
point where M!=0, a pole of phi of order t>=1 gives an uncanceled pole
of order t+1 in (3), from phi'; thus no such pole exists. At a simple
root z of M, write phi=c(v-z)^(-t)+lower pole order. The leading
coefficient inside the bracket is

    -(Dt+q*) M'(z)c (v-z)^(-t).

If t>=m, then Dt+q*=D(t-m)+2a+b>0, and multiplication by M^(m-1)
still leaves a pole. Hence every finite pole has order <=m-1.
Consequently R=M^(m-1)phi is a polynomial, and (3) becomes (S).

Let R!=0 have degree d>=0 and leading coefficient u. If M has leading
coefficient ell!=0, the coefficient of v^(d+2) on the left of (S) is

    ell*u*(D d-3(a-2b)).                                (4)

At (3,2) this factor is 9d+3, never zero; at (3,1) it is 6d-3,
never zero for an integer d>=0. The left side then has degree d+2>=2,
contradicting the nonzero constant right side. At (2,1), (S) reads
5 M R'=-2*kappa/m, also impossible for a cubic M: a constant R gives
zero, and every other R gives a nonconstant multiple of M. R=0 gives
zero in all cases. This proves the theorem. QED.

The valuation invariant is the class of the first source coefficient
in the vector-space quotient
`C[v] / {D M R'-(a-2b)M'R : R in C[v]}`. The complete resonant
subtractions remove every higher layer before that class is read.
The nonzero constant class at these three weights depends on M and
the corner weight alone, independently of the lower digits of F and G.

The repeated-root control is explicit: for M=-v^3,
phi=(-1)^m*kappa*v^(1-3m)/(5m) solves (3). Its pole order exceeds the
squarefree bound. Thus the theorem does not exclude the repeated
cubic faces that remain when e=b=f=0.

## 4. Assembly with the supplied cone proof

We use exactly the following consequences of the frozen companion's
Theorem 2.3 and Theorem 3.1. Set

    r_A=min(3/2 if e!=0, 2 if b!=0, 3 if f!=0),
    rho=max_(r^i w^k in E, i>m) (i-m)/(3m-k),

with an empty maximum zero and an empty minimum infinity. For finite
r_A the companion proves rho<1/r_A. Thus at the boundary of A's cone,
wt(E)<mD, and the full face of F is exactly M^m. These statements use
the actual Jacobian, coprimality, the prescribed top forms, and the
audited bound deg_w E<=3m-4. The companion's Lemma 2.1 proves the
weighted projection step for actual G, including all lower modes;
its Theorem 2.3 gives the coupled Euler identity and triangular root
comparison. Its proof is used at that scope, not inferred from a
finite face table. The new theorem of section 3 uses no projection.

For m=2j+1, n=3j+1, gcd(m,n)=gcd(2j+1,j)=1. Apply the consequences
in their forced order:

| assumption being excluded | (a,b) | D | actual root face M |
|---|---|---:|---|
| e!=0 | (3,2) | 9 | -v^3+e |
| e=0, b!=0 | (2,1) | 5 | -v^3+bv |
| e=b=0, f!=0 | (3,1) | 6 | -v^3+f |

Each M is squarefree exactly on its named nonzero stratum: the
discriminants are -27e^2, 4b^3, -27f^2. Section 3 contradicts each
assumption. Hence e=b=f=0, including every initially zero branch.

At r_A=infinity the conclusion is that E has no support point i>m;
the display rho<1/r_A must not be read as rho<0. Explicitly, if any
such point existed, the positive rational maximum rho would give a
positive integral weight on b/a=rho, with wt(A)=D and wt(E)=mD.
The companion's Theorem 2.3 forbids that nonzero boundary face. Thus
deg_r E<=m. It follows that

    A=r M_0(w)+N(w),   M_0=-w^3+aw^2+dw+g,   N=-w^2+aw+h,
    deg_r F<=m,   [r^m w^(3m)]F=(-1)^m != 0.

Therefore deg_r F=m, deg M_0=3 and deg N=2, uniformly for j>=2.
The conclusion uses the supplied cone argument and the new source
obstruction only; no collapsed endgame enters its proof.

## 5. Verification and the first-digit survivor

The checker passes 68 blocks in under ten seconds. It imports no repository
code. For j=2,3 it reconstructs the full literal spaces, applies the
shear, obtains root projections by the differential recurrence
`f H'=(k/m)f'H`, and differentiates the actual projected G. The cone
regressions include every lower mode. The new source operators are
reconstructed by differentiating in (s,v), with 546 separate kernel
weights and all resonances in the indicated finite ranges. Source
rank checks are corroboration of section 3's universal argument.

The obstruction in Opus's first layer really occurs inside descent.
Take A=-rw^3-w^2+r^3 and

    B=r^4 w^2(2r^3-A),   E=A^2 B.

Both r^4 w^2 and r^7 w^2 descend after undoing the shear, so B and E
descend. For m=5,7 they obey the full degree and remainder bounds.
At (3,2), wt(E)=43 and V=(1-v^3)^2 v^2(1+v^3), so
`rem_(M^(j+1))(V^2)=0` at both j=2,3. Direct construction of P_n gives
Jacobian weights 97 and 88, respectively, exceeding the source weight
3. This is a retained control, not an admissible Keller pair.
The new proof reaches the nonzero source after subtracting COMPLETE
resonances; it never tries to infer V=0 from this first divisibility.

## First gap

None found inside this A3 proof candidate. The new squarefree-face
theorem and its assembly with the frozen cone proof need independent
review before any promotion. The incoming count discrepancy and the
rho=0 endpoint wording are recorded above for controller integration.
This result supplies no equality-order family exclusion or JC2 proof.

## Controls

- The descended n=5 witness is rebuilt in the literal chart and sheared:
  A=-rw^3-w^2, E=rw+1/3, J=5r^2/8, while the n=3 quadratic remainder
  coefficient is r^2. Its squarefree-face premise is absent and the
  exact nonzero source used in (1) is different. No n=3 remainder
  inference is reused (`uniform-chart-reduction-and-n5-witness.md` sec. 6).
- The (32,48) control has J_11=486r^4, with rows 12,13,14 zero and
  J_2(0)=-1683/8, by full differentiation. The full equation (1),
  rather than a truncated set of high rows, is used in every subtraction.
- For F=A^m+1, every P_k is polynomial in A and J(F,G)=0. The defining
  series gives nonzero resonances at w^-9 for (5,7) and w^-12 for
  (7,10). They remain legal in the homogeneous subtraction; the source
  contradiction uses kappa!=0 exactly in (3) and (S).
- Abhyankar's C=x^2 y(y+1)^3, D=xy(y+1) has J=C by differentiation.
  The perfect-power input M^m is supplied by the cone proof using the
  prescribed low source, top forms and coprimality. Section 3 assumes
  that input explicitly and uses the complete different source (1).
- P=x+y^16, Q=y+P^2 has J=1 and is a genuine automorphism. Its chart
  image contains u^-16 and lacks the required polynomial chart data;
  it is never assigned kappa=0 or excluded as a Keller pair.
- The completion F=r^8+2u, G=r^9+(9/4)ru has the exact shifted
  Jacobian -(9/2)(r+w) but fails descent and the prescribed top forms.
  Max's N=0..4 finite-row family descends but has the wrong leading
  form and later nonzero Jacobian rows, all checked directly.
- The extreme-row control retains both roots of 6tau^2-5tau+324;
  J_2(0)=36(9tau-5)!=0 at each, verified without choosing a root.
  The three row controls use the definitions in the audited uniform
  chart note section 8 and are recomputed rather than imported.
- The polynomial pair F=(r+w)^2+w^3, G=w has J=2(r+w) and a squarefree
  cubic face at (3,2). Its F-weight is 6, so it lacks the required
  D=9. This checks the use of the exact corner weight in (S).
