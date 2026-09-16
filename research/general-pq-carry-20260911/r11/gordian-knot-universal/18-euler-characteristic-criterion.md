# R11-18: the generic leaf has Euler characteristic minus the escape weight

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.

Inputs: `03`, `04` (the leaf structure and `chi(X_c)=-B_fin-r_f`), `13`
(`B_fin = sum_{escape}(e_E-1)d_E`), and the standing normalisation of `12`.

## 1. The identity

Let `X_c = R^{-1}(c)` be the generic fibre of `R=(Q-b)^m/(P-a)^n`, i.e. the
generic leaf of the foliation, and set the **escape weight**
```
Sigma := sum_{escape divisors E} e_E d_E   ( = 0 iff there is no escape divisor).
```

**Theorem 1.1.** `chi(X_c) = -Sigma` for generic `c`. Hence
```
chi(X_c) <= 0, with equality iff Sigma = 0 iff there is no escape divisor,     (1)
```
and therefore
```
JC2  <=>  the generic fibre of Q^m/P^n has Euler characteristic ZERO,          (2)
```
for some, equivalently for every, coprime pair `m,n>=1`.

*Proof.* By `04` Theorem 5.1's computation, summing over components,
`chi(X_c) = -B_fin - r_f`, where `B_fin` is the total ramification of
`Phi: X_c -> orbit` over the finite-value points and `r_f` is the number of
finite-value punctures. By `13` (5), `B_fin = sum_{escape}(e_E-1)d_E`; and each
escape divisor contributes exactly `d_E` punctures, so `r_f = sum_{escape} d_E`.
Adding, `chi(X_c) = -sum_{escape} e_E d_E = -Sigma`. Every `e_E>=1` and every
`d_E>=1`, so `Sigma=0` iff there is no escape divisor, which by `03`
Corollary 2.2 is equivalent to `Phi` being an isomorphism. QED

**Corollary 1.2.** The generic leaf is `C^*`, or a disjoint union of copies of
`C^*`, if and only if the pair is an automorphism. For a counterexample every
generic leaf has strictly negative Euler characteristic, and the deficit is
exactly the escape weight.

## 2. A second relation between `mu` and `Sigma`

Let `X = C^2 \ Z`, so `chi(X) = 1 - mu`, and let `S subset P^1` be the finite
atypical set of `R`. Verdier's generic fibration theorem gives
```
1 - mu = chi(X) = 2 chi(X_c) + sum_{c in S} ( chi(X_c') - chi(X_c) )
       = -2 Sigma + C,   C := sum_{c in S} ( chi(X_{c'}) - chi(X_c) ),          (3)
```
so
```
mu = 1 + 2 Sigma - C.                                                          (4)
```
For an automorphism `Sigma=0`, `C=0`, `mu=1`. For a counterexample `Sigma>=1`.
**If `C<=0` then `mu >= 1+2 Sigma >= 3`**, recovering `15` Corollary 3.2 by a
route that does not use the `P`-fibration; and any proof that `C >= 2 Sigma` at
a counterexample would force `mu<=1` and close JC2.

*Non-claim.* The sign of `C` is NOT determined here. For a proper fibration the
atypical fibres have larger Euler characteristic, giving `C>=0`; our fibration is
not proper and that heuristic is not a proof. Determining the sign of `C` is a
concrete, self-contained question and is the content of this route.

## 2b. An exact Euler-characteristic accounting of `mu` by `S_Phi`

This is independent of sections 1-2 and uses only that `Phi` is a degree-`mu`
covering over the complement of its non-properness set.

**Theorem 2b.1.** Let `S_Phi = union_Gamma Gamma` be the non-properness set,
`lambda_Gamma := mu - #Phi^{-1}(gamma)` the sheet loss at a general
`gamma in Gamma`, and
```
D_Gamma := sum_{gamma_i in Gamma} [ (mu - lambda_Gamma) - #Phi^{-1}(gamma_i) ] >= 0,
```
the finite sum over the points of `Gamma` where the fibre is smaller than
general. Then
```
mu = 1 + sum_Gamma [ lambda_Gamma chi(Gamma) + D_Gamma ].                (5)
```

