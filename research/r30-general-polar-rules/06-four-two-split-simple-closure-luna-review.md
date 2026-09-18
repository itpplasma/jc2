# Independent Luna Max review — R30 split-simple closure

18 September 2026. **INDEPENDENT-PASS WITH EXPLICIT SCOPE.** Frozen base
`f61f71814fca7105d550ef6793ce1c138dd7854d`; candidate note/checker hashes
`4dbb219fbf024e3b3fe2e3deca28ab69c5f31380e86922f7b271199d71b5c02b` and
`4cd2e96c592f4e11e55a6677844990fdc856457ae6af9270bdb7f129081e7872`.

The prescribed checker and the inherited note-03 checker both exit zero. No
invalid bridge was found in the exact exclusion of the `[4,2]` split-simple
allocation `(1,1)`.

The `H=0` branch is excluded by the inherited exact unit-ideal certificate.
On `H!=0`, the only cleared denominators are `T` and powers of `H`. The
inherited `C=0` subresultants are valid on the legal locus and force
incompatible `C=F67=F68=0` conditions.

The projection degree bounds used by exact integer interpolation are

```text
U: bound 905, degree 546
V: bound 942, degree 578
W: bound 927, degree 571
```

The reconstructed resultants match direct specialized resultants at
out-of-sample points and at the bound edges. The exact characteristic-zero
gcd is

```text
gcd_Q[T](U,V,W) = T^32.
```

Any legal common zero would therefore have `T=0`, contradicting
`T=b^2/h^7!=0` on this split-simple locus. The one-way implication is enough:
every critical-free source in this allocation must satisfy the fixed contact
system, so the projection contradiction excludes it. No equivalence or
genericity assumption is used.

This is **EXACT-COMPUTATION-SCOPED** and independently reviewed only for the
`(1,1)` allocation. It does not close the rest of `[4,2]`, `[4,1,1]`, other
passports, or JC2.
