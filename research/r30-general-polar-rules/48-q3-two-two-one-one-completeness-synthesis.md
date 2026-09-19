# R30 synthesis — conditional completeness of the q=3 `[2,2,1,1]` cell

19 September 2026. **AUTHOR-PROOF / OPEN; not promoted.** This is a bounded
assembly of the independently reviewed q=3 R30 notes and exact checkers. It
adds no elimination and makes no claim about unrestricted JC2.

## Frozen scope and hypotheses

The evidence freeze is at base commit

```text
487014800e3b27c5afc04bff05a3b4a8efaeba83
```

The worktree contained unrelated concurrent changes; this note's freeze is
the base tree plus the paths and digests listed below, not a global-worktree
claim. Retain the literal packet-13 normalized q=3, `ell=0`, `r=2` cell and
the opposite-face profile

```text
A0=(u-a)^2*(u-a-h)^2*(u-c)*(u-d),
```

with all four roots distinct. The legal weighted scaling `h != 0` sends
`h` to one; it is not a translation. In the generic chart write the simple
root offsets as `k,l`, with

```text
S=k+l,  P=k*l,  R=(1-k)*(1-l)=1-S+P,  T=b^2.
```

The retained hypotheses are the literal packet reconstruction, `lambda != 0`,
the affine submersion condition `(P_x,P_y)=C[x,y]`, finite smooth critical
graphs at the two double roots, pairwise root separation, and the fixed
opposite-face contact budget

```text
I0+I1=24.
```

The compactified fibers used by notes 22--41 are reduced under submersion,
have bidegree `(4,6)`, arithmetic genus `15`, corner delta `6`, at most two
global components, and therefore away-corner delta capacity

```text
15+2-1-6=10.
```

These are retained packet/submersion/budget hypotheses. The source-to-packet
and source-to-normalization bridge is not proved here.

## Exhaustive contact-budget reduction

The position-honest note-22 split has no origin-side branch at the two simple
`A0` roots. At a double root the first contact alternatives are
`1,2,3,5,>=6`; `g4` is the Euler resonance. The quadratic `B0` zero patterns
relative to the two double roots are exhaustive:

* `B0=0` gives contact at most three at each double root (`lambda=d0 != 0`),
  so the total is below `24`.
* If `B0` is nonzero at both double roots, both contacts are `1`; zeros at a
  simple `A0` root do not create an origin-side critical branch.
* Exactly one double-root zero forces the other contact to be `1` and the
  zero branch to have contact `23`. On its critical-value fiber this costs
  delta at least `floor(23/2)=11`, exceeding capacity `10`.
* If both double roots are zeros, then
  `B0=beta*(u-a)*(u-a-h)` with `beta != 0`. The budget is
  `I0+I1=24`. The shared-fiber bridge excludes a contact `2`, `3`, or `5` at
  either marked root, so

  ```text
  I0>=6,  I1>=6,
  ```

  and both `g5` equations are necessary.

Thus every surviving literal profile is the two-double-zero stratum. The
g5-only legal-survivor control is important here: simultaneous `g5=0` is
nonempty and has a `(6,6)` contact witness with distinct critical values, so
the timed-out g5-only saturation cannot be used as an exclusion.

## Critical-value and interpolation split

Let `K0,K1` be the order-four resonant critical-value coefficients of the two
smooth double-root graphs.

### Same value: `K0=K1`

Both marked points lie on one reduced compactified fiber. The independently
reviewed note-40 argument gives

```text
floor(I0/2)+floor(I1/2) >= 11 > 10,
```

because the roots are distinct and `I0+I1=24`, `Ii>=6`. Hence the entire
same-critical-value stratum is excluded at the retained packet/submersion/
budget scope, without using a g5/g6 saturation.

### Different values: `K0 != K1`

On the fiber through branch `i`, the other branch contributes the local
`Y^2+unit*s^4` singularity of delta `2`. The reviewed note-34 bridge therefore
gives `Ii<=17` for each branch. Together with the budget,

```text
I0>=7,  I1>=7,  max(I0,I1)>=12.
```

Consequently both `g5` and `g6` vanish at both roots, and one designated
branch also has `g7=0`.

## Generic interpolation chart `S != 1`

The note-24 replay solves the literal `J2/J3` system with determinant

```text
b*(1-S)/(2*P*R),
```

and retains absolute `a`; no source translation is used. The generic legal
divisor for the later-contact system is

```text
D=T*P*R*(S^2-4*P)*(S-1)*L,
```