*Proof.* `Phi` is proper over `C^2 \ S_Phi` and etale, hence a degree-`mu`
covering there, so `chi(Phi^{-1}(C^2 \ S_Phi)) = mu * chi(C^2 \ S_Phi)`. Euler
characteristic is additive for complex algebraic varieties, so
`chi(C^2 \ S_Phi) = 1 - chi(S_Phi)` and
`1 = chi(C^2) = mu(1 - chi(S_Phi)) + chi(Phi^{-1}(S_Phi))`. Splitting each
`Gamma` into the dense open set where the fibre has its general cardinality
`mu-lambda_Gamma` (over which `Phi` is a covering) and the finitely many
remaining points gives
`chi(Phi^{-1}(Gamma)) = (mu-lambda_Gamma) chi(Gamma) - D_Gamma`. Substituting and
cancelling `mu sum chi(Gamma)` yields (5). QED

**Corollary 2b.2.** If `S_Phi = empty` then `mu=1`: the identity reproves
`04` Theorem 5.1.4 in one line. For a counterexample,
`sum_Gamma [lambda_Gamma chi(Gamma) + D_Gamma] = mu-1 >= 1`, so at least one
component of `S_Phi` has `lambda_Gamma chi(Gamma) + D_Gamma >= 1`.

**Corollary 2b.3.** Every affine curve has `chi <= 1`, with `chi(Gamma)=1`
exactly when its normalisation is `A^1` and all its singularities are unibranch,
i.e. exactly when `Gamma` is the injective image of a polynomial map
`A^1 -> C^2`. So (5) gives
```
mu - 1 <= sum_Gamma ( lambda_Gamma + D_Gamma ),                          (6)
```
and the components that can contribute positively are exactly the
one-place-at-infinity rational ones. This is a sharpening of the C-uniruledness
of `S_Phi` in the direction this programme needs, and it is proved here without
citing Jelonek (compare `08` Theorem 2.1, which supplies the purity).

**Non-claim.** (5) does NOT force some `chi(Gamma)=1`, because the `D_Gamma`
term can carry the whole deficit on its own. Establishing `D_Gamma=0`, i.e. that
the fibre cardinality is constant along each component of `S_Phi`, would force
`sum lambda_Gamma chi(Gamma) = mu-1 >= 1` and hence a component with
`chi(Gamma)=1`; that is a concrete sub-target.

## 2c. The escape weight IS the degree-weighted sheet loss, and the `(1,1)` form

**Theorem 2c.1.** With `w_Gamma := w_max(F_Gamma)` the `(m,n)`-weighted degree of
the reduced equation of `Gamma` (`08` Lemma 3.1), and `lambda_Gamma` the sheet
loss,
```
Sigma = sum_Gamma w_Gamma lambda_Gamma,   hence
chi(generic fibre of Q^m/P^n) = - sum_Gamma w_Gamma lambda_Gamma.        (7)
```
*Proof.* `Sigma = sum_{escape E} e_E d_E`, and `08` Corollary 3.2 gives
`d_E = deg(Phi|_E) w_Gamma` for `E` mapping onto `Gamma`; grouping the escape
divisors by their image and using the sheet-loss identity
`sum_{E -> Gamma} e_E deg(Phi|_E) = lambda_Gamma` (`08` Theorem 4.1) gives (7). QED

**Corollary 2c.2 (the criterion in its simplest form).** Take `m=n=1`, which is
admissible (`gcd(1,1)=1`; the Euler lift is `V=P partial_P + Q partial_Q`, its
zeros are `Phi^{-1}(0,0)` with eigenvalues `(1,1)`, the orbits are the punctured
lines through the origin, and the dicritical over a base point is the ordinary
blow-up with `ord(P)=ord(Q)=1`, `d=1`). Then `w_Gamma = deg Gamma`, the ordinary
degree of the curve, and
```
chi( generic level set of Q/P ) = - sum_Gamma (deg Gamma) lambda_Gamma.   (8)
```
Therefore
```
JC2  <=>  for every polynomial Keller pair, after a generic target translation,
          the generic level set of  Q/P  has Euler characteristic ZERO.      (9)
```
No weights, no corner data, no chart: one rational function and one topological
invariant. For an automorphism the level set is `C^*` and `chi=0`; for a
counterexample `chi` is strictly negative and its absolute value is the
degree-weighted total sheet loss of `S_Phi`.

