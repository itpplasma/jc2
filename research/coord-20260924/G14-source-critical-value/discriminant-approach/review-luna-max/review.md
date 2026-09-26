# Independent review: G14 finite-slice discriminant route

**VERDICT: PASS WITH SCOPE.** The finite-slice module, Q-characteristic
polynomial, local simple-fold intersection, and discriminant decomposition are
valid for the one actual source and its complete carrier specified below.
They show that total P-slice length does not distinguish coincident from
distinct marked fold values. They do not force fold equality, give a Keller
realization of either pattern, or close the marked-discriminant/Jacobian
bridge.

## Freeze and provenance

The checkout is at the frozen base `1bf19dc05989d338dc28c557f72a7259b8966e86`.
I verified the manifest and recomputed all four listed content hashes:

- Candidate `result.md`: `c101226f51e0be3e538d293273bc4b2fe1918b2f20af85a12172d0455d92bc71`.
- G14 source-Jacobian result: `f3c9e423b6a42b417c7b1f7b74b953b5bc6fec7b258bc4c8e80a88c34203fcbf`.
- Its Luna review: `236dfd0211af536c045db163ea3ea02f58c2fd5d2bc1e9675052691d539de653`.
- G14 quartic-profile Luna Max review: `fe535170a5419c51b6eddb3d27237c74d68e7c16be491aace4d093a8d0961d16`.

The frozen G14 source-Jacobian review is scoped to complete-source degree/order
identities and the local first-normal-jet no-go; it does not assert a source
realization or a fold-value constraint. The frozen quartic-profile review
passes the conditional equal-fold consumer while leaving source admission open.
The separate G14 source-admission review also confirms that a singleton
`(4,5)` component is compatible with Chau but is not thereby admitted to the
three-simple-critical-point/equal-fold/A4 profile.

The exact carrier input is `docs/finite-boundary-carrier.md`, used with the
original-source normalization in `docs/proof.md`. The carrier document labels
its proof an author argument with independent review pending. I therefore
reconstructed the height-one length identity used here directly; I do not
attribute a prior independent pass to that whole document.

## Source and carrier transfer

The candidate explicitly assumes one actual Keller pair `F=(P,Q)`, its
singleton **complete** nonproper-value locus `D`, and one finite birational
normalization `nu:A1_t -> D` with `p=P o nu`, `q=Q o nu`, and degrees `(4,5)`.
This is a conditional source claim, not an admission result. Both `p` and `q`
come from this same normalization of this same source. No function or
normalization from the distinct-fold non-Keller component control is inserted
into the carrier calculation.

For the source's full normalization `A` in `C(x,y)`, the project carrier is
`C_F=(A^vee/A) direct-sum A/I_Z`, where `Z=X minus U` is the entire reduced
boundary. At the generic target DVR of `D`, the trace quotient contributes
`sum_q f_q(e_q-1)`. The reduced boundary quotient contributes
`sum_(q in Z) f_q`. Every ramified prime is omitted because the original map
is etale on `U`; every retained prime has `e_q=1`. Adding the two terms gives
`sum_(q in Z) e_q f_q`. Thus

```text
r = length_(R_(p_D)) (C_F)_(p_D) = sum_(all actual Z_i over D) e_i f_i.
```

This counts unramified missing primes too (`e_i=1`), and drops no actual
missing prime. It is the complete source carrier, not only the trace
discriminant or only ramified sheets. Since `supp(C_F)=pi(Z)=D` and `C_F` is
pure of dimension one, the singleton hypothesis is exactly what permits one
generic length `r` and no extra target-curve component.

## Finite-slice module

