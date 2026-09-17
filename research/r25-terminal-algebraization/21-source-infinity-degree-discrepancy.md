# R25 source-infinity degree/discrepancy budget

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **OPEN**.

This note consumes the same-map source compactification requested after note 20.  It does not need to guess the individual line-at-infinity inertia cycles.  Instead, the constant Jacobian gives a lower bound on the *ordinary source line-at-infinity multiplicity* of every divisor over the generic target line at infinity.  Intersecting a generic target line with the literal RNS source plane then gives a degree budget.

The consequence is stronger than the six-sheet multiplier-one test:

```text
in the standing terminal (r,s)=(2,3), primitive-(1,2),
maximal-span squarefree even-u sector,

        3(u+v) >= mu + 10.                              (0.1)
```

Combining this with the already proved selected-node bound

```text
        mu >= 2(delta-1),   delta=2v-u,                 (0.2)
```

gives

```text
        v <= 5u-8.                                      (0.3)
```

In particular `e=delta-1=3` is impossible.  Since `u` is positive even and `v>u`, `delta=4` would force `(u,v)=(2,3)`.  Thus the entire first-index sector is excluded for **every** sheet degree, not merely for `mu=6` and not merely for Chau multiplier one.

No claim is made outside the stated R25 terminal sector.

## 1. Two projective planes and one common resolution

Keep the literal RNS coordinates `(x,y)` on the original source and `(P,Q)` on the target.  Compactify both affine planes by their ordinary projective lines

```text
L_s  subset P^2_source,
L_t  subset P^2_target.
```

Let `K=C(x,y)` and `L=C(P,Q)`.  Normalize `P^2_target` in `K`, and choose one smooth projective surface `W` dominating both that finite normalization and `P^2_source`.  Write

```text
pi: W -> P^2_source,
q : W -> P^2_target.
```

For a prime divisor `Z` on `W` dominating `L_t`, define

```text
a_Z = ord_Z(pi^* L_s),
k_Z = coeff_Z(K_W-pi^*K_(P^2_source)),
e_Z = ramification index over L_t,
f_Z = residue degree over L_t.                           (1.1)
```

Characteristic zero gives no defect, so at the generic point of `L_t`

```text
sum_(Z -> L_t) e_Z f_Z = mu.                            (1.2)
```

Put

```text
c_inf = sum_(Z -> L_t) f_Z >= 1.                        (1.3)
```

This `c_inf` is the number of cycles of the generic target-line inertia, counted with residue multiplicity.  The individual cycle type is not needed below.

## 2. Discrepancy lemma over the source line at infinity

### Lemma

Every divisor `Z` dominating the generic target line at infinity satisfies

```text
a_Z >= e_Z+1.                                           (2.1)
```

### Proof

First compare the two canonical differentials.  In a target chart at a generic point of `L_t`, choose coordinates `(r,s)` with

```text
L_t={s=0},
P=r/s,
Q=1/s.
```

Then

```text
dP wedge dQ = - s^(-3) dr wedge ds.                    (2.2)
```

At the generic point of `Z`, after an etale change in the residue parameter, write

```text
s=t^(e_Z),
r=phi(w)+O(t),
phi'(w) != 0 generically.
```

Hence

```text
ord_Z q^*(dP wedge dQ) = -3e_Z+(e_Z-1)
                        = -2e_Z-1.                      (2.3)
```

The Keller identity gives

```text
dP wedge dQ = kappa dx wedge dy,
```

so the same order is obtained from the source plane.  Since

```text
div_(P^2_source)(dx wedge dy)=-3L_s,
```

we have

```text
ord_Z pi^*(dx wedge dy)=k_Z-3a_Z.                       (2.4)
```

Thus

```text
k_Z-3a_Z = -2e_Z-1.                                     (2.5)
```

It remains to use the fact that `Z` is exceptional over the ordinary source plane.  In the literal `(2,3)` RNS sector

```text
deg P=2(u+v) < 3(u+v)=deg Q,
```

and the top homogeneous part of `Q` is the nonzero monomial `beta x^(3u)y^(3v)`.  Therefore the generic point of the strict source line `L_s` maps, under the unresolved projective rational map, to the single target point `[0:1:0]`; it does **not** dominate `L_t`.  Any divisor dominating the generic point of `L_t` is consequently exceptional over a point of `L_s`.