**Remark 2c.3.** (7) also shows how `Sigma` depends on `(m,n)`: only through the
weighted degrees `w_Gamma`, since `lambda_Gamma` is independent of `(m,n)`.
Combining (7) with (5) gives, for every coprime `(m,n)`,
```
C^{(m,n)} = 2 sum_Gamma w_Gamma lambda_Gamma - sum_Gamma lambda_Gamma chi(Gamma)
            - sum_Gamma D_Gamma,                                          (10)
```
so the atypical correction `C` is FORCED to grow linearly with the weights. That
is consistent (the generic fibre itself degenerates as the weights grow) and is
recorded so that no one mistakes the growth for a contradiction.

## 2d. The criterion in classical terms: the pencil `Q - cP`

**Lemma 2d.1 (every member of the pencil is smooth).** For every `c in C` the
affine curve `C_c := {Q - cP = 0}` is SMOOTH, and so is `{P=0}`.
*Proof.* A singular point of `C_c` has `Q_x = c P_x` and `Q_y = c P_y`, whence
`J(P,Q) = P_x(cP_y) - P_y(cP_x) = 0`, contradicting `J(P,Q)=kappa in C^*`. Same
for `{P=0}` with the roles exchanged. QED

**Theorem 2d.2.** `C_c` contains `Z=Phi^{-1}(0,0)`, the generic fibre of `Q/P` is
`L_c = C_c \ Z`, and therefore
```
chi(C_c) = mu - Sigma.                                                   (11)
```
If moreover `C_c` is irreducible for generic `c` (Bertini, unless the pencil is
composite), then writing `g` for its genus and `r` for its number of places at
infinity,
```
Sigma = mu + 2g + r - 2.                                                 (12)
```
Hence
```
JC2  <=>  mu + 2g + r = 2  <=>  mu=1, g=0, r=1  <=>  C_c is isomorphic to A^1
          and the pencil has a single base point.                        (13)
```
*Proof.* `{Q/P=c} = {Q=cP} \ {P=0}` and `{Q=cP} cap {P=0} = {P=Q=0} = Z`, so
`L_c = C_c \ Z` and `chi(L_c)=chi(C_c)-mu` since `Z` is `mu` points. Theorem 1.1
gives `chi(L_c)=-Sigma`, which is (11). For an irreducible smooth affine curve
`chi = 2-2g-r`, giving (12); `Sigma=0` with `mu,r>=1`, `g>=0` forces
`mu=1,g=0,r=1`. QED

**Remark 2d.3.** (13) is the most classical statement of the terminal target
this lane has reached: **JC2 says exactly that the generic member of the pencil
`Q-cP` is a once-punctured rational curve, i.e. isomorphic to `A^1`, and that the
pencil has a single base point.** By Abhyankar-Moh-Suzuki a smooth affine plane
curve isomorphic to `A^1` is a coordinate line, so (13) also says that `Q-cP` is
a VARIABLE of `C[x,y]` for generic `c`. Nothing here proves that; it is recorded
because it puts the target in a form to which the AMS/one-place-at-infinity
literature applies directly, which none of the chart formulations did.

**Remark 2d.4 (non-claim).** (12) is an identity, not an inequality in a useful
direction: `Sigma = mu+2g+r-2 >= 0` is automatic from `mu,r>=1`, so it excludes
nothing by itself. What it does is convert the escape weight, previously defined
through a resolution, into three classical invariants of one smooth affine plane
curve.

## 2e. The whole pencil consists of SUBMERSIONS

**Theorem 2e.1.** For every `c in C`, the polynomial `f_c := Q - cP` has
nowhere-vanishing gradient: `f_c` is a SUBMERSION `C^2 -> C`, and every fibre
`{f_c = t}`, for every `t`, is a smooth affine curve.
*Proof.* `grad f_c = 0` gives `Q_x = c P_x` and `Q_y = c P_y`, whence
`J(P,Q) = P_x(cP_y) - P_y(cP_x) = 0`, contradicting `J(P,Q) = kappa in C^*`.
Smoothness of every fibre is the same computation at the level of `f_c - t`. QED