where `L` is the leakage numerator for `lambda`. The exact g5/g6/g7
fingerprints are those recorded in notes 24, 36 and 38. The independently
reviewed asymmetric checker saturates the two possible choices of which
branch supplies the budget-forced `g7` equation and returns `[-1]` in both
cases. Therefore the fixed literal generic `S != 1`, `K0 != K1` chart has no
legal later-contact survivor.

The generic g5 saturation (notes 25--26) is **not** part of this conclusion:
its bounded `msolve` run times out and reports `OPEN`, with no unit-ideal
certificate. The projection replay (notes 32--33) likewise leaves its
`H=0`, `U=0`, and absolute-position slice probes open. Those probes are not
substitutes for the direct g5/g6/g7 unit systems. The legal g5 survivor is a
control showing why the later-contact split is required.

### Degree-drop audit

The projection relation `U*T+V=0` has a possible `U=0`/leading-coefficient
drop. The direct asymmetric g5/g6/g7 checker does not divide by `U`, `H`,
`a`, `a+1`, the simple-root discriminant, or a contact coefficient; it
saturates only by `D`. Thus, if “degree drop” means the projection-only
`U=0` or resultant-leading-coefficient behavior while `D != 0`, it is inside
the direct generic later-contact system and is covered by its `[-1]` result;
the projection-only probe itself remains OPEN and is not being called a
certificate.

The separate interpolation-pivot drop `S=1` is not silently included: it is
the rank-drop chart below. A vanishing factor `P`, `R`, or `S^2-4P` is a root
collision and lies outside the pairwise-separated `[2,2,1,1]` cell. `T=0`
collapses the two-zero `B0` chart to the already excluded `B0=0` budget case.
`L=0` is `lambda=0`, outside the retained corner hypothesis. Any other
degree-drop notion requiring a new packet chart or a vanishing retained pivot
is not covered by this synthesis and remains OPEN rather than being inferred
from the timeout or projection probes.

## Rank-drop chart `S=1`

The note-24 augmented minors, without dividing by `1-S`, force the two legal
compatibility positions `a=0` or `a=-1` on `b*P != 0`. The exact rank-three
packets retain one free coefficient and the legal divisor

```text
D=T*p*(1-4*p)*L.
```

The rank-drop g5-only systems are non-unit and remain OPEN. After adjoining
both g6 equations, the exact characteristic-zero systems return `[-1]` at
both `a=0` and `a=-1`. Since both g5 equations are required by the budget,
at least one contact is exactly `6`; hence the budget forces the unordered
pair `{6,18}`. On the fiber through the contact-18 branch, the delta cost is
`9`, while the contact-6 branch costs at least `2` whether its resonant value
differs or agrees. This gives `11>10`, the reviewed note-28/29 contradiction.

Therefore the entire literal `S=1` rank-drop chart is excluded at the fixed
packet/submersion/root-separation/lambda/budget scope. This conclusion uses
the g5+g6 finite filter plus the geometric delta bridge; it does not use the
non-unit g5-only output as a closure.

## Conditional status and first open bridge

At the fixed literal q=3 packet scope, with pairwise-separated roots,
`lambda != 0`, affine submersion/reduced fibers, finite contacts, and the
24-unit budget, the existing evidence assembles as follows:

```text
B0 zero-pattern split
  -> two-double-zero, I0+I1=24, I0,I1>=6
  -> K0=K1: same-fiber delta contradiction
  -> K0!=K1:
       S!=1: direct g5/g6/g7 unit systems, both g7 choices, [-1]
       S=1:  g5+g6 filter -> {6,18} -> shared-fiber delta contradiction
```

This is an **AUTHOR-PROOF / OPEN conditional exclusion of the literal,
root-separated `[2,2,1,1]` cell**, not an independently reviewed synthesis
and not an unrestricted q=3 or JC2 theorem. The first unsupported bridge is
that every source in the intended passport enters this literal packet and
normalization while preserving the stated budget, submersion, reduced-fiber,
root-separation, and `lambda` hypotheses. Root collisions, `lambda=0`, any
new degree-drop chart outside the legal divisor/`S=1` split, other `A0`
partitions, other passports, and the full JC2 problem remain open.

## Exact replay list at the frozen base

The following commands were replayed from the frozen tree. A `PASS` below is
only the command's stated finite check; it is not promotion of the conditional
cell synthesis.

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_budget_filter.py
  PASS — position-honest contact-budget filter
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_interpolation.py
  PASS — J2/J3, g5 fingerprints, and S=1 compatibility minors
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_projection.py
  PASS — projection fingerprints; internal a/U=0 probes remain OPEN
