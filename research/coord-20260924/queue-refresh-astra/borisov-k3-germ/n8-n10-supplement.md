# Residual cover-degree bound for the marked multiplicity-four germ

24 September 2026. **AUTHOR-PROOF; conditional source entrance; fresh
independent review pending.** This is a separate supplement to
`result.md`; it does not edit or replace the frozen `N=7` packet.

## Claim and exact scope

Under the same conditional complete-diagram entrance and local hypotheses as
`result.md`, the marked germ cannot have `N=8,9,10`. Since the earlier packet
excludes `N=7`, **`N=11` is the only value in `7<=N<=11` not excluded by these
two local arguments**. This supplement does not establish an `N=11` control,
does not establish global Keller realization, and does not promote the
complete-diagram source entrance.

The conditional entrance is the exact screen result
`research/coord-20260924/queue-refresh-astra/borisov-k3/result.md`,
SHA-256 `11dcacabf50a6da372fb5afb4e272af30a3ad2a7deb24032579d4ec719f9ba81`.
The screened source claim remains conditional.

The local input is the scalar quotient cover
`rho(u,c)=(epsilon*u,epsilon*c)` of order four, the finite smooth-cover germ
`F=pi o rho`, and the following pinned data:

* the marked branch `beta` has multiplicity four and, by the preceding exact
  `(9,6)` classification, `mu_beta` is one of
  `{16,18,20,22,24,28,30}`;
* the Jacobian divisor of `F` is exactly `6D`, where `D={u=0}`;
* the pullback divisor is `F^*(beta)=7D+E`, with every component of `E`
  unramified over `beta` (so `E` is reduced);
* `D -> beta` has local degree four, the marked residue degree is one, and
  `deg(F)=4N`, with `N=7+Delta_loc` and `0<=Delta_loc<=4`.

The reviewed cyclic-chart identity separately gives
`mu(H)=97-4N`. For `N=8,9,10,11`, these values are respectively
`65,61,57,53`; they are not the branch numbers `mu_beta` used below.
Likewise `Delta_loc=N-7` remains one summand of the whole-source Euler-defect
budget `<=4`, not that total budget. All other local summands, retained
sheets, and the four index-one primes remain in their original ledger.

## Quartic jet and the residual curve

The smooth-cover coordinates are invariant under the deck action of `rho`.
Thus every Taylor monomial of each component of `F` has total degree divisible
by four. Write `P_4,Q_4` for their degree-four initial forms. They are
nonzero: otherwise `J_F` could not have order six. Since `J_F=u^6` times a
unit, their binary Jacobian satisfies

```text
J(P_4,Q_4) = lambda*u^6,   lambda != 0.
```

Let `A=gcd(P_4,Q_4)` have degree `k`, and write
`P_4=A p`, `Q_4=A q`, with `p,q` coprime of degree `d=4-k`. Then
`J(P_4,Q_4)=A^2 J(p,q)`, so `A` is proportional to `u^k`. The map
`[u:c] -> [p:q]` on `P^1` has degree `d`; its ramification divisor has degree
`2d-2` and, because the Jacobian is a power of `u`, is supported at one
point. The case `d=0` would make the Jacobian zero and is impossible. For
`d>=2`, a degree-`d` map has ramification order at most `d-1` at one point,
contradicting `2d-2>d-1`. Hence `d=1`, `k=3`, and `p,q` are independent
linear forms. In particular, for a generic target covector
`Lambda`,

```text
Lambda(P_4,Q_4) = u^3*ell(u,c),   ell != 0.
```

Let `h=0` define `beta`. Its initial form is a fourth power of its tangent
line, `in_4(h)=Lambda_beta^4`. Therefore `h o F` has order 16 and initial
form proportional to `u^12*ell_beta^4`. From `h o F=u^7 e`, where `e=0`
defines the reduced residual curve `E`,

```text
mult(E)=9,                 in_9(e) proportional to u^5*ell_beta^4.
```

Put `K_E=sum_j k_j`, where `k_j` is the normalization degree of a component
`E_j -> beta`, and `m_j=mult(E_j)`. The divisor degree over a generic point
of `beta` gives

```text
K_E = deg(F) - 7*deg(D -> beta) = 4N-28 = 4*(N-7).
```

Each component satisfies `k_j>=m_j`: every target linear function pulled
back by `F` has order at least four, so its order on a normalization of
`E_j` is at least `4*m_j`; that intersection is also `4*k_j`, since a
generic target line meets the multiplicity-four branch with intersection
four. Thus `K_E>=sum m_j=9`. This already rules out `N=8` (`K_E=4`) and
`N=9` (`K_E=8`).

## Polar contact and tangent cases

Choose generic target coordinates `(X,Y)`, with `X=0` transverse to `beta`,
and set `H=X o F`, `f=h o F=u^7e`. The chain rule gives
`J(f,H)= +/- J_F*(h_Y o F)`. Divide by `u^6` and restrict to `D`:

```text
7*e(0,c)*H_c(0,c) = unit(0,c)*h_Y(F(0,c)).
```