So a Keller pair is exactly a `P^1`-family of polynomial submersions
`{Q - cP}_{c in P^1}` (with `c=infinity` giving `P`), all sharing the base
locus `Z`.

**Corollary 2e.2.** If for SOME `c` the submersion `f_c` has connected fibres and
no atypical value, then `f_c: C^2 -> C` is a locally trivial fibration over the
contractible base `C`, hence trivial, hence `C^2 ~= C x F` with `F ~= C`, so
`f_c` is a variable of `C[x,y]`. Then the fibre `C_c = f_c^{-1}(0)` is a
coordinate line, `g=0`, `r=1`, and by (12) `Sigma = mu - 1`; combined with
`18` (4) and `15` this constrains the pair sharply. **Establishing that some
`f_c` has connected fibres and no atypical value would therefore be a route to
`mu=1`.**

**Remark 2e.3 (the exact literature target).** The reformulation places the
terminal claim inside the theory of polynomial submersions of `C^2` and of
curves with one place at infinity, where there is a substantial classical
literature (Abhyankar-Moh, Suzuki, Kaliman, Neumann-Norbury, Lin-Zaidenberg).
The precise statements to look for, with their exact hypotheses, are:
 (i) a polynomial submersion `C^2 -> C` with connected fibres is a variable, or
     a counterexample to that;
 (ii) which Euler characteristics the fibres of a polynomial submersion of `C^2`
     can take, and whether `chi(F_gen) <= 0` is possible for a submersion;
 (iii) whether a pencil ALL of whose members are smooth affine curves forces the
     generic member to be `A^1`.
None of these is assumed here. `f_c` being a submersion is proved above; whether
it has connected fibres is exactly the non-compositeness of the pencil and is
NOT proved here.

## 3. Why (2) is worth having

`R10-05` note 14 gives the criterion `Diff(P,Q)=0`, an integral-different
statement about the generic `P`-fibre. (2) is a criterion of a different kind
about the generic leaf of the `Q^m/P^n` pencil: a single topological invariant,
computable from any resolution as `-sum_{escape} e_E d_E`, and zero exactly for
automorphisms. It also explains why every purely local or purely divisorial
budget in this lane has been consistent: `chi` and the different are two
bookkeepings of the SAME escape weight, which is why `13` found the escape
terms cancelling identically.

## First gap

`Sigma = 0`. Equivalently `chi(X_c)=0`, equivalently (TERM) of `14`. Theorem 1.1
is a reformulation with a new invariant, not an exclusion. The one genuinely new
handle it opens is the sign of `C` in (4).

## Controls

- `P=x, Q=y`: `X_c` is the punctured cusp `{y^m=cx^n} \ {0} ~= C^*`, so
  `chi=0`, `Sigma=0`, no escape divisor, `mu=1`, `C=0`; (4) reads `1=1`.
- `P=x, Q=y+x^2` and the other automorphism fixtures: same.
- A non-Keller map is outside the hypotheses (`Phi` is not etale, so `X_c` can
  be singular and `chi(X_c)=-B_fin-r_f` fails).

## Checker

`check_r11_euler_criterion.py`: verifies `chi(X_c)=0` for the automorphism
fixtures by explicitly parametrising the fibre as `C^*`; verifies the arithmetic
`chi = -B_fin - r_f = -sum e_E d_E` on symbolic divisor data; and verifies (3),(4)
as an identity in the symbols `mu, Sigma, C`; and verifies (5) as an identity in
the symbols `mu, lambda_Gamma, chi(Gamma), D_Gamma` together with the additivity
step, plus the bound `chi <= 1` for affine curves on explicit examples
(`A^1`, `C^*`, the cuspidal cubic, a nodal cubic); and verifies (7),(8) as
identities in symbolic divisor data with `d_E = deg(Phi|_E) w_Gamma`; verifies
Lemma 2d.1 symbolically (a singular point of `Q-cP` forces `J(P,Q)=0`); and
verifies (11),(12),(13) on the automorphism fixtures, where `C_c` is explicitly
`A^1` with `mu=1, g=0, r=1` and `Sigma=0`.
