# W16 strict delta-one: forced correction ODE

25 September 2026. Exact classification of the first correction equation in
the reviewed selected-chart strict-degree carrier. **AUTHOR-PROOF; independent
review pending.** This is not a full coefficient-pair obstruction.

## Frontier packet

- **Claim:** Under the reviewed strict-case coefficient hypotheses, solve the
  exact first-correction equation at `delta=1`, retaining its nonzero forcing.
- **Carrier:** `q_chart=1,n=3,beta=s`, `I=S intersect T`, with one fixed pair
  `P,Q in I`, exact `J(P,Q)=kappa in C*`, and the leading forms and degree
  notation of `strict-residual/result.md`.
- **Established input:** The strict residual result and its two scoped audits
  give the exact order-one equation and the common-power relation at order
  zero. Their exact hashes and the current task capsule are frozen in
  `freeze.json`.
- **Result:** The equation reduces to `2 S Z' + S' Z = eta`, where `eta != 0`
  and `S` is a polynomial of degree at most six determined by the root orders
  of the common leading coefficient. Polynomial solutions, finite residue
  obstructions, the infinity term, and an exact finite rational-solvability
  test are given below.
- **First gap:** ODE solvability does not impose `B^h-lambda A^k`, the lower
  Jacobian coefficients, or all exact `I`-membership rows simultaneously.
- **Falsifier:** A counterexample to the canonical equation, root-order
  reduction, finite-pole bound, or exactness criterion under the frozen
  hypotheses.
- **Forbidden inference:** Do not drop the nonzero right-hand side, infer that
  `Z` is polynomial, or promote an ODE solution to a full `P,Q` pair.

## Exact forced equation

Use the reviewed notation

```text
L=hk-h-k, p=dh, q=dk, w=dL+1+delta,
A_0=alpha*r^h, B_0=beta*r^k, G_0=[t^w]W != 0,
W=Q^h-(beta^h/alpha^k)P^k.
```

At `delta=1`, the order-one Jacobian coefficient is not homogeneous. With
`Z=G_1/G_0-(w/p)A_1/A_0`, the reviewed exact identity is

```text
p*Z' + (A_0'/A_0)*Z
    = -h*kappa*B_0^(h-1)/(A_0*G_0).                 (1)
```

Here `w=dL+2`. In particular the right side of (1) is nonzero in `C(s)`.

The order-zero equation gives
`w*A_0'*G_0-p*A_0*G_0'=0`, so `G_0^p/A_0^w` is constant. Let `a_i` be the
distinct roots of `r`, of multiplicities `m_i`; if `M=deg_s(r)>0`, then

```text
ord_(a_i)(G_0) = (w/d)*m_i,
d divides 2*m_i,                                  (2)
```

because `ord_(a_i)(A_0)=h*m_i` and `w=dL+2`. Set

```text
S(s)=prod_i (s-a_i)^(2*m_i/d),
```

up to a nonzero scalar. Then `S` is a polynomial, `deg(S)=2M/d<=6`, and
the divisor and degree of `G_0` give

```text
G_0=c*r^L*S,       c in C*.                       (3)
```

For `M=0`, take `S=1` and `c=G_0/r^L`; (3) still holds. Since
`A_0'/A_0=h*r'/r` and `S'/S=(2/d)r'/r`, substituting (3) into (1) and
using `k(h-1)-h=L` yields

```text
2*S*Z' + S'*Z = eta,
eta = -2*kappa*beta^(h-1)/(alpha*c*d) != 0.       (4)
```

This is the full forced ODE for the first correction. It does not use a
homogeneous next-coefficient relation.

## Polynomial solutions

Let `n=deg(S)` and suppose `Z` is polynomial of degree `m`. For `n>=1`, the
leading term of the left side of (4) has degree `m+n-1` and coefficient
`(2m+n)*lc(S)*lc(Z)`, which is nonzero. It can be constant only for
`(n,m)=(1,0)`. For `n=0`, (4) is a constant-coefficient derivative.
Therefore:

```text
n=0:  S=c0 != 0,  Z=eta*s/(2*c0)+C,  C in C;
n=1:  S=a*(s-s0), a != 0,  Z=eta/a (the unique rational solution);
n>=2: no polynomial solution.
```

Thus for nonconstant `r`, a polynomial `Z` is possible only when
`2M/d=1`; this says nothing by itself about actual pairs, since the defined
`Z` is only known to be rational.

## Rational solutions, residues, and infinity

Choose a square root `Y` of `S` on its normalization. Equation (4) is
equivalent to the meromorphic differential identity

\[
\mathrm d(YZ)=\frac{\eta}{2}\,\omega,\qquad \omega=\frac{ds}{Y}.
\tag{5}
\]

For square `S=Y^2` this is an equation of rational differentials on each
rational sheet. Otherwise it is on the connected double cover `Y^2=S`.
Consequently a rational solution exists exactly when `omega` has a
meromorphic primitive in this function field; any such primitive can be
chosen anti-invariant under `Y -> -Y`, hence is `Y*Z` with `Z in C(s)`.
Equivalently, `S` is a square exactly when every multiplicity `m_i` of `r`
is divisible by `d`; this is the same `r`-is-a-`d`th-power condition that
makes `A_0` a `p`th power. Every exact meromorphic differential has zero
residues.

