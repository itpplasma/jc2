# Central-fibre algebra: exact lost marking and minimal repair

AUTHOR PROOF / SCOPED NO-GO AND REPAIR; independent Luna review required.
Consumer: `COVERING_ROW8C_GATE`. This worker promotes no project status.
Base commit: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
Historical evidence is frozen at
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

## 1. Frontier and exact conclusion

The tested implication is: the central-fibre algebra, its lengths,
connectedness, idempotents and flatness determine the historical central
permutation. It fails even for the complete finite maps below. A substantive
repair retaining every unmarked infinitesimal thickening also fails.
The exact repair is to retain the fixed target-normal parameter in degree
`e` of the source normal filtration. This is visible on the second
target-parameter thickening; no growing finite-jet search is needed.

This is a surrogate test, not an original plane Keller source. The first
actual-source gap remains production of the marked normal map and the
identification of its framed peripheral loop with the historical fibre,
on the same original `R=C[P,Q] subset S=C[x,y]`. It is not a universal
impossibility statement about such a producer.

## 2. Uniform family and all labels

Fix `C0=C[u,u^-1]`, integers `e>=1`, `k in Z`, and the finite map

```
B=C0[eta] --> A_k=C0[w],       eta |--> u^k w^e.
Y=Spec(A_k), T=Spec(B), D={eta=0}, E={w=0}.
```

The monic equation `w^e-u^-k eta=0` makes `A_k` free of rank `e` over
`B`, with basis `1,w,...,w^(e-1)`. Both rings are normal domains. There
is exactly one prime `E` above `D`, with normal index `e` and residue
degree `1`; the full degree sum is `e`. For a marked open-source control
take `X=Y\E`. Its restriction to `T\D` is finite etale, with connected
source `(C*)^2`. Every generic label over `D` is missing; there are no
retained primes over `D`. This marking is defined by `X`, not by fixed
points of a permutation. For `e=1` its missing prime is unramified and
its fixed label remains missing.

Use the same basepoint `(u,eta)=(1,1)` and label `w=zeta_e^a`, `a in Z/e`.
Let `m` be the positive eta-loop, `l` the positive u-loop with eta fixed,
and use the historical framing `h=-l`. Direct continuation gives

```
rho(m)(a)=a+1, rho(l)(a)=a-k, rho(h)(a)=a+k.
Lambda=<l+k*m,e*m>,
o=order(rho(h))=e/gcd(e,k), central orbit count=gcd(e,k).
```

Here `o` is orbit LENGTH, as in the archive, not orbit count. The complete
peripheral action is transitive for every k. No ordinary-generation claim
about an original complement follows from this two-generator torus action.

The reduced `D` and `E` are each one smooth `C*` branch, with precisely
two places `u=0,infinity` in their `P1` normalizations. Keep both. On a
nearby fibre `eta=1`, put `d=gcd(e,k)`, `m0=e/d`, `n=k/d`. All `d`
components, with no omitted factors, are

```
w^m0=zeta_d^j u^-n,                 j=0,...,d-1.
u=t^m0, w=zeta_e^j t^-n,            t in C*.
```

Each has two normalization places `t=0,infinity`, including k=0, when
the components are the e distinct constant-w sections. The total is
`2d` nearby infinity places. These may differ between controls. They
are not asserted equal or discarded: their difference is additional
nearby-cover information absent from the special-fibre algebra. The
two marked central ends alone agree for every k. These punctured tube
maps do not claim a compactified Keller map at either end.

## 3. First failed variant: central algebra and flatness

For every k,

```
A_k/(eta)=C0[w]/(w^e).
```

This equality holds as a `C0`-algebra, with the same reduced central
curve, actual missing marking, both central ends, and nilpotent length e.
The nilradical is `(w)` and the only idempotents are 0 and 1. Indeed,
an idempotent reduces to an idempotent in the domain `C0`; if it reduces
to 0 it is both nilpotent and idempotent, hence 0; apply this to `1-p`
for reduction 1. Thus this ring is connected independently of k, while
`(e,k)=(3,0)` has `o=1` and `(3,1)` has `o=3`.

More generally, reduction induces a homeomorphism on spectra: every
prime contains every nilpotent, and the closed-set correspondence is
exact. Nilpotents cannot connect distinct reduced connected components.
In the present family they thicken one component without detecting how
the nearby labels are transported. This rejects the nilpotent-connection
mechanism proposed in unreviewed bank item I073. Idempotents of this
central algebra count neither the e labels nor the central orbits.

There is also no flatness defect to exploit. The family is free over B.
More generally, for any domain A and a nonzero parameter eta,