For such an exceptional divisorial valuation one has

```text
k_Z >= a_Z.                                              (2.6)
```

For completeness, this is the elementary point-blowup induction.  On the strict transform of `L_s` the pair `(a,k)` is `(1,0)`.  The first exceptional divisor has `(a,k)=(1,1)`.  Blowing up a point on one exceptional component replaces `(a,k)` by `(a,k+1)`; blowing up an intersection of two components replaces it by `(a_1+a_2,k_1+k_2+1)`.  If one of the two components is the strict transform of `L_s`, its pair is `(1,0)` and the new exceptional pair still satisfies `k>=a`; if both are exceptional the inequality is even stronger.  Any divisorial valuation centered on `L_s` is extracted by such a sequence.

Combining (2.5) and (2.6),

```text
2e_Z = 3a_Z-k_Z-1 <= 2a_Z-1.
```

The left side is even, so

```text
2e_Z <= 2a_Z-2,
```

which is (2.1).  QED.

### Summed consequence

Multiplying by residue degrees and using (1.2),

```text
A_inf := sum_(Z -> L_t) a_Z f_Z
       >= sum (e_Z+1)f_Z
       = mu+c_inf
       >= mu+1.                                         (2.7)
```

This is the same-map source-infinity input that was missing from note 20.  It is stronger as a degree budget than merely knowing that the inertia permutation is odd.

## 3. Generic target-line pullback gives an exact source degree identity

Choose a projective target line `ell` generically so that

- its point on `L_t` is generic and is not the common infinity point of the nonproper curves;
- it meets every affine nonproper component transversely in its smooth locus;
- it avoids every target point which is the image of a contracted source-resolution divisor;
- its affine equation has nonzero `Q` coefficient.

Then the source affine pullback curve

```text
Gamma = {ell(P,Q)=0} subset A^2_source
```

has literal degree

```text
deg Gamma = deg Q = 3(u+v),                             (3.1)
```

because the top monomial `beta x^(3u)y^(3v)` cannot cancel against the lower-degree `P` term for such a line.

Let `Gamma_tilde` be its strict transform on `W`.  By the genericity conditions, no divisor contracted by `q` is a component of `q^*ell`, and

```text
Gamma_tilde = q^*ell
```

as the moving curve relevant to the intersection below.  Projection to the source plane gives

```text
3(u+v)
 = Gamma_tilde . pi^*L_s.                               (3.2)
```

Let `E_j` be an affine boundary divisor mapping to an irreducible nonproper component `D_i`, with residue degree `f_j`, and put

```text
a_j=ord_(E_j)(pi^*L_s).
```

A generic `ell` meets `D_i` in `deg D_i` affine smooth points, so

```text
Gamma_tilde . E_j = f_j deg D_i.                        (3.3)
```

Every retained divisor lying in the original affine source has source-infinity coefficient zero.  Divisors contracted to target points were avoided.  The strict source line itself maps to a target point and is likewise avoided.  Therefore (3.2) decomposes as the exact nonnegative sum

```text
3(u+v)
 = sum_(affine boundary E_j) a_j f_j deg D_i
   + sum_(Z -> L_t) a_Z f_Z.                            (3.4)
```

The second sum is `A_inf` from (2.7).

## 4. The selected cubic already costs six source-degree units

For the selected R25 boundary `E_0`, the primitive `(1,2)` chart before terminal recentering is

```text
x=t z,
y=t^(-2) z^(-1),
```

and terminal recentering has

```text
z=alpha+t^delta W+...,
alpha != 0.
```

Near the ordinary source infinity point `[0:1:0]`, the local equation of `L_s` is `1/y`, hence

```text
1/y=t^2 z,
```

and therefore

```text
a_0=2.                                                   (4.1)
```

The selected boundary has residue degree `f_0=1` and its target image is the terminal rational nodal cubic

```text
D_0: Y^2=X(beta X+b)^2,
deg D_0=3.                                               (4.2)
```

Its contribution to (3.4) is exactly

```text
a_0 f_0 deg D_0 = 2*1*3 = 6.                           (4.3)
```

