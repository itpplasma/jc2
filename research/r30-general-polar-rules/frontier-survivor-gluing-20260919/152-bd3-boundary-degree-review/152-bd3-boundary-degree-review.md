# Luna Max review 152: BD-3 boundary-degree screen

19 September 2026. **PASS WITH SCOPE.** Independent review of the frozen
BD-3 packet at base `3fdce574ee2a310968b7a15eb65891c32e347e6b`.

## Frozen inputs

The reviewed packet consists of the BD-3 note, checker, and receipt, packet
08 (`frontier-cross-domain-20260919/08-boundary-degree-versus-sheet-degree.md`),
and the reused surface checker
`frontier-native-fiber-trace-20260919/check_surface_component.py`.

```text
packet manifest: 808c58ad9a83b7008823433493ba167ef69f1829a717caacc60c3a5d3501a1fa
BD-3 note:       4f74013bf5c893266c713ece18c40163eccd17ce45fa7ab63303d9fb4eef9de5
BD-3 checker:    90947816746b592731547a2d8c41750467911a90427f3072494783cc10e9b87b
BD-3 receipt:    ef96f2a82e151c19c1e537b588821d34d47476f43d89b352dc88010dcc80352f
packet 08:       78c0d3f8f699cd8fedeef2b6a0ddfc8086c05bc9f8093088f175d8e81013c02d
base checker:    2354f4fb5c6fc2a0960d9d8ee0fa3a7bc2fece26d34e192e317c25fcae6170b4
```

## Review result

The checker replays successfully with
`PASS_EXACT_BD3_BOUNDARY_SCREEN_WITH_SCOPE`, and the existing surface checker
replays with its recorded status. Independent reconstruction confirms:

* all 15 coordinate-degree-at-most-two monomials restrict to degree at most
  two on `E`;
* both target shears preserve the source Jacobian and produce boundary degree
  two and one;
* the monomial cusp controls `m=2,...,7` give `C=m-1` and `N=m+2>m+1`;
* the old cubic control has generic fiber degree three but Jacobian
  `3*x*y**2 + 2*y - 1`, hence is non-Keller.

No generic mate solver or accidental unrestricted search is present. The two
shear pairs are regular calibration pairs, not certified finite Keller maps;
their valid role is conditional on the packet-08 finite-normalizer contract.

## First unsupported bridge and non-claims

There is no unsupported implication inside the finite BD-3 calculations. The
first global gap is

```text
arbitrary JC2 source
    -> finite Y_a normalizer satisfying the packet-08 contract.
```

The screen also leaves degree-at-least-three non-monomial boundary profiles
unclassified. It does not prove that a finite Keller normalizer exists, does
not classify all `Y_a` normalizers, and does not imply unrestricted JC2.

No repair is required. Promote only as `EXACT-COMPUTATION-SCOPED`.
