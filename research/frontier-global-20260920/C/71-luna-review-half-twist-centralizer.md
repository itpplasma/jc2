# Independent audit — exact B4 half-twist centralizer

VERDICT: PASS

This is a PASS after replacing the diagrammatic collapse step in C/54 by the
exact primary theorem below.  The equality is in the full affine braid group;
no quotient by the center is taken.

REVIEWED SCOPE:

I checked C/54's claim

    C_B4(a) = <a,c,U>,       U = b*a^2*b,

against Fenn--Rolfsen--Zhu (FRZ), *Centralisers in the braid group and
singular braid monoid*, L'Enseignement Math. (2) 42 (1996), 75--96.  I also
checked the exact r=2,n=4 word specialization, the Artin commutation
calculation, the C/21 root-frame word, and the full-center convention.

FROZEN INPUTS:

* Research C/54 is frozen at author commit
  `9aeb0734811ce917a11a63580cccbcadcdb52b84`, blob
  `063b4d2d20b019c594715d3e9a00ebc1dc1b4f2a`, SHA-256
  `0532479ead510d7247638746a3f34171d162f37b0bff66f18b01d676e1070733`.
* C/21's root-frame word is frozen at `b838f0cfc0fe169842814c832c9782a8448115f0`,
  blob `2aa2753a98ce15c7916a244a18313318adfc01ec`, SHA-256
  `74e0e005f1b2b93dbd0a99fa159dd6cc5eef4655d73bfe72e05d936e22eeb3de`.
* The primary scan is the ETH E-Periodica article record
  `https://doi.org/10.5169/seals-87872` (also
  `https://www.e-periodica.ch/digbib/view?pid=ens-001:1996:42::247`).
  Retrieved IIIF page images used here are journal p.81,
  `..._0085.jpg`, SHA-256
  `05d66b5139b0b8400b7d6ab00632450363b5aa7f11da1010cb23b9743a916d91`,
  and journal p.86, `..._0090.jpg`, SHA-256
  `58a2e464799276ae5c8aa4fd2f97b04848f00a7d6c6a446e158d2a38d0ca985f`.

EVIDENCE — PRIMARY THEOREM:

FRZ Theorem 2.1, p.81, states that a braid commutes with an Artin generator
if and only if it has the corresponding `(j,j)`-band, equivalently its arc
action stabilizes the standard interval.  This supplies the centralizer/
supporting-arc statement without relying on C/54's Dehn-twist sketch.

More directly, FRZ Theorem 4.4, p.86, gives generators for the centralizer
C(r,n) of the standard subgroup B_r.  For r=2 and n=4, B_2=<a>, and the
listed generators are

    c = sigma_3,  A_3,  A_4,  a.

The displayed FRZ definition of A_{r+i} specializes, with a=sigma_1,
b=sigma_2, c=sigma_3, to

    A_3 = (b*a)*(a*b) = b*a^2*b = U,
    A_4 = b^-1*c*a^-1*b^2*a*c*b = c*U*c^-1.

The second equality is an exact reduction using only
`aba=bab`, `bcb=cbc`, and `ac=ca`; it is also the evident conjugation of the
fat-point loop by the ordinary-strand swap.  Consequently FRZ gives

    C_B4(a) = <a,c,A_3,A_4> = <a,c,U>.

This is precisely the C/21 root-frame word `Gamma=<A,C,B*A^2*B>` after
lowercase-to-uppercase relabeling.  The FRZ theorem is stated for the full
braid group, so the infinite center is included.  In the C/21 frame the full
twist identity `(AB)^3=A^2 U` is consistent with this, rather than being a
projective quotient.

REVERSE INCLUSION — DIRECT CHECK:

`[a,c]=1` is the distant Artin relation.  For U=b*a^2*b,

    a*U = a*b*a^2*b = (a*b*a)*a*b = b*a*b*a*b,
    U*a = b*a^2*b*a = b*a*(a*b*a) = b*a*b*a*b.

Thus `[a,U]=1`, so `<a,c,U> <= C_B4(a)`.  Together with FRZ's generating
set this proves equality in both directions.

FIRST BAD BRIDGE IN THE ORIGINAL C/54 SKETCH:

The sentence “follow the supporting disk as a single fat strand” to identify
the collapse image of `U=b*a^2*b` with `s^2` is diagrammatic, and the kernel
argument in §2 is only a sketch.  Those claims need not be used: FRZ's
Theorem 4.4 supplies the exact stabilizer generators and the specialization
above is an algebraic replacement.  The C/54 conclusion is therefore closed
by a primary theorem import, not by silently accepting that sketch.

BOUNDED WORD REPLAY:

Sage `BraidGroup(4)` independently returned, with exit status 0,

    A3=U: True
    A4=c U c^-1: True
    [a,c]=1: True
    [a,U]=1: True

The stderr hash was the empty-file SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
An optional GAP subgroup-membership call was not used: its coset enumeration
exceeded 4,096,000 cosets; the primary theorem, not that computation, proves
generation.

CONDITIONAL SUFFIX THAT SURVIVES:

With C/21's exact source-to-root B4 isomorphism and its actual
`Gamma=<A,C,B*A^2*B>`, one may now use
`Gamma=C_B4(A)` in the conjugator-independence argument for retained sets.
This report does not re-review C/30 connector labels, C/31 local Euler
retention, or the downstream pure-braid permutation exclusions.

UNNECESSARY DEPENDENCIES:

No C/54 collapse exact sequence, mixed-braid Reidemeister--Schreier proof,
or uncited “standard half-twist centralizer lemma” is needed once FRZ
Theorem 4.4 is imported and specialized.  No projective relation or center
quotient is needed.

NON-CLAIMS:

This closes only the canonical B4 centralizer identity.  It does not promote
the all-degree peripheral theorem, identify arbitrary exported quartics with
the canonical marked model, or discharge the C/30--C/31 source-label adapter.

REOPENING CONDITION:

Reopen only if the project disallows the exact FRZ import; then C/54 must
replace its collapse paragraph by a fully drawn/word-level cabling proof.
Under the stated primary import, no centralizer gap remains.