Because `p(t)` has degree four, `C[t]` is finite over `C[P]`; its subring
`C[D]` is finite over `C[P]` and has generic rank
`[C(t):C(p)]=4`. Hence `D -> A1_P` is finite of degree four. The finite
carrier module `M=Gamma(D,C_F)` is finite over `C[P]`. If a nonzero
`f(P)` killed a nonzero `m in M`, the nonzero `R`-submodule `R m` would also
be killed by `f(P)`. Its support is contained in the finite set
`D intersect {f(P)=0}`. This contradicts purity, which excludes a nonzero
zero-dimensional submodule. Thus `M` is torsion-free over the PID `C[P]`,
hence free. At the generic point of `D`, its length is `r` over the DVR
`R_(p_D)`, and the residue field `C(D)` has degree four over `C(P)`. Therefore
`rank_C[P](M)=4r` and every fiber, including a critical one, has length `4r`.

Birationality of `nu` gives `C(D)=C(p,q)`, so the minimal polynomial `G` of
`Q|D` over `C(P)` has degree four. Finiteness makes `Q|D` integral over
`C[P]`; since `C[P]` is integrally closed, `G` is in `C[P,Y]`. After
tensoring `M` with `C(P)`, its composition factors over `C(P)[Y]` are all
`C(D)`, each with characteristic polynomial `G`, and their number is `r`.
Multiplication by `Q` on the free `C[P]`-module consequently has
characteristic polynomial `G^r`. This is the minimal polynomial of the
normalization coordinate `q(t)` on the same source curve, not a polynomial
borrowed from a separate curve control.

At a marked smooth simple fold `v=(a,b)`, the local intersection multiplicity
of `D` with `P=a` is two. The carrier is pure with cycle `r[D]`; associativity
of local intersection multiplicity therefore gives local slice length `2r`.
If both marked folds lie over the same `a`, their contributions total `4r`.
If their P-values differ, each corresponding slice has one fold contribution
`2r` and remaining local intersection length `2r`. This is consistent with
the globally free rank `4r` in either incidence pattern. The stated “remaining
points” must be counted with their scheme-theoretic intersection lengths.

## Discriminant and exact scope caveat

For generic `P`, the four roots `t_i` of `p(t)-P` give the conjugates
`q(t_i)` of `Q|D`. The root-difference formulas for the two discriminants
give, up to a nonzero constant,

```text
Disc_Y G(P,Y) = Disc_t(p(t)-P)
                 * product_(i<j) ((q(t_i)-q(t_j))/(t_i-t_j))^2.
```

Each divided difference is polynomial in its two roots; the product is
symmetric, hence polynomial in `P`. Its zeros include equal-Q contacts of
distinct normalization points. Those contact factors can contribute to the
unmarked `Q`-discriminant and are not separated by the total slice length.

If `p'` has three simple roots `c_0,c_1,c_2`, then
`Disc_t(p(t)-P)=c' product_j(P-p(c_j))`; equality of the two **marked** fold
values is exactly repetition in their two-factor subproduct. This last
description requires the three-simple-critical-point profile (and the two
marked fold points). It does not follow from the degree pair `(4,5)` alone;
the reviewed source-admission packet leaves that profile open. The displayed
root-difference identity itself does not require simple critical points. Read
the marked-factor paragraph conditionally on the stated profile, and no
unsupported profile admission occurs in the central module argument.

## First gap and retained suffix

**FIRST BAD BRIDGE: none within the conditional finite-slice and
discriminant claims.** Their first use of marked factors is conditional on
the simple-critical-point profile just stated. The source theorem needed to
force a repeated root of that marked factor from the actual Keller Jacobian
and complete source remains open. Neither the Q-operator characteristic
polynomial nor the fixed total fiber length provides that implication. The
separate full-normalizer identity in the source-critical-value packet retains
residue-branch and conductor terms; they are not shown to cancel or control
the marked term here.

The valid suffix is the scoped no-go for total P-slice length as a fold-value
discriminator, plus the exact factorization showing where equal-Q contacts
enter the unmarked discriminant. It does not imply fold equality, a Keller
realization of either pattern, a profile admission, or the G14 consumer's
premises. The equal-fold consumer remains available only if a separate
actual-source argument establishes its full profile, finite-contact, and
based source-action hypotheses. Unrestricted JC2 is not addressed.
