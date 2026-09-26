# Full-row recurrence at a simple common bottom root

26 September 2026. This test assumes one actual same-source pair in the
selected `[3,1]`, `delta=1`, `c2 != 0`, even `d >= 4` branch, with all
literal membership rows, the complete ordinary and reversed power system,
the complete Jacobian system, both endpoint equations, and the prescribed
end coefficients imposed. It tests the common-root stratum
`a_0(alpha)=b_0(alpha)=0` with both roots simple. The result is a local
no-go for this discriminator: every same-array recurrence numerator has the
full local factor of `r'` automatically. This does not solve the arrays or
exclude the global common-root stratum.

## Exact local order calculation

Let `x=s-alpha`, `a_0=A*x+O(x^2)`, `b_0=B*x+O(x^2)`, where `AB != 0`.
Keep coprime `h,k >= 2`; hence `h != k`. For
`r=b_0^h-a_0^k`, the unique lower exponent term cannot cancel, so

```text
ord_alpha(r)  = m0 := min(h,k),
ord_alpha(r') = m0-1,
ord_alpha(c2) = 1,
```

where the last leading coefficient is `AB*(h-k) != 0`. Thus the active
`r' != 0`, `c2 != 0` assumptions remain in force. Swapping output roles
exchanges `h,k`, `a_i,b_i`, and reverses the sign of `c2`; these orders are
unchanged.

For each row `n >= 1` of the unchanged arrays, the exact ordinary power and
Jacobian equations give the previously derived identity

```text
r'*a_n = N_a,n = a_0'*R_n - (h/n)*b_0^(h-1)*tau_n,
r'*b_n = N_b,n = b_0'*R_n - (k/n)*a_0^(k-1)*tau_n,
R_n = h*b_0^(h-1)*b_n - k*a_0^(k-1)*a_n.
```

All entries and `tau_n` are regular polynomials at `alpha`. The exact power
row implies

```text
ord_alpha(R_n) >= min(h-1,k-1) = m0-1.
```

Consequently `a_0'*R_n` and `b_0'*R_n` have order at least `m0-1`;
`b_0^(h-1)*tau_n` and `a_0^(k-1)*tau_n` do too. Therefore

```text
ord_alpha(N_a,n), ord_alpha(N_b,n) >= m0-1 = ord_alpha(r')
```

for every row. This includes `n=1`, the first free row and every later
ordinary row. For `n>w`, the same conclusion applies to the actual zero
support equations `g_n=0`, because `R_n=-ell_n` still equals the two bottom
terms by the full power identity. Rows beyond an array endpoint use its
actual zero coefficient. Reversed-power rows and prescribed endpoints are
already in the same finite arrays and do not change this local estimate.

The complete `H` membership rows are also retained in this argument: they
ensure these are polynomial coefficient arrays, but supply no additional
local vanishing requirement once the full power row above is used. The two
endpoint identities are consistent with the stated orders and impose no
stronger order at this simple common root.

## Disposition

At every simple common root, divisibility of the `B_n` numerators by the
local `r'` factor is automatic for the full same-array rows, in both output
orientations. Thus rootwise testing of these residual cells, including the
`n>w` support cuts, cannot exclude this stratum. This does not establish
divisibility by other factors of `r'`, construct a compatible array, or
compare all rows globally; the full membership, power, Jacobian and endpoint
system remains unresolved. No source exclusion or parent promotion follows.
