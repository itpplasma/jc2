# The top D-adic coefficient

> **RETRACTED IN PART, 17 September 2026, same day.** Section 1's identification
> of the top equation as `J(D,E_{s-1})=0` is WRONG, and section 3's transfer is
> refuted. Both were caught in review and both falsifiers are verified in
> `check_dadic_carry.py`. What survives is section 2's classification, as a
> conditional, and the reframed question at the end. Read the retraction first.

17 September 2026. AUTHOR-PROOF; the symbolic checks are in
`../r18-literature-constraints/constraints.py`. Terminal verdict: OPEN.

## 1. What the highest equation actually says

In the approximate-root frame `D = delta_r(P)`, `P = D^r + R`,
`Q = sum_{i<=s} E_i D^i` with `E_s = beta`, expand the Jacobian. Using
`J(D^r, D^s) = 0`,

    J(P,Q) = r D^(r+s-2) J(D, E_{s-1})
             + beta s D^(s-1) J(R,D)
             + (terms from E_i, i < s-1, and from J(R, .)).

Since `r >= 2`, the exponent `r+s-2` strictly exceeds `s-1`, so the FIRST term
is the top of the D-adic order. Verified symbolically for
`(r,s) = (2,3), (3,4), (2,5), (3,5)` on an explicit polynomial `D`: the
predicted term has the same total degree as `J(P,Q)` and strictly dominates the
remainder in every case.

**This was wrong.** Comparing TOTAL DEGREES does not identify the top channel
of the REDUCED D-adic expansion. `J(R,D)`, `J(D,E_{s-1})` and `J(R,S)` need not
have `y`-degree below `deg_y D`, so division by `D` carries them into higher
channels and distinct terms collide there.

Verified falsifier: `D = y^2 + x`, `r=2`, `s=3`, `R = xy`, `E_2 = -3y`, so
`P = D^2 + xy` and `Q = D^3 - 3y D^2`. Here `D` is genuinely the square
approximate root, `deg_y(P - D^2) = 1 < 2`, and `J(D,E_2) = -3` is NONZERO. But
`J(R,D) = 2y^2 - x = 2D - 3x`, so the two nominal top terms are `-6D^3` and
`6D^3 - 9xD^2`, whose `D^3` parts cancel exactly. The true reduced expansion of
`J(P,Q)` has top index 2, not `r+s-2 = 3`.

**The real task is to compute the TRUE highest canonical channel**: write
`R = sum_{i<=r-2} A_i D^i` and `S = sum_{j<=s-1} E_j D^j` with every
`deg_y A_i, deg_y E_j < deg_y D`, reduce everything modulo `D` FIRST, and only
then read off the highest coefficient. It will mix `J(D,E_{s-1})`, `J(R,D)`,
`J(R,S)` and possibly lower `E_j` through carries. The referee's Faber channels
`c_m` may be the safer basis, being canonical scalar coordinates rather than
unreduced `D`-power expressions.

## 2. The classification this forces

`J(D,E) = 0` says `E` lies in the kernel of the derivation `J(D, .)`. Over
`C[x,y]` that kernel is `C[h]` for a single polynomial `h` - the primitive
generator - and `D` itself lies in `C[h]`. Two cases:

- **`D` primitive** (`h = D` up to an affine change). Then `E_{s-1} in C[D]`,
  and `deg_y E_{s-1} < deg_y D` forces `E_{s-1}` to be a **constant**. One
  further equation must then kill that constant; the natural candidate is that
  a nonzero constant here is a Tschirnhausen shift of `D`, which the
  approximate root has already normalized away. **Not yet proved.**
- **`D` composite**, `D = phi(h)` with `deg h < deg D`. Then every element of
  `C[h]` of low enough `y`-degree satisfies the equation, and a **nonzero
  `E_{s-1}` genuinely survives this stage**. Checked: for
  `D = (xy+1)^2 + 3(xy+1)`, both `h = xy+1` and `h^2` are annihilated by
  `J(D, .)`, and `deg_y h = 1 < 2 = deg_y D`.

So the real question is not "is `E_{s-1}` zero" but:

    can delta_r(P) be COMPOSITE for an RNS survivor?

## 3. Why that question may be answerable

If `D = phi(h)` with `deg phi >= 2`, then for every `c`,

    D - c = phi(h) - c = prod_i (h - a_i),   phi(T) - c = prod_i (T - a_i),

which is a product of at least two nonconstant factors. **A composite
polynomial has reducible fibres.** Contrapositive: if every fibre of `D` is
irreducible, `D` is not composite, and case one applies.

**The transfer is REFUTED as stated.** `P = x + (y^2+y)^2`, `Q = y` is an actual
automorphism with `J = 1`; every fibre `P - c` is linear in `x` and therefore
irreducible; and `delta_2(P) = y^2 + y = phi(y)` is composite, with `y` itself
in the centralizer. So irreducible fibres of `P` do NOT force the approximate
root to be non-composite, and Kaliman's hypothesis alone cannot supply the
transfer.

What survives: the witness has `deg Q | deg P`, the classically reducible case
`r=1` that our own standing control forbids relying on. So the question under
the NONDIVISIBLE RNS hypotheses is still open, and constructing a nondivisible
witness would be as valuable as proving the transfer. Note also that this
repository has no imported theorem asserting affine-fibre irreducibility of
approximate roots; Abhyankar-Moh 7.1 is irreducibility over `K((x))`, i.e. at
infinity, which is a different statement.

## 4. The programme, in order

1. Derive the top D-adic equation with all lower contributions retained, not
   just the leading comparison of section 1.
2. Classify `E_{s-1}` from `J(D,E_{s-1}) = 0` and `deg_y E_{s-1} < deg_y D`:
   constants in the primitive case, `C[h]` in the composite case.
3. Decide whether `delta_r(P)` can be composite, through fibre irreducibility,
   and whether Kaliman's hypothesis transfers from `P` to `D`.
4. Only then, kill the surviving constant and derive the actual complexity
   decrease.

Step 3 is the crux, and it is the second place today where Kaliman's free
hypothesis turns out to be the load-bearing input.

## 5. A correction in the other direction

It has been objected that "finite parameterization" is dangerous because the
`E_i` could have unbounded `x`-degree. That is right in the general monic-`y`
frame, where only `deg_y` is controlled. It is **not** right inside RNS: there
the supports lie in the closed rectangles, so `deg_x Q <= s u` bounds every
`E_i` in both variables, and the parameterization really is finite-dimensional
for fixed `(u,v,r,s)`. The caution applies to the frame, not to the survivor.

OPEN