python3 research/r30-general-polar-rules/check_q3_two_two_one_one_g5_legal_survivor.py
  PASS — legal simultaneous-g5 `(6,6)` control
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_different_critical_value_budget.py
  PASS — K0!=K1 budget bridge
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g7_fingerprint.py
  PASS — cubic-jet g7 fingerprints
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_asymmetric_g567_filter.py
  PASS — both exact g7 choices return `[-1]`
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_same_critical_value_delta.py
  PASS — K0=K1 same-fiber delta arithmetic
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g56_rankdrop.py
  PASS — S=1 packet/g5/g6 replay; g5-only OPEN, g5+g6 `[-1]` at both positions
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_generic_saturation.py
  OPEN — bounded `msolve` timeout; no saturation certificate
```

The rank-drop delta bridge reuses the contact-budget and rank-drop replays;
there is no separate checker that could promote its geometric capacity input.

## Frozen input digests

The load-bearing candidate/review/checker digests at the freeze are:

```text
22/23 budget:       7b37b31b1ac89ccacfb26b6efe54fd154e60f4128be0de8bc4cadb0cce523066
                    3e251caaa623447fd636ce53221ce6c2f480e19f551647a12ed052b3beef29d5
budget checker:     5c49cb851fa9ad701a368ca0afcab1f3af2df698d58b0b3a65fc12d1faecd79b
24/25 interp/review:d83473e674e5aa4919a9a52a3025e87160dfc5d056cd5e1a7640e0f87694f491
                    a1aaa85bc8d5f613ba4d90b3bd3bf44994ae420b8be7476caf1d0945547d1ee7
interp checker:     916dd2e203517365a7ff9c35cfa1dbcbf4bf4ab834a38c47fa80c3ac56464c56
25/26 g5 probe/rev: c463d83912f63c09fe166b83c0d827767c18db9ecaa1004386d836db7e501405
                    9bafaa2fd81c2f5b90bf7f8bb6161d41a16fc5251eb64815e5100493ad9f8f24
g5 probe checker:   ea90814439925e0413d1f61b374ef5521531c0aedc6193d9aefb2e887e4a53f0
27 rank/review:     92a962b61890b548f6db26dc5cc3c52bcfcb3b3b033c34b28105883b7ad3e3fa
                    d2786e5bd9af1a19be5c77b991299fce009ff223279d82fd62e42db38aa3c863
rank checker:       27dd4e4a8b75282db7a77f3ae0b49c78f98de604d19eb1b54ad8f689109a2210
28/29 rank bridge:  2ccb3e032b8c0af7c8126cad826879400e4d37e406bba76bad37365a3c772c9f
                    82ee2c4cfc60afc585631fca68774b8eb8d4b22778a255ed319608915b1320c6
30 legal control:   60c071fb7d7f3f83a23fbf6b731bc7f03ac37fdcc47c35eb8fc5f9e5c6374260
legal checker:      dcd247dbf631e5095ec54530196076a96cb8d9a092824f8f7c0cc49ba766a6c2
32/33 projection:   ea69675484987212f84b5b27272bce8534738a02824faaf2eb5df34e5b1bf36d
                    da9f7d256c0e903f6e5d77a835da7ea6156b0a16dd09b698eeb51adbfc17f756
proj checker:       4a4c33e86e779441a31142ea3ae3f009edc254f92187799642e411b84b401856
34/35 Kdiff:         b0db3890b4d17231cd955969c3b9d9b9167dc4afd0ffae301ad8e519e846b2f1
                    63cba83017851995626383fd6d10f35944ae4f7ae18347ca3b605267051ce48a
Kdiff checker:      2f1db9749b3656c45b5f5f16e6a00b8511e269456d5bda4dc3a1bf130d6bf0df
36/37 g7:           9226d91d001d1b6bbe0edffd010329c08dcf2ea8e80e77386a783727ace168bd
                    4e8b7e5aaf9f22985ec6272a8215115909423f33b8ef0d91ed5db1e926bb6fcf
g7 checker:         37b4cb6668b7f96e0e4861e3051187c6278da9b9986a7aac4c99550baa31ec28
38/39 asymmetric:   e37eaa7b1a13a83fd1f91e6f0f40ace8331b9104ef6e05f6d3ca4e7306acb3ef
                    d36be7dab0011767120e295b3e6960e0c07f9172df1b2fc520cbb9bcb8352355
asym checker:       9cff33c7ad943dfce0a90a8f58aa99d31385c02df43ac00d527d3c878b7395ec
40/41 Ksame:         2b4810f4742668ec99c5b11a39e2f0ed790e9071be39b4a21d8ec6e2edd806e2
                    cb017ad30a9b0bf345ceedbae5ee0f0801adf055848039103f3bfd1f8d639516
Ksame checker:       9a08263b74a07fa0eb7cf325c581a72e55def4de9f0447b8dd8dba0c1b99df5b
```