Write `S=c0*prod_i (s-a_i)^(nu_i)`, with `sum nu_i=n<=6`.

- If `nu_i` is odd, the point over `a_i` is branched. In its parameter
  `s-a_i=t^2`, `omega` has a Laurent expansion with only even powers of `t`,
  so its residue is zero.
- If `nu_i=2k`, there are two points over `a_i`. Put
  `U_i(x)=S(a_i+x)/x^(2k)`, where `U_i(0)!=0`. Their residues are

  ```text
  +/- [x^(k-1)] U_i(x)^(-1/2).                    (6)
  ```

  Both must vanish. Formula (6) includes every finite residue obstruction;
  repeated roots cannot be treated as independent adjustable local
  solutions.
- At infinity, if `n=2`, there are two points with residues
  `+/-1/sqrt(lc(S))`, so no rational solution exists. For `n=0`, or
  `n=1,3,4,5,6`, the infinity residue is zero. Indeed, for even `n`,
  `t=1/s` gives `omega=-lc(S)^(-1/2)*t^(n/2-2)*(1+O(t))*dt`; only `n=2`
  has a `t^(-1)` term. For odd `n`, `s=t^(-2)` gives
  `omega=-2*lc(S)^(-1/2)*t^(n-3)*(1+O(t^2))*dt`, whose exponents are even.

When the normalized double cover has genus zero (the number of odd `nu_i`
is at most two; square `S` is the split case), zero residues are also
sufficient for rational solvability. At positive genus, zero residues remain
necessary but one must also kill the de Rham class, equivalently all periods;
here the genus is at most two because `n<=6`.

There is also a finite exact algebraic criterion covering every case, without
mistaking residue cancellation for exactness. A rational solution cannot
have a pole away from a zero of `S`. At a root of multiplicity `nu`, a pole
of order `e` would give leading coefficient `nu-2e` at order
`nu-e-1`; if `e>=nu`, this is a nonzero pole, impossible. Hence the
denominator divides

```text
D_S=prod_i (s-a_i)^(nu_i-1).                     (7)
```

If `n>=2`, a nonzero polynomial part of `Z`, of degree `m>=0`, would give
the uncancellable leading term of degree `m+n-1>0` in (4), so `Z` is proper.
Write `Z=U/D_S` with
`deg(U)<deg(D_S)`. Rational solvability is therefore equivalent to the
finite polynomial identity

```text
2*S*(U'*D_S-U*D_S') + S'*U*D_S = eta*D_S^2.       (8)
```

Writing `U=eta*V` normalizes the right side of (8) to `D_S^2`; this is a
finite linear system in the coefficients of `V`, necessary and sufficient,
not a bounded-jet test. In particular, if
`S` is squarefree and `n>=2`, then `D_S=1`, so (8) has no nonzero proper
solution. For `n=2`, (6) or the infinity residues already exclude all root
patterns.

If one rational particular solution exists, all rational solutions are
`Z_0+C/Y` when `S` is a square, and only `Z_0` when `S` is not a square:
the homogeneous equation has solutions `C/Y`, rational exactly in the square
case. This distinction is another reason not to erase the forcing in (4).

Examples check the scope of the obstruction. `S=(s-a)^2` has a nonzero
residue and no rational solution. In contrast, `S=s^3(s-1)` admits
`Z=eta/s^2`, since direct substitution gives
`2*S*Z'+S'*Z=eta`. These are ODE-level examples only; neither asserts a full
Keller pair.

## W16 consequence and remaining gap

This removes the idea that the `delta=1` coefficient is homogeneous and
classifies its polynomial and rational obstruction tests. It does not
exclude `delta=1`: the allowed source-root data can give nonzero forcing with
a rational `Z`, as the exact equation criterion and example show. The
first two reviewed membership equations still only yield

```text
Z = (1/s^2)*(R_W/G_0 - (w/p)*R_P/A_0),
deg(R_W)<=3*w-1,  deg(R_P)<=3*p-1,
```

and do not imply that `Z` is polynomial or that its residues violate (6).
The full system must still impose `B^h-lambda*A^k`, every lower Jacobian
coefficient, and every `H_j` membership row for the same `P,Q`.

- **Established here:** Exact forced ODE (4); root-order divisibility and
  polynomial `S` of degree at most six; polynomial-solution classification;
  all finite and infinity residue obstructions; exact finite rational
  solvability criterion (8).
- **First unresolved implication:** ODE or residue solvability plus the
  remaining identities and all `I`-membership equations implies a
  contradiction.
- **Next discriminating test:** For each allowed root-multiplicity partition
  of `deg(S)<=6`, apply (8) and the full first exact membership equations to
  one common coefficient system. Keep residue-compatible families as
  controls; do not turn an ODE solution into a source pair.
- **Nonclaims:** No actual source/chart admission, no `q_chart>1` transfer,
  no literal `C[P,Q]` integrality, no complete strict-case exclusion, no
  target-only descent, and no unrestricted JC2 conclusion.