```
Tor_1^{C[eta]}(A,C[eta]/(eta))=ker(eta:A->A)=0.
```

The displayed equality follows by tensoring the two-term resolution.
If eta is nonconstant on an irreducible finite-type complex variety,
`C[eta]` embeds in A and A is torsion-free over this PID, hence flat:
it is the filtered union of its finite free submodules. Normality is not
needed. Thus I075 cannot produce a nonzero Tor defect under these domain
and nonconstant-parameter hypotheses. This does not assert flatness over
every higher-dimensional base or for a different, specified module.

## 4. Substantive failed repair: all unmarked thickenings and ramification ideals

For every finite `N>=1`, forgetting the base map gives

```
A_k/(eta^N)=C0[w]/(w^(eN)).
```

All transition maps and hence the complete `C0`-algebra inverse limit
`C0[[w]]` are independent of k. The normal bundle `I/I^2`, `I=(w)`, and
its entire graded algebra are likewise the same. Even these full
unmarked formal data therefore do not force `e|k`.

The discriminant ideal in B is `(eta^(e-1))`: in the displayed basis its
determinant is
`(-1)^((e-1)(e-2)/2) e^e u^(-k(e-1)) eta^(e-1)`.
The coefficient is a unit. The different ideal is `(w^(e-1))`, since
`e u^k` is a unit. Both ideals lose k. Neither their lengths nor the
normal line alone repairs the first failed inference. These statements
concern ideals; a discriminant with extra basis/trivialization marking
is more data and is not being declared equivalent.

After these two distinct failed variants the restricted no-go is exact:
even all unmarked formal central data and these ramification ideals do
not recover the required permutation. The next section preserves the
conditional suffix by identifying the datum that does recover it.

## 5. Exact marked-thickening theorem and earliest order

Write `B_N=C0[eta]/(eta^N)` and equip
`A_{k,N}=C0[w]/(w^(eN))` with its specified `B_N` action
`eta -> u^k w^e`. The `C0` base, target parameter eta and orientation
of the u-loop are fixed throughout.

**Theorem.** For every `e>=1` and integers `k,k'`:

1. At `N=1` every `A_{k,1}` is the same `B_1=C0` algebra.
2. For each `N>=2`,
   `A_{k,N} isomorphic to A_{k',N} over B_N` if and only if
   `k congruent to k' (mod e)`.
3. The same congruence classifies the complete marked formal algebras,
   their degree-e normal maps, and their labelled Kummer translations.

Proof of 2: an isomorphism preserves the nilradical `(w)` and induces
an automorphism of `(w)/(w^2)`. Thus, writing its action on the source
generator in the target algebra,

```
phi(w)=a1*w+a2*w^2+...+a_(eN-1)*w^(eN-1),  a1 in C0*.
```

Compatibility with eta requires
`u^k phi(w)^e=u^k' w^e mod w^(eN)`. Because `e<eN`, its degree-e
coefficient is an actual constraint:

```
u^k a1^e=u^k'.
```

Every Laurent unit is `a1=c u^n`, `c in C*`, `n in Z` (compare the
lowest and highest exponents in a unit and its inverse). Consequently
`k'-k=en` and `c^e=1`. Conversely, when `k'-k=en`, the explicit map
`phi(w)=u^n w` is the required isomorphism at every order and on the
completion. This proves 2 and the formal part of 3. Assertion 1 follows
because eta acts by zero. No infinite-jet convergence or algebraization
assertion is used: the exhibited map is algebraic already.

For the normal-map formulation, let `J=(eta)` in B and `I=(w)` in A.
The finite map induces the nowhere-zero map of lines on E

```
phi_e: (J/J^2)|_E --> I^e/I^(e+1) = (I/I^2)^tensor(e),
        eta       |--> u^k w^e.
```

Keep the target frame eta. Changing the source normal frame multiplies
the coefficient by an e-th power of a Laurent unit. Its invariant is

```
[u^k] in C0*/(C0*)^e = Z/e,
```

since every nonzero complex constant has an e-th root. Thus phi_e
recovers k modulo e, and forgetting phi_e is precisely the invalid
map in sections 3--4. For e>=2 its first possible source-normal order
is the quotient by `I^(e+1)`: every quotient by `I^r`, `r<=e`, makes
eta zero; the next quotient retains the degree-e coefficient and the
same proof gives the congruence criterion. Among target-parameter
thickenings `N=2` is therefore the earliest. For e=1 the recovered
class is always zero, as required.

