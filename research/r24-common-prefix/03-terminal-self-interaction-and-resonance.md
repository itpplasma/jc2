# R24 packet 03 — the self-interaction row and the resonance form of leakage

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **JC2 OPEN**. Master session; checker `check_terminal_self_interaction.py`. Base: packets 02 (dichotomy) and R27 packets 08, 09.

## 1. Setting and the operator

Packet 02's literal finite terminal system, with `A_0=A`, `B_0=B`, `deg A=r`, `deg B=s`, `C(A,B)=C(W)`:

```text
D_k = sum_{i+j=k+1} i (A_i B_j' - B_i A_j'),
D_k = 0  (0 <= k < delta-2),   D_{delta-2} = kappa/alpha,          (T)
deg A_n <= r,  deg B_n <= s   (n <= delta-1, R27 packet 08 (14)).
```

Every row is `L(A_{k+1},B_{k+1}) = -F_k` with the fixed linear operator

```text
L : C[W]^2 -> C[W],   L(X,Y) = X B' - Y A' = g (X b - Y a),
g = gcd(A',B'),  A' = g a,  B' = g b,  gcd(a,b) = 1,
```

and `F_k` the bilinear forcing built from rows `1..k`. Since `gcd(a,b)=1`:

```text
ker L = C[W].(a,b),        im L = g.C[W],        coker L = C[W]/(g).      (1)
```

A polynomial tangent reparametrization `W -> W + c t^m` shifts `(A_m,B_m)` by `c.(A',B') = g c.(a,b)`, i.e. `h_m -> h_m + g c`. Hence the **gauge-invariant content of a tangent row** is the class

```text
[h_m] in ker L / gauge = C[W]/(g),                                        (2)
```

and the **solvability condition of a row** is the vanishing of the class of its forcing in `coker L = C[W]/(g)`. Leakage (`g` not dividing `h_m`) is a nonzero class (2); the Keller endpoint prescribes the class `[kappa/alpha] != 0` in `C[W]/(g)` whenever `g != 1`. This is the resonance / homological-equation form of packet 02: `L` is the homological operator, `g` its resonance locus, both kernel-mod-gauge and cokernel are the finite-dimensional space `C[W]/(g)` of dimension `deg g <= r-1`.

## 2. Self-interaction lemma

**Lemma A.** Let rows `1..m-1` be gauged to zero and `(A_m,B_m) = h_m (a,b)`. Then

```text
(i)  for m <= k <= 2m-2 the forcing F_k vanishes, so rows m+1..2m-1 are tangent:
     (A_n,B_n) = h_n (a,b)   (m < n <= 2m-1);
(ii) F_{2m-1} = m (A_m B_m' - B_m A_m') = m h_m^2 Wr(a,b),  Wr(a,b) = a b' - a' b.
```

*Proof.* A lower term of `D_k` has `i+j = k+1` with `i,j >= 1` and both rows nonzero, hence `i,j >= m`, hence `k+1 >= 2m`. For `k <= 2m-2` there is none, giving (i). For `k = 2m-1` the only pair is `i=j=m`, and `a h (b h)' - b h (a h)' = h^2 (a b' - a' b)`. QED.

The cross term of rows `m < n` first appears at row `m+n-1 >= 2m`, and the self-term of row `n` at `2n-1 > 2m-1`. So (ii) is the first nonlinear effect of the first leakage, and it is a pure square: the quadratic obstruction map

```text
Q_m : C[W]/(g) -> C[W]/(g),   [h] -> [m h^2 Wr(a,b)].                         (3)
```

## 3. Theorem: leakage is an early, resonant, quadratic event

**Theorem B (terminal chart only; corrected endpoint split).** In system (T) with `g != 1`, let `m` be the first leakage row (the first `m` with `g` not dividing `h_m`). Then

```text
2m-1 <= delta-2, equivalently m <= (delta-1)/2.                              (4a)
```

If the self-interaction occurs **strictly before** the Keller endpoint,

```text
2m-1 < delta-2,
```

then row `2m-1` is homogeneous and

```text
g | h_m^2 Wr(a,b).                                                            (4b)
```

If instead

```text
2m-1 = delta-2
```

(which can occur only for odd `delta`), the self-interaction is the endpoint row itself and the correct condition is the inhomogeneous congruence

```text
[m h_m^2 Wr(a,b)] = [kappa/alpha]  in C[W]/(g),                              (4c)
```

up to the fixed sign convention used in (T). It is **not** legitimate in this endpoint-resonant case to replace (4c) by divisibility by `g`.

