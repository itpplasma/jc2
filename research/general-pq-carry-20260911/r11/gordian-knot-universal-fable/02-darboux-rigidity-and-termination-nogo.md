# R11-02: Darboux rigidity of the Euler lift, and a NO-GO for the R10-07 termination route

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.

Inputs: `01-global-euler-frame.md` (this lane, AUTHOR PROOF, self-contained
elementary proofs) and Convention 3.3 there. The only external input used as an
*input* (not reproved) is the terminal-contact interface data of R10-07
`012-015` and R10-03/R10-08, and it is used ONLY in sections 4-5, where it is
quoted explicitly as a hypothesis. Sections 1-3 are unconditional.

Standing assumption (free by `01` Lemma 3.1/3.2 and Convention 3.3): the target
is translated so that `Z:=Phi^{-1}(0,0)` is nonempty. `V=mP partial_P+nQ partial_Q`.

## 1. The eigenvalue semigroup theorem

**Theorem 1.1 (spectrum).** Let `f in C[x,y]`, `f != 0`, `lambda in C`, and
suppose `V(f)=lambda f`. Then
```
lambda in S(m,n)={i m+j n : i,j in Z_{>=0}}  subset Z_{>=0},        (1)
```
and in fact
```
f = sum_{i m+j n=lambda} c_{ij} P^i Q^j   with c_{ij} in C,          (2)
```
a FINITE sum; in particular `f in C[P,Q]`. If `lambda=0` then `f in C^*`.

*Proof.* Pick `zeta in Z` (nonempty by the standing assumption). By `01`
Theorem 2.1, `(P,Q)` is a local analytic coordinate system at `zeta`, both
vanishing at `zeta`, and in it `V=mP partial_P+nQ partial_Q` exactly. Expand the
polynomial `f`, analytic at `zeta`, in this coordinate system:
`f=sum_{i,j>=0} c_{ij} P^i Q^j`, convergent on a neighbourhood of `zeta`. Then
`V(f)=sum_{i,j} c_{ij}(i m+j n) P^i Q^j`, so `V(f)=lambda f` forces
`c_{ij}(i m+j n-lambda)=0` for all `i,j`. As `f != 0` and `C[x,y]` is a domain,
`f` does not vanish identically near `zeta`, so some `c_{ij} != 0`, giving
`lambda=i m+j n in S(m,n)`; this proves (1), and `lambda>=0` since `m,n>0`.
Because `m,n>0`, the set `{(i,j) in Z_{>=0}^2 : i m+j n=lambda}` is FINITE. Hence
`g:=sum_{i m+j n=lambda} c_{ij}P^i Q^j` is a genuine element of `C[P,Q] subset
C[x,y]`, and `f=g` as convergent series on a neighbourhood of `zeta`. Two
polynomials agreeing on a nonempty open subset of `C^2` are equal, so `f=g`,
which is (2). If `lambda=0` the only solution of `im+jn=0` with `i,j>=0` is
`(0,0)`, so `f=c_{00} in C^*`. QED

**Remark 1.2.** Theorem 1.1 is a *Darboux rigidity* statement: the Darboux
polynomials of `V` with CONSTANT cofactor are exactly the weighted-homogeneous
elements of `C[P,Q]`, with no further freedom, and their cofactors are confined
to the numerical semigroup `S(m,n)`. Its entire force comes from one fact: the
Keller condition makes `Phi` etale, so `(P,Q)` is an honest local coordinate
system at a point of `Z`, and there the weights of `V` are NONNEGATIVE.

**Corollary 1.3 (no negative cofactor).** There is no `f in C[x,y]`, `f != 0`,
with `V(f)=lambda f` and `lambda < 0`, or with `lambda in Z_{>=0} \ S(m,n)`
(a gap of the numerical semigroup; e.g. `lambda=1` is always a gap since `m>1`).

## 2. Local finiteness is exactly JC2

**Theorem 2.1.** Let `C[x,y]^{V-lf}:={f : dim_C span_C{V^k f : k>=0}<infinity}`.
Then
```
C[x,y]^{V-lf} = C[P,Q].                                              (3)
```

