# Independent audit: strict-delayed homogeneous chain

**Verdict: PASS WITH SCOPE.** I independently recover the all-order triangular
recurrence and its homogeneous integration constants. The root multiplicity
criterion for rationality and the divisor of each rational homogeneous term
are correct. The packet correctly stops before asserting that a homogeneous
prefix extends to one polynomial pair satisfying the exact power, Jacobian,
and membership equations.

## Derivation

Fix the same finite arrays `A,B,G` for one pair, and set
`Y=A/A_0`, `X=G/G_0`, `a=log(Y)=sum a_i z^i`, and
`U=log(X)-(w/p)log(Y)=sum u_i z^i`. Dividing the exact `J(P,W)` identity by
`AG` gives

```text
z*(A_s/A)*U_z + (p-z*A_z/A)*U_s
    = -h*kappa*z^delta*B^(h-1)/(A*G).
```

Since `A_s/A=A_0'/A_0+a_s` and `A_z/A=a_z`, the coefficient of `z^ell`
is

```text
p*u_ell' + ell*(A_0'/A_0)*u_ell
 = sum_(i=1)^(ell-1) [i*a_i*u_(ell-i)'-(ell-i)*a_i'*u_(ell-i)]
   - h*kappa*[z^ell](z^delta*B^(h-1)/(A*G)).
```

The convolution terms retain every earlier nonzero coefficient. For
`ell<delta` the last term vanishes. In the coordinate
`theta=z*A^(-1/p)`, the vector field on the left annihilates `theta` and has
`s`-coefficient with constant term `p`; induction therefore gives
`U=sum_(r=1)^(delta-1) C_r*theta^r+O(theta^delta)`, with `C_r in C`.
This is a formal prefix for the fixed arrays, not a pair-existence result.

The order-zero equation and `rho=gcd(p,w)` imply
`A_0=a_0 V^(p/rho)`, `G_0=b_0 V^(w/rho)` for a common polynomial `V`.
Thus the homogeneous solution at order `ell` is
`C_ell V^(-ell/rho)`. For nonconstant `V=const*product_x(s-x)^(m_x)`, a
nonzero homogeneous term is rational exactly when `rho` divides
`ell*m_x` at every finite root; the
infinity condition follows by summing the finite multiplicities. When
rational, its divisor has a pole of order `ell*m_x/rho` at each such root
and a zero of order `ell*deg(V)/rho` at infinity. For constant `V`, the
homogeneous freedom is a constant. These statements classify the ODE
freedom. The `u_ell` are logarithmic ratios and need not be polynomials;
polynomiality of `A,B,G` and membership in `I` remain conditions on the full
coefficient arrays, including every `H_j` row.

## Hostile controls and boundary

- The reviewed `delta=1` family with `X=s^3*t^2`, `P=X^h+1`, and the finite
  truncated binomial `Q` satisfies the power identity and every membership
  row, but has `J(P,Q)=0`. For `h=2,k=3`, this is `P=X^2+1`,
  `Q=X^3+(3/2)X`. It violates both the nonzero constant-Jacobian premise and
  the delayed range `delta>=2`; it falsifies arguments using only the power
  identity and membership, not this recurrence under its hypotheses. Its
  reviewed first-order tangent obstruction likewise does not address higher
  order deformations or unrelated pairs.
- The reviewed arbitrary-jet family lies in `I` and matches any fixed
  boundary-`u`-jet after increasing its truncation index, while its full
  determinant is `1-(m+1)*(v/a0)^m`, nonconstant. It does not satisfy the
  exact constant-Jacobian premise. It rules out conclusions from finite jets
  and membership alone, not the complete same-pair system used here.
- The separate `delta=3`, zero-J resonant control realizes a nonzero
  homogeneous constant with the exact power identity and all membership
  rows. Its zero Jacobian leaves the forced nonzero-`kappa` bridge open.

The first unresolved bridge remains compatibility or exclusion of one finite
coefficient array satisfying (1), (2) with `kappa!=0`, and every membership
row. No delay bound, full-pair inference, chart admission, `q>1` transfer,
literal `C[P,Q]` integrality, or W16 conclusion follows.

## Freeze check

The candidate result and patch hashes match its `freeze.json`; every cited
source hash also matches the worktree. Its declared base commit exists and is
an ancestor of the audit checkout. The result remains untracked in the shared
worktree; this review is stored separately and makes no change to the
candidate files.