*Proof.* If `2m-1 > delta-2`, Lemma A(i) leaves no lower forcing at the endpoint, so the endpoint would require a nonzero constant to lie in `im L=g.C[W]`, impossible for nonconstant `g). Thus (4a). Lemma A(ii) gives the first nonlinear forcing. When its row is homogeneous, solvability is exactly membership in `im L`, giving (4b). When it coincides with the endpoint, reduction modulo `g` equates that forcing class to the prescribed nonzero endpoint class, giving (4c). QED.

**Important scope.** In the strongest R24 sector used by the current plan, `u` is even and `delta=2v-u` is even. Hence equality in (4c) is impossible by parity, so every first leakage self-interaction occurs strictly before the endpoint and (4b) is valid there.

**Corollary C (simple common critical point, homogeneous self-interaction case).** Assume `2m-1<delta-2`. If `ord_omega g = 1`, leakage at `omega` requires `h_m(omega) != 0` and `Wr(a,b)(omega) = 0`. Since at such `omega`

```text
(A'',B'')(omega) = g'(omega) (a,b)(omega) != 0,
a B''' - b A''' = 2 g'(omega) Wr(a,b)(omega),
```

`Wr(a,b)(omega)=0` says exactly that `(A'',B'')` and `(A''',B''')` are parallel at `omega`. This is a **higher-degeneracy common critical point** of the terminal normalization; after suitable local target normalization it is compatible with ramphoid/higher cusp behaviour. The derivative-parallelism statement alone does not classify the analytic singularity type.

**Corollary D (even-`delta` / no endpoint-resonance case).** If `delta` is even, `g` is squarefree and `gcd(g, Wr(a,b)) = 1`, then (T) forces `g = 1` outright, i.e. packet 02's Branch I, with no native input. More generally, whenever the first possible leakage self-interaction is known to occur strictly before the endpoint, the same conclusion follows **provided** the preceding squarefree and `gcd(g, Wr(a,b)) = 1` hypotheses also hold. Strict timing alone only gives the divisibility condition (4b). For odd `delta`, the endpoint-resonant alternative (4c) must be treated separately.

## 4. Consequences for the standing packets

- R27 packet 09's control `A=W^2, B=W^3` has `g=W`, `Wr(a,b)=6`. It satisfies row `D_0` only. By Corollary D the full finite system (T) has **no** polynomial solution for it (checker P1). It remains a valid negative control against target-side pole counting, but it is not a leakage survivor of the terminal system.
- Packet 02 stated the leakage branch without constraint on `m` or `h_m`. Theorem B restricts it to `m <= (delta-1)/2`. In the current strongest even-`delta` sector it further restricts leakage to the resonant classes `[h]` with `Q_m[h]=0`. For odd `delta`, a separate endpoint-resonant branch `Q_m[h]=[kappa/alpha]` can occur and must not be discarded. Thus `R24_FIRST_LEAKAGE_DIVISIBILITY` is sharpened, in the even-`delta` sector, to excluding the higher-degeneracy common-critical classes in `ker Q_m` by native support, or realizing one by a native jet.
- Leakage is not a divisibility miracle to be proved row by row. It is the vanishing of a quadratic resonance class, and the endpoint is a prescribed nonzero class. The cohomological reading proposed in the second foreign-field sweep (Massey / anomaly / Livšic cycle) is therefore literal here: the "closed cycle" is the self-pairing at row `2m-1`, and the secondary obstruction is the map (3).

## 5. Predictions and checker

Written before the run. `check_terminal_self_interaction.py` solves (T) exactly (Gröbner over `Q`) with the degree bounds.

```text
P1  (2,3), B=W^3,       delta=4, g=W, Wr=6:            inconsistent
P2  (2,5), B=W^5+W^3,   delta=4, g=W, Wr(0)!=0:        inconsistent
P3  (2,5), B=W^5+W^4,   delta=4, g=W, Wr(0)=0:         consistent, leakage forced,
    endpoint class 15 c^3 = kappa/alpha with A_1 = 2c (hand: D_2 = 15 c^3 mod W)
P4  symbolic Lemma A for m=2 with generic a,b,g,h.
```

P3 is the sharpness witness: the finite terminal system alone admits leakage exactly through a degenerate cusp, so the terminal chart cannot decide leakage by itself, which is what packet 09 concluded from the other side.

## 6. On algebraic entropy and Laurentness (answer to the second sweep)

The precise statement, not the categorical one: (T) has no closed finite-state update from row `n` to `n+1`; the state is the whole truncated jet and `F_k` is a convolution over all lower rows. In the free-data parametrization (the classes `[h_1],...,[h_n]` plus particular solutions) row `n` is a polynomial of total degree at most `n` in the free data, by induction on the bilinear forcing; in a rational gauge `c_m = -h_m/g`, the pole order of row `n` at a root of `g` is at most `n . max_m (ord c_m)/m` by the partition bound of jet composition. Degree growth is linear and there are no denominators in the raw variables. So the entropy is zero and the Laurent property is trivial; neither carries information about (T). The information is in the finite resonance classes of sections 1-3.

## 7. Scope

Established at AUTHOR-PROOF scope after the 18 September correction: (1)-(3), Lemma A, corrected Theorem B with the homogeneous-versus-endpoint split (4a)-(4c), Corollaries C and D at their stated restricted scopes, and the three exact instances.

Not established: any statement in native `x,y` coordinates; exclusion of degenerate cusps from native support; `g = 1`; a polynomial inverse or a Keller counterexample.


## 8. Critical correction recorded after master audit

The first version of this packet incorrectly called row `2m-1` homogeneous whenever `2m-1 <= delta-2`. Equality is the Keller endpoint and is inhomogeneous. The corrected Theorem B above separates `2m-1<delta-2` from `2m-1=delta-2`. This does not change the current strongest R24 even-`delta` application, where equality is impossible by parity, but it invalidates the unrestricted wording of the old Theorem B/Corollaries C-D for odd `delta`. The checker instances all have `delta=4` and are unaffected.