## 5. The forced second branch component costs at least three more

Note 14 proves for the same noninvertible terminal map that `D_0` cannot be the whole finite-normalization branch locus.  Hence there is at least one additional affine nonproper component `D_1` and at least one affine boundary divisor `E_1` mapping onto it.

Any such divisor is exceptional over source infinity, so

```text
a_1>=1,
f_1>=1.                                                 (5.1)
```

Chau's one-point-at-infinity theorem in the already imported RNS frame gives the normalization coordinate-degree ratio `(2,3)`.  Thus for some positive integer multiplier `m_1`,

```text
deg D_1 = 3m_1 >=3.                                     (5.2)
```

No multiplier-one assumption is being made here.  Consequently the second component contributes at least

```text
a_1 f_1 deg D_1 >=3.                                    (5.3)
```

to (3.4).  Any further component only strengthens the inequality.

Combining (2.7), (3.4), (4.3) and (5.3) gives

```text
boxed:
3(u+v) >= 6+3+(mu+1)=mu+10.                             (5.4)
```

This is the advertised source-degree inequality.

## 6. Consume the selected-node rank bound

The selected nodal cubic has two normalization branches at its node.  The finite-flat local calculation already proves

```text
mu >= 2e,
e=delta-1,
delta=2v-u.                                              (6.1)
```

Insert (6.1) into (5.4):

```text
3u+3v >= 2(2v-u-1)+10
         =4v-2u+8.
```

Hence every survivor in the standing terminal sector must satisfy

```text
boxed: v <= 5u-8.                                        (6.2)
```

Now `u` is positive even and `v>u`.  If `e=3`, then `delta=4`, so

```text
2v-u=4.
```

The only positive even-`u`, `v>u` solution is

```text
(u,v)=(2,3).                                             (6.3)
```

But (6.2) would require `3<=2`, impossible.  Therefore

```text
boxed: e=3 is impossible in the standing R25 terminal sector.  (6.4)
```

Equivalently, the entire `u=2` sector is empty.  Since `delta` is even here, the next possible selected ramification index is

```text
e>=5,
```

and the node rank bound jumps to

```text
mu>=10.                                                  (6.5)
```

The previous `mu=6`/S6/multiplier-one braid analysis remains a valid conditional stress test and control packet, but it is no longer a live survivor once (5.4) is consumed.

## 7. Controls and scope guards

1. **Triangular automorphisms do not falsify the discrepancy lemma.**  For an unequal-degree triangular automorphism, the generic target-line divisor is exceptional over source infinity with large `a_Z`; (2.1) is compatible with `mu=e=1`.
2. **No claim that `a_Z=e_Z+1` is made.**  Only the lower bound is used.
3. **No target-only infinity argument is used.**  The key quantity `a_Z` is the coefficient of the ordinary *source* line at infinity on a common resolution.
4. **No multiplier-one assumption is used for `D_1`.**  Only `deg D_1>=3` is consumed.
5. **The generic line must avoid the common target infinity point of the nonproper curves.**  Then all `deg D_i` intersections are affine and (3.3) is literal.
6. **The proof is sector-specific.**  It uses the terminal `(2,3)` target component, the primitive `(1,2)` selected source valuation with `a_0=2`, the forced existence of another branch component, and the literal RNS degree `deg Q=3(u+v)`.

## 8. Revised frontier

The line-at-infinity inertia table of note 20 is now superseded as the primary producer for `e=3`: the source discrepancy budget rules out that entire numerical sector before a cycle type must be chosen.

The next live numerical region is

```text
u positive even,
v>u,
v<=5u-8,
e=2v-u-1>=5,
mu>=2e,
mu<=3(u+v)-10.                                          (8.1)
```

The smallest point is

```text
(u,v,e)=(4,5,5),
10<=mu<=17.                                              (8.2)
```

The highest-value continuation is to sharpen (3.4), rather than return immediately to unrestricted braid enumeration: compute the ordinary source-line coefficients `a_j` of the forced non-selected affine boundary divisors, or strengthen `a_Z>=e_Z+1` using the actual RNS resolution tree.  Any one-unit improvement in the affine or infinity contribution propagates directly to a strict numerical exclusion.

Terminal verdict: **OPEN**.