*Proof.* `(supseteq)`: `V(P^i Q^j)=(im+jn)P^iQ^j`, so every element of `C[P,Q]`
lies in a finite-dimensional `V`-stable space. `(subseteq)`: let `f` be locally
finite and `U=span{V^k f}`, a finite-dimensional `V`-stable subspace of
`C[x,y]`. Decompose `U` into generalized eigenspaces of `V|_U`; write
`f=sum_lambda f_lambda` with `f_lambda in U subset C[x,y]` and
`(V-lambda)^N f_lambda=0`. Fix `zeta in Z` and expand `f_lambda=sum c_{ij}P^iQ^j`
as in Theorem 1.1; then `(V-lambda)^N f_lambda=sum c_{ij}(im+jn-lambda)^N P^iQ^j
=0` forces `c_{ij}=0` unless `im+jn=lambda`, i.e. `V(f_lambda)=lambda f_lambda`.
Theorem 1.1 gives `f_lambda in C[P,Q]`, hence `f in C[P,Q]`. QED

**Theorem 2.2 (equivalence with the terminal target).** The following are
equivalent for a Keller pair `(P,Q)` with any coprime `1<m<n` (after the free
target translation of `01` Convention 3.3):

1. `V` is locally finite on `C[x,y]`;
2. `C[x,y]=C[P,Q]`;
3. `V` is the infinitesimal generator of an algebraic `C^*`-action on `A^2`;
4. there exist `g1,g2 in C[r,s]` with `g1(P,Q)=x`, `g2(P,Q)=y`,
   `P(g1,g2)=r`, `Q(g1,g2)=s` (the four inverse identities of `docs/target.md`).

*Proof.* (1)<=>(2) is Theorem 2.1. (2)=>(4): `Phi^*:C[r,s]->C[x,y]`, `r|->P`,
`s|->Q`, is injective (`P,Q` algebraically independent, since
`dP^dQ=kappa dx^dy != 0`) and surjective by (2), hence an isomorphism of
`C`-algebras; put `g1:=(Phi^*)^{-1}(x)`, `g2:=(Phi^*)^{-1}(y)`. Then
`g1(P,Q)=Phi^*(g1)=x` and `g2(P,Q)=y`; and `Phi^* (P(g1,g2))=P(x,y)`... more
directly, `(Phi^*)^{-1}` is the comorphism of the inverse morphism
`(g1,g2):A^2->A^2`, so both composites are the identity, which is exactly the
four identities. (4)=>(2) is immediate (`x,y in C[P,Q]`).
(2)=>(3): by (2) and Theorem 2.1, `C[x,y]=C[P,Q]=oplus_{lambda in S(m,n)}
R_lambda` with `R_lambda=span{P^iQ^j : im+jn=lambda}` finite-dimensional and
`R_0=C`; this `Z_{>=0}`-grading is exactly an algebraic `C^*`-action with
`V` as generator. (3)=>(1) is immediate: the eigenspaces of a `C^*`-action are
finite-dimensional and `V`-stable. QED

**Theorem 2.3 (self-contained linearization; no Bialynicki-Birula needed).**
If `V` is locally finite then there are `X,Y in C[x,y]` with `C[x,y]=C[X,Y]`,
`X,Y` algebraically independent, `V(X)=mX`, `V(Y)=nY`, and `P=c X`, `Q=c' Y`
for some `c,c' in C^*`. In particular `(P,Q)` is a linear automorphism in the
coordinates `(X,Y)`.

*Proof.* By Theorem 2.1, `C[x,y]=oplus_{lambda>=0}R_lambda` with `R_0=C`. Let
`m_+=oplus_{lambda>0}R_lambda`; it is a maximal ideal (`C[x,y]/m_+=R_0=C`), and
`C[x,y]_{m_+}` is regular of dimension 2, so `dim_C m_+/m_+^2=2`. Choose
homogeneous `X in R_a`, `Y in R_b` (`a,b>0`) lifting a basis. Graded Nakayama
gives `m_+=(X,Y)`. By induction on `lambda`: any homogeneous `f in R_lambda`,
`lambda>0`, lies in `m_+=(X,Y)`, so `f=gX+hY` with `g,h` homogeneous of weights
`lambda-a<lambda`, `lambda-b<lambda`; hence `C[x,y]=C[X,Y]`, and `X,Y` are
algebraically independent since they generate a ring of Krull dimension 2.
By `01` Theorem 2.1 the (unique, by `R_0=C`) zero of `V` is nondegenerate with
eigenvalues `(m,n)`; the linear part of `V=aX partial_X+bY partial_Y` at that
zero has eigenvalues `(a,b)`, so `{a,b}={m,n}`. Say `a=m,b=n` (the other case is
the relabelling `X<->Y`). Now `P in R_m`, i.e. `P` is a `C`-combination of
monomials `X^i Y^j` with `im+jn=m`, `i,j>=0`: since `n>m`, `j=0` and `i=1`, so
`P=cX`. Likewise `Q in R_n`: `im+jn=n` with `i,j>=0` forces `(i,j)=(0,1)` (the
alternative `j=0, i=n/m` is impossible because `gcd(m,n)=1` and `m>1`), so
`Q=c'Y`. Both `c,c' != 0` because `P,Q != 0`. QED

