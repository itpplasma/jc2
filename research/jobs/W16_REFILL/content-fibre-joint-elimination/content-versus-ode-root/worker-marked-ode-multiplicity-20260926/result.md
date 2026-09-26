# Marked content/ODE root: multiplicity intersection

26 September 2026. **Narrowing only; full same-array compatibility remains open.**
This intersects the reviewed v4 reversed-array fibre equations with the reviewed
strict-delta-one Wronskian/ODE rows, retaining one unchanged pair, both possible
content endpoints, all power/Jacobian rows, literal membership, polynomial
termination, and `kappa != 0`.

At a content root `a`, let `m=ord_a(r)` and `nu=ord_a(S)`. The reviewed content
fibre theorem gives `m>=d`; the reviewed ODE support identity gives
`d*nu=2*m`. Thus `nu>=2`: a content root cannot be a simple ODE root. This is a
necessary compatibility condition, not a contradiction. It preserves the exact
support identification and does not infer that an `Xi` zero is a critical point.

The reviewed ODE multiplicity list has no multiplicity two. With its parity
restriction, odd `d` requires even `nu`, so a marked content root has `nu>=4`;
even `d` permits the listed `nu=3` as its smallest possible value. Combining this
with `p=dh` and the reviewed Wronskian coefficient identity gives, at a P-zero
content root,

```text
ord_a(A_1) = nu*(p/2 - 1) + 1.
```

At a Q-zero content root the symmetric identity is

```text
ord_a(B_1) = nu*(q/2 - 1) + 1.
```

Consequently the smallest allowed local order is at least `10` (even `d`,
`nu>=3`, `d>=4`, `h` or `k>=2`); for odd `d>=3` it is at least `9`. The v4
exact fibre rows remain `G(a,z)=z^(w-h)(c+ez)^h` for P-zero and
`G(a,z)=-lambda*z^(w-k)(c+ez)^k` for Q-zero, with `c!=0` and `w>h,k`.
They agree with polynomial termination and impose the already-known initial
coefficient zeros. The local high vanishing of `A_1` or `B_1` does not by itself
conflict with those fibre equations.

The full literal membership equations couple these same coefficients at the
other endpoint `u=0`; the reviewed system contains no implication that turns
these local `s=a` orders into a forbidden low-u coefficient. I have not
eliminated them against the complete power array, every Jacobian row, both
content endpoint specializations, and all `H^P_j,H^Q_j`. In particular, no
full compatible array or full-array separator follows from this narrowing.

**First missing bridge / next falsifier.** For an allowed ODE multiplicity
profile with a marked content root, substitute the forced order of `A_1` (or
`B_1`) and the exact v4 fibre row into the same arrays `R,J,H`, then eliminate
the first non-top membership rows `j=p-1,q-1` together with `R_2,E_2` and
continue through termination. A contradiction must retain the opposite endpoint
rows and `kappa!=0`; a survivor must satisfy every row for one unchanged pair.
The `Pi=1` boundary remains separate.

Scope: selected reviewed q=1 strict delta-one carrier only. No source admission,
universal coverage, or W16/JC2 conclusion is asserted.
