# Exact saturation continuation: Maple/F4 timed out

## Scope

This continuation tests only the frozen profile

```text
d=2, R=s^3(s-1), h=2, k=3, delta=3, D=6.
```

The input is the exact unsaturated quotient with 50 variables and 177
generators over `Q`, obtained from the reviewed 296-row coefficient ideal.
The target `F` is the pinned image of `gamma*kappa` after the exact quotient
reductions. The reviewed nilpotence transfer says that `F^N` in this quotient
would imply `(gamma*kappa)^(11N)` in the original coefficient ideal.

## Changed certificate method

`run_maple_exact.py` checks the two frozen input hashes and generates
`maple_exact_membership.mpl`. The generated Maple call requests
`Basis(J,T,method=maplef4)` over Maple's exact rational coefficient field,
with graded order `tdeg`; if the basis is produced, it checks powers `F^N`
for `N=1,...,8` and writes a quotient certificate on the first zero normal
form. Maple's documentation identifies `maplef4` as its exact, non-modular
F4 implementation ([Maple help](https://www.maplesoft.com/support/help/maple/view.aspx?path=Groebner/Basis_algorithms)).

The exact command was:

```text
timeout 120 /usr/local/bin/maple -q < maple_exact_membership.mpl > maple_exact_membership.log 2>&1
```

Maple 2023.0 parsed the input (`VARIABLES=50 GENERATORS=177`) but did not
finish basis construction before the 120-second limit. The process exited
124. The log contains no basis size, normal-form result, or quotient. No
certificate file was produced.

## Disposition and first gap

This is a no-verdict control. The Maple/F4 run supplies no membership,
nonmembership, emptiness, or existence conclusion. The first unresolved
bridge remains exact membership of some power `F^N` in the 50-variable
unsaturated quotient. The prior exact reductions and exponent-11 nilpotence
transfer remain valid as reviewed; the selected coefficient profile is not
shown here to come from a Keller source, and no universal W16 claim follows.