## 3. Consequences for the H9 frontier: an independent one-line R10-07/013

**Theorem 3.1 (reproof and strengthening of R10-07 file 013).** Let `c>0` be a
real (or merely nonzero non-`S(m,n)`) number. There is NO `f in C[x,y]`,
`f != 0`, with `V(f)+c f=0`. In particular, at any terminal positive contact
with `A=(mPQ_x-nQP_x)/kappa=c(y+K)`, `c=H/D>0`, one has `K != 0`.

*Proof.* `V(f)=-cf` with `f != 0` would give the eigenvalue `-c<0`, contradicting
Corollary 1.3. For the second sentence: `V(y)=-A` by `01` (5), so `K=0` means
`V(y)=-cy`, i.e. `y` is an eigenfunction with eigenvalue `-c<0`; `y != 0`. QED

This reproves R10-07 Theorem 13.1 (`K=0` is universally impossible) with an
argument independent of that note's polynomial shear, and in a much stronger
form: no negative cofactor occurs for ANY polynomial, not only for `y`. Note
also that it makes no use of `B_x-A_y=(m+n)`, of the shear
`X=x+g(y)`, or of a common-factor conclusion; it uses only the etale local
coordinate at a point of `Phi^{-1}(0,0)` after a free target translation.

**Corollary 3.2.** At a terminal positive contact, none of the polynomials
`y+K`, `A`, and more generally no nonzero `f in C[x,y]` whose `V`-orbit span is
finite-dimensional, can have the required negative weight. Every `V`-eigenvalue
occurring on `C[x,y]` lies in `S(m,n)`.

## 4. Translation invariance of the terminal contact data

R10-07 `012`-`015` fix the terminal positive contact by the chart and rows
```
X=A(t)+z t^R,  Y=t^{-H},  R>H>=1,  R-H=(m+n)D,                       (4)
F=P(X,Y)=h(z)t^{mD}+lower_t,  G=Q(X,Y)=k(z)t^{nD}+lower_t,           (5)
D(n h' k-m h k')=-H kappa,                                           (6)
```
and derive `A=c(y+K)`, `c=H/D>0`, `K in C[x,y]`, `maxdeg_t K(X,Y)<-H`.

**Lemma 4.1.** All of (4),(5),(6) and the conclusion `A_{a,b}=c(y+K_{a,b})`,
`maxdeg_t K_{a,b}(X,Y)<-H`, with the SAME `c,H,D,m,n,h,k`, hold for the
translated pair `(P-a,Q-b)` for every `(a,b) in C^2`.

*Proof.* (4) does not involve `P,Q`. In (5), `(P-a)(X,Y)=h(z)t^{mD}+lower_t-a`
and `mD>=1>0`, so the maximal radial row is unchanged, and likewise for `Q-b`;
(6) involves only `h,k,D,H,kappa` and `J(P-a,Q-b)=kappa`. Finally
`A_{a,b}=A-(m a Q_x-n b P_x)/kappa` by `01` (13); pulling back with (4),
`Q_x(X,Y)=t^{-R}G_z=k'(z)t^{nD-R}+lower` and
`P_x(X,Y)=t^{-R}F_z=h'(z)t^{mD-R}+lower`, and
`nD-R=-H-mD<-H`, `mD-R=-H-nD<-H`. Hence `A_{a,b}-A` has maximal radial degree
`<-H`, so `A_{a,b}=c(y+K_{a,b})` with `K_{a,b}=K+(A_{a,b}-A)/c` and
`maxdeg_t K_{a,b}(X,Y)<-H`. QED