The explicit torsor `z^e=u^k` has continuation `z -> zeta_e^k z`
on the positive u-loop. The actual eta-level equation is
`w^e=eta*u^-k`; its continuation on the negative u-loop h is exactly
`a -> a+k`. Hence the normal-map class determines the full translation,
its order, and all its orbits. In particular

```
e|k <=> [phi_e]=0 <=> this Kummer torsor has a global section
     <=> rho(h)=identity.
```

All e labels remain present in the trivial-torsor case: it has e
components. A section supplies triviality here because it is an actual
section of this specified torsor; an arbitrary section of a different
central scheme does not give the conclusion. This is the precise usable
form of the character proposal in unreviewed I071/I080.

Fixing eta is essential. Replacing eta by `eta'=u^s eta` changes the
displayed coefficient to `u^(k+s)` and changes the longitude held at
constant eta: `l'=l-s*m`, so `h'=h+s*m`. One cannot rename eta while
claiming the old historical h has been preserved. Likewise a change of
u orientation changes the marked class. The theorem is over the fixed
base, not merely an isomorphism of abstract complex algebras.

## 6. Complete controls, conditional suffix and actual-source gap

The following controls all have free degree-three total algebra, one
actual missing prime of `(e,f)=(3,1)`, length-three connected special
fibre, no nontrivial special-fibre idempotents, both central ends, and
zero parameter Tor. Their complete nearby inventories are different
where displayed; equality is claimed only for the stated central data.

| k | h on labels 0,1,2 | o | nearby components | all nearby infinity places |
|---:|---|---:|---:|---:|
| 0 | identity | 1 | 3 | 6 |
| 1 | (0 1 2) | 3 | 1 | 2 |
| 3 | identity | 1 | 3 | 6 |

The marked `N=2` objects for k=0 and k=3 are isomorphic by `w -> u*w`;
those for k=0 and k=1 are not. No disconnected factor or infinity place
is removed to obtain these comparisons. In particular the first pair
is a counterexample only to determining h from the named central data,
not to determining it from a complete marked nearby covering.

SURVIVING CONDITIONAL SUFFIX: once an actual admissible punctured tube
supplies its map phi_e, eta frame and identification `h=-l`, the class
of phi_e computes its historical central permutation. A source theorem
making that class zero proves `o=1` on that tube. Neither the source
normal line nor its unmarked formal completion implies this vanishing.

FIRST ACTUAL-SOURCE GAP: produce that coefficient and its class from the
unchanged original Keller pair, retaining both outputs, all actual
normalizer primes and their residue degrees, all analytic branches and
all infinity places. Its normal/tangential coordinates and connector must
be those used to identify the historical fibre and transport the retained
and missing labels. For several components, this must be done on every
required actual component; no factors can be selected after monodromy.
The present degree-one-residue smooth-tube theorem supplies no adapter
for higher residue degree, singular normalizer or a general deeper R6
piece, and no common complement-generation assertion.

The sibling one-orbit packet's complete global-centralizer marking
criterion and literal-admission packet's cyclic base-change normalization
remain separate conditional results. They are not reproved or asserted
as novelty here. An actual finite central map that forgets eta cannot
replace their original-source and marking requirements.

NON-CLAIMS: these maps have target `C* x A1` and source `X=(C*)^2`,
not target and source `A2`; their units already distinguish them from a
plane Keller source. No JC2 counterexample, universal `e|k`, historical
gate discharge, literal-chart admission, R6/R7 closure or promotion is
claimed. The archive's coprime smooth corner admits this equation only
at its stated scope. Missing a real adapter does not prove that every
possible adapter fails.

NEXT DISTINCT TEST: on one admitted original tube, compute the degree-e
normal map with its actual target framing and same connector, and test
whether its class vanishes. This is a finite specified datum; expanding
unmarked thickenings further is exhausted. If the existing source record
does not supply it, retain this exact producer as open.

## 7. Evidence and frozen review inputs

`certificate.py` uses exact arithmetic for a bounded independent oracle:
explicit root lifts along the marked loops, central cycles, every nearby
factor and both ends, trace-pairing determinants, and truncated polynomial
substitutions. It includes positive, negative and deliberately mutated
controls. The hand proofs above, not the finite range, establish the
uniform results. File hashes certify provenance, not mathematical truth.

The exact archive sources read are the missing-slope chart sections 1--2
and source-torus-compression section 2 (the complete files were inspected).
Both fix the meaning of o and the peripheral basis. Current sibling
packets and bank I071--I080 were read for scope and nonduplication.
`source-manifest.json` records their exact source hashes and read scopes.
`freeze.json` records the base commit and exact uncommitted worktree
candidate patch digest. Fresh independent Luna review is still required.