On `D`, the map to the normalization parameter of `beta` has degree four.
Since `beta` has multiplicity four, `ord_c H(0,c)=16` and
`ord_c H_c(0,c)=15`. A generic polar has order
`mu_beta+4-1=mu_beta+3` on the normalization of `beta`; after the degree-four
restriction its order is `4*(mu_beta+3)`. Consequently

```text
Q := I(D,E) = ord_c e(0,c) = 4*mu_beta-3.
```

If `ell_beta` is not proportional to `u`, the degree-nine tangent cone
`u^5*ell_beta^4` splits the components into a `D`-tangent group of total
multiplicity five and a non-`D`-tangent group of total multiplicity four.
The latter contributes contact four, so the first group has total contact
`Q_off=4*mu_beta-7`. If `ell_beta` is proportional to `u`, every component
is tangent to `D`, with total multiplicity nine and contact
`Q_aligned=4*mu_beta-3`.

For a `D`-tangent component, choose a normalization with
`ord_t(c)=m`, `ord_t(u)=q>m`. A generic target linear function has quartic
jet `u^3*(a*u+b*c)` with `b!=0`. Terms of degree at least eight involving
`u` have order at least `q+7m`; pure `c` terms have order at least `16m`,
because `F|D` follows the multiplicity-four branch through a degree-four
boundary map. Hence

```text
4*k_j >= L(m,q) := min(3*q+m, q+7*m, 16*m),
k_j >= c(m,q) := ceil(L(m,q)/4).
```

## Exhaustive finite partition/contact certificate

For the nonaligned case, the scalar action permutes branches in orbits of
size `s=1,2,4`. An orbit atom `(s,m,q)` has total multiplicity `s*m`,
contact `s*q`, and degree lower bound `s*c(m,q)`. Its restrictions are:

* `s=1`: `m` is odd and `q == m (mod 4)`;
* `s=2`: `m,q` are odd;
* `s=4`: no further congruence.

These restrictions follow by lifting the scalar action to the normalization
parameter: a full stabilizer acts by a primitive fourth root, an order-two
stabilizer by `-1`, and a size-four orbit has trivial stabilizer. The complete
list of orbit-multiplicity patterns totaling five, in `(orbit size, branch
multiplicity)` notation, is
`(1,1)^5`, `(1,1)^3(2,1)`, `(1,1)^2(1,3)`, `(1,1)(2,1)^2`,
`(1,1)(4,1)`, `(1,3)(2,1)`, `(1,5)`. The table in
`cover-degree-table.txt` gives each pattern's exact minimum contact cost for
all seven values of `mu_beta`. The minimum D-group cost is 12. The other
tangent group costs at least its multiplicity, four, so `K_E>=16` in the
nonaligned case.

For the aligned case, discard all orbit and congruence restrictions. This
enlarges the admissible set, so its minimum remains a valid lower bound. The
table lists all 30 integer partitions of nine and, for each, the minimum
contact allocation cost for each allowed `mu_beta`. The minimum across those
partitions is 13 for every `mu_beta`.

The table is hand-checkable from the exact allocation recurrence. For a fixed
pattern with entries `(s_i,m_i)` (use `s_i=1` in the aligned case), initialize
`A_0(0)=0`, `A_0(r)=infinity` for `r!=0`, and iterate

```text
A_i(r) = min_{q>m_i, s_i*q<=r} [ A_(i-1)(r-s_i*q) + s_i*c(m_i,q) ].
```

For nonaligned patterns the minimization also imposes the orbit congruence
listed above; for aligned patterns all integers `q>m_i` are allowed.
The only query is `r=Q`, where `Q` is one of the seven displayed contact
values; all state ranges are finite. `cover-degree-table.py` evaluates this
recurrence for every listed partition and writes the complete table.
`cover-degree-certificate.py` also checks the aggregate minima with recursive
and iterative exact integer recurrences; that check is a consistency check,
not a separate mathematical oracle.

It follows that `N=10`, for which `K_E=12`, is impossible in either tangent
case: the aligned lower bound is 13 and the nonaligned lower bound is 16.
For `N=11`, `K_E=16`; these lower bounds do not contradict either case.
Combined with the earlier `N=7` exclusion and the immediate `N=8,9`
obstructions, `N=11` is the only value left by this argument.

## Narrowing record

* **sharpness_before:** after the frozen `N=7` packet, all seven branch types
  remained open for `N=8,9,10,11`.
* **sharpness_after:** conditional on the pinned source entrance and the
  stated local data, the marked local summands `N=8,9,10` are excluded;
  `N=11` remains undecided.
* **information_removed:** only those three marked local `(branch type,N)`
  rows. No other global sheet, prime, or Euler-defect summand is removed.
* **equivalence_wall:** no. This does not decide existence of the `N=11`
  finite germ and does not imply global Keller realization. The source
  entrance remains conditional pending fresh review.
* **next_terminal_test:** decide the exact `N=11` local finite-germ problem
  for the seven permitted branch types, retaining quotient `1/4(1,1)`, the
  single index-seven prime, residue degree one, degree `44`, the full
  unramified residual divisor, and `mu(H)=53`; either construct a control
  meeting all of these data or prove a new exact incompatibility.