Therefore Convention 3.3 of `01` costs the H9 lane nothing: one may always
assume `Phi^{-1}(0,0) != empty` while keeping the complete terminal contact
interface, its integers, its angular polynomials and all its marks.

## 5. NO-GO: the formal terminal correction of R10-07 `015` never terminates

R10-07 `015` proves `V_chart=(t/D)partial_t+N` with `N` strictly lowering the
radial degree, deduces that `V+c` is invertible on every associated-graded
radial piece strictly below `-H`, and constructs from `(V+c)y=-cK` the unique
formal series
```
Yhat = y+H_1+H_2+...,   H_i in C[x,y],  maxdeg_t H_i strictly decreasing,
(V+c)Yhat = 0.                                                        (7)
```
Its stated route to H9 is: *"A proof that the H6/U1 literal source lattice
forces termination would reduce to 013 and close H9."*

**Theorem 5.1 (NO-GO).** For every polynomial Keller pair and every terminal
positive contact, the series (7) does NOT terminate: there is no `N` with
`H_i=0` for all `i>N`. Equivalently, no truncation `y+H_1+...+H_N` is a
polynomial solution of `(V+c)Yhat=0`.

*Proof.* Suppose the series terminates. Then `Yhat=y+H_1+...+H_N in C[x,y]` and
`V(Yhat)=-c Yhat`. Its maximal radial row is that of `y`, namely `t^{-H}`, since
every `H_i` has `maxdeg_t<-H`; hence `Yhat != 0`. By Lemma 4.1 we may translate
the target so that `Phi^{-1}(0,0) != empty` without changing `c,H,D` or the
contact; the relation `(V_{a,b}+c)y=-cK_{a,b}` persists, and a terminating
correction for `V` gives a terminating correction for `V_{a,b}` by the same
row-by-row construction, or directly: if `V(Yhat)=-cYhat` we may run the whole
argument with `(a,b)=(0,0)` provided `Phi^{-1}(0,0) != empty`, which is the
standing assumption. Then `Yhat` is a nonzero polynomial with
`V(Yhat)=-c Yhat`, `-c=-H/D<0`, contradicting Corollary 1.3. QED

**Consequences.**

1. Route "A2/termination" of R10-07 `015` is **REFUTED**, not merely unproved.
   Any future H9 argument must not attempt to prove polynomial descent of (7).
   This also removes the temptation to repeat the forbidden inference
   `formal mode => global polynomial`: here the formal mode provably has no
   polynomial representative.
2. The *reason* is structural and should be reused: the radial filtration at a
   terminal contact assigns to `y` the negative weight `-c`, while the local
   structure of `V` at any point of `Phi^{-1}(0,0)` only admits weights in
   `S(m,n) subset Z_{>=0}`. A terminal positive contact is therefore exactly a
   place where the `V`-weight of an original coordinate is negative; no global
   polynomial object can carry that weight.
3. Conversely, R10-07 `013` and `014` are *not* lost: `013` is reproved in
   Theorem 3.1 and strengthened; `014` remains an independent statement about
   `K`.

## 6. The exact replacement: the weight expansion at a base point

The correct universal object is not a formal series at the contact but the
*finite-weight decomposition at a base point*, which is unconditionally
available.

**Theorem 6.1 (weight expansion).** Fix `zeta in Z=Phi^{-1}(0,0)`. Every
`f in C[x,y]` has a unique expansion
```
f = sum_{lambda in S(m,n)} f_lambda,   f_lambda in C[P,Q],
f_lambda = sum_{i m+j n=lambda} c_{ij}(f) P^i Q^j,                   (8)
```
convergent on a neighbourhood of `zeta`, with `V(f_lambda)=lambda f_lambda`.
The `f_lambda` are HONEST POLYNOMIALS (finite sums), and
`f in C[P,Q]` iff `f_lambda=0` for all but finitely many `lambda`.
Moreover `deg f_lambda <= w lambda` where `deg P=mw`, `deg Q=nw`, and every
monomial of `f_lambda` has the same leading form `x^{lambda U}y^{lambda V}`
(with `T=(U,V)`, `w=U+V`), with coefficient
`sum_{im+jn=lambda}c_{ij}a_P^i a_Q^j`, where `a_P,a_Q` are the leading
coefficients of `P,Q`.

