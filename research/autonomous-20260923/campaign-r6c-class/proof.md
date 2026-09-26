# Exact obstruction to the second-projection shortcut at R6(c) Q3

23 September 2026. AUTHOR-PROOF of a scoped route obstruction; no R6 closure.
Owner: campaign-r6c-class. The exact inputs and oracle code are frozen here.

## Claim and carrier

Let `a` be any root of

```text
a^6 - (113480/1971)a^5 + (73045600/53217)a^4
    - (307424000/17739)a^3 + (2166400000/17739)a^2
    - (24217600000/53217)a + 12416000000/17739.
```

This polynomial is irreducible over `Q`. Its two real roots are approximately
`6.48359861020500` and `11.7094413064989`; the selected root is the unique
one in `(6.48,6.49)`. The original affine curve `C_a` is the image of

```text
p(t) = t^4+4t,
q_a(t) = t^14+14t^11+70t^8+140t^5+70t^2
         -(3a/10)(t^10+10t^7+30t^4+20t)
         +a(t^6+6t^3+6)+(70-6a)t^2.
```

This is the exact protected-rigid `(4,14)`, `s=7` family. Its two fixed
normalization points over `t^2-t+1=0` have branch multiplicity at least two,
so its intrinsic excess is at least two. Its protected coefficient is
`nu_1=112-12a`; at the selected root, `nu_1>34.12`, so the member is not the
unprotected value `a=28/3`.

The mechanism tested is the proposed second-projection repair of Lemma LC:
replace `x` by `x'+3y`, then use the discriminant root count of the resulting
`y`-projection to transport the generic complement-group verdict through the
exceptional parameter. The tested sheared normalization is
`(x',y)=(p(t)-3q_a(t),q_a(t))`.

## Exact computation

Set `F_a(x',y)` to the implicit equation of that sheared curve and
`D_a(x')=disc_y(F_a)`. In characteristic zero the number of distinct roots
of `D_a` is `deg(D_a)-deg(gcd(D_a,D_a'))`.

For the Q3 number field `K=Q[a]/(Q3(a))`, `q3_shear_singular.sing` builds
`F_a` directly from the normalization by a resultant, then computes the
discriminant resultant and the exact gcd in Singular. The result is
`deg(D_a)=37` and squarefree degree `21`. An independent Sage calculation
in `check_second_projection.sage` starts with the unsheared implicit
resultant and makes the coordinate substitution; it gives the same degree
37 and squarefree degree 21. The leading coefficient in `y` is a nonzero
constant: `p-3q_a` and `q_a` both have degree 14 and leading coefficients
`-3` and `1`, so the resultant is a constant multiple of the monic product
over the 14 roots of `p-3q_a-x'`.

At the generic reference `a=2`, exact direct construction in Singular gives
`deg(D_2)=37` and squarefree degree `23`. The existing bb5 packet records
`a=2` outside its bad set and proves `pi_1(A^2 minus C_2)=Z` by its reviewed
Lemma LC and two-oracle sample. The mismatch `21 != 23` therefore shows that
the sheared discriminant retains a genuine collision at Q3. The second
projection does not satisfy the constant-root-count hypothesis needed to
extend the generic Z verdict across Q3.

Because the calculation is over the irreducible Q3 number field, applying
any of its six `Q`-embeddings preserves the polynomial gcd degree. Thus the
same failure holds for all six Q3 conjugates; it does not depend on a
floating-point root sample. The local exact checks and exit codes are in
`computation_receipt.md`; the independent Singular outputs are saved beside
their source scripts.

## Cheapest source-transfer falsifier and source scope

The separate scalar shortcut from the reviewed I=1 SP1/SP3 producer is
already blocked at I=2 by the exact reviewed ledger
`e=4,c=2,J=2,L=0,mu=9`. It satisfies the scalar counts with separately
realizable local germs and chart-tail congruences. That control constructs
neither a complete cover nor a protected-rigid Keller source, so it retires
only the scalar one-prime implication. No SP1/SP3 theorem reviewed at I=1 is
used here.

For a future Q3 computation that proves the *whole* complement group
abelian, the existing Luna-reviewed abelian-complement consumer applies to
an actual plane Keller source with this complete divisor: it uses the
connected finite-etale complement cover, transfer of meridians, retained
sheets and normal generation. It requires no I=1 source producer. The full
complement group remains the necessary input; local branch groups alone do
not suffice.

## Scope and first unresolved step

This is a no-go theorem for one proposed bridge: the `lambda=3`
second-projection Lemma-LC shortcut cannot close the Q3 orbit. It is not a
counterexample to JC2, does not compute `pi_1(A^2 minus C_a)` at Q3, and
constructs no Keller map or full source normalizer. The exact local
all-at-once ZVK attempt exceeded 120 seconds after reporting the original
x-discriminant pattern; the geometric stage isolated 11 critical
values and 34 segments. The next useful step is the frozen segmented
number-field monodromy job, first validating its segment braids before any
group conclusion. Q4, the other `(4,14)` exceptional values, other degree frames,
I>=3, and the unrestricted R6(c) class stay open.

Dimension-specific scope: this computation concerns complements of actual
plane curves and its potential Keller consumer is specific to a plane
Keller map. The smooth finite C3 normalization control has a surface as its
nonproper set, so this calculation and consumer do not transfer to it.