*Proof.* Existence/uniqueness/convergence is the Taylor expansion of the
analytic function `f` in the local coordinates `(P,Q)` at `zeta` (`01` Theorem
2.1), regrouped by weight; each group is finite because `m,n>0`, so each
`f_lambda` is a polynomial. `V(f_lambda)=lambda f_lambda` by (11) of `01`. If
only finitely many `f_lambda` are nonzero, then `f=sum f_lambda in C[P,Q]`
(equality of two polynomials agreeing near `zeta`). Conversely `f in C[P,Q]` has
a finite expansion. The degree claim: `deg(P^iQ^j)<=i m w+j n w=w lambda` and the
top form of `P^iQ^j` is `a_P^i a_Q^j x^{(im+jn)U}y^{(im+jn)V}`, independent of
`(i,j)` on the weight-`lambda` slice. QED

**Corollary 6.2 (exact decoder for the H9 key polynomial).** At a terminal
positive contact, with `c=H/D`,
```
K = -sum_{lambda in S(m,n)} (1+lambda/c) y_lambda,                   (9)
```
where `y=sum_lambda y_lambda` is the weight expansion (8) of the coordinate `y`.
Every factor `1+lambda/c` is nonzero (no resonance), so
`y_lambda = -(c/(c+lambda)) K_lambda` for all `lambda`, i.e. the expansions of
`y` and of `K` determine each other term by term. Both expansions are infinite
exactly when the pair is not an automorphism.

*Proof.* `V(y)=-c(y+K)` and `V(y)=sum lambda y_lambda` give
`sum lambda y_lambda=-c sum y_lambda-cK`, hence `cK=-sum(lambda+c)y_lambda`,
which is (9); comparing weight components gives `K_lambda=-(1+lambda/c)y_lambda`.
`lambda+c>0` since `lambda>=0`, `c>0`. The last sentence is Theorem 2.2. QED

## First gap

Sections 1-3 and 5-6 are complete. The file does NOT prove H9, H10 or JC2. The
first gap for the terminal mission is unchanged in substance but relocated: one
must show that the *infinite* weight expansion (8) of `y` is incompatible with
the complete marked terminal contact system, i.e. produce a finiteness mechanism
for (8) that is not a formal-series termination argument (Theorem 5.1 forbids
the latter).

## Controls

- Genuine automorphisms (`P=x,Q=y`; `P=x+y^N,Q=y`; `P=x+y^2,Q=y+P^2`): the
  expansion (8) of `x` and `y` is FINITE (they lie in `C[P,Q]`), consistent with
  Theorem 2.2; no terminal positive contact with `H>=1` arises for them, and
  indeed for `P=x,Q=y` the unique dicritical divisor at infinity has
  `ord(y)=-n<0` (see `03`). So Theorem 5.1 has no automorphism counterexample.
- R9-02 descended non-Keller control (`J=-beta e x y^4` not a unit): Theorem 1.1
  is unavailable (the frame needs `kappa in C^*`); the checker verifies the
  spectrum claim genuinely fails there, i.e. the theorem is not vacuous.
- Abhyankar weight-(1,0) control `C=x^2y(y+1)^3, D=xy(y+1)`, `J(C,D)=C`: same,
  excluded by `kappa in C^*`.
- Zero-Jacobian composition controls `Q=p(P)`: excluded.
- Repeated roots / coefficient-zero / nonreduced strata: Theorems 1.1, 2.1, 2.2,
  6.1 involve no root, no rank and no stratification hypothesis; they are proved
  pointwise at a single `zeta in Phi^{-1}(0,0)` and hold on every stratum.

## Checker

`check_r11_darboux_rigidity.py`: independent oracle. It (a) constructs the weight
expansion (8) from the DEFINITIONS by inverting `Phi` as a formal power series
at a zero, and checks that each `f_lambda` is a polynomial in `P,Q` and that
`V(f_lambda)=lambda f_lambda`; (b) verifies on fixtures that solving
`V(f)=lambda f` for `f` of bounded degree returns only `lambda in S(m,n)` and
only elements of `C[P,Q]`, and returns NOTHING for `lambda<0`; (c) verifies
Corollary 6.2 term by term on an explicit terminal-contact fixture; (d) checks
the automorphism controls have finite expansions.
