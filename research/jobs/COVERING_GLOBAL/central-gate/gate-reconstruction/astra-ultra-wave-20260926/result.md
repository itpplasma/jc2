# Historical central gate: primitive fibre and residue-end correction

26 September 2026. Worker author packet; fresh independent Luna review is
required. Consumer `COVERING_ROW8C_GATE`; no graph status is promoted.
Base commit `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
All archived sources below mean exactly commit
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

## Frozen frontier and result

**Mode: REPAIR/FALSIFY. Result: historical reconstruction plus a conditional
peripheral theorem and a precise higher-residue admission obstruction.**
The terminal obligation is triviality of the actual central-fibre action
on each piece required by the historical R6/R7 consumers. Its first gap is
the actual-source adapter, including the primitive fibre, residue ends and
complete markings. A lattice or a single end does not supply that adapter.

The early noncoprime-end gap is already repaired in the later archive at
the literal smooth, one-prime, residue-one scope. It must not be reported
as still wholly missing. The new calculation here is the uniform peripheral
formula retaining an arbitrary end index and an arbitrary primitive slope.
It specializes the archived residue-cycle observation and makes the exact
extra hypotheses for the central gate explicit.

## 1. Exact historical obligations and consuming clauses

In `w9r2-jsj-source-torus-compression/proof.md`, section 2, `o` is the
common **orbit length**, not the number of orbits, of a central fibre on a
connected lift of its Seifert piece. Centrality is in the piece group.
For a residue-one missing torus, the archived lattice is
`<e m,l+k m>` and the fibre is `l+beta m`. Thus the gate is

```
o=1  <=>  e divides k-beta.
```

The abbreviated `e divides k` uses a fibre-normalized frame `beta=0`.
It cannot be read as divisibility of an arbitrary original corner exponent.
It forces fibre order one also on the other boundary tori of that connected
piece; retained torus degrees there are then one. It does not make every
piece fibre into one global central element.

The original `03-marked-collar-repair.md`, contract and Lemma A, assumes
the unchanged Keller source, smooth normalization, one missing `A1`,
residue one, coprime normalization pole degrees `r,s`, and SP4's fixed-sheet
input. Its corner is `eta=u^k w^e`, `k=eb+r+s-1`. The actual marked
isotopy makes the fibre one negative `u` turn at fixed `eta`. The original
section 3 deduces `e|k` from the already admitted trivial fibre action;
it is not an independent proof of that triviality outside SP4.

For **R6 depth**, the later `recursive-end-descent/proof.md`, Theorem E,
retains every characteristic exponent needed to make the end primitive.
Writing `Q=u^-N`, `P=u^-M A(u)`, and `J` for the last characteristic
exponent, the innermost fibre is `h_C=h_eta-Jm`.
`recursive-end-descent/source_lift.md`, section 2, proves

```
o=e/gcd(e,k-J),   k=eb+M+N-1,
B_g=M+N-1-J,     h_*=(B_g/gamma)m_M-(e/gamma)lambda,
gamma=gcd(e,B_g).
```

`w9r1-r6a-recursive-descent-review/proof.md`, sections 2–3, independently
passes these claims at their explicit SP1+SP3 scope. It also corrects the
thin-tube condition to `k+em>J`. Therefore the noncoprime `(8,12)` corner
gap stated in the earlier `w9r3-jsj-missing-slope-chart/proof.md` is repaired
for this admitted source class. It remains unavailable without SP1/SP3.
The depth consumer `bb1-r6-depth-descent-bypass/proof.md`, sections 0–3,
keeps the actual iterated companion and its edge identifications; its
`B_g=0` branch still needs the subtree inequality already at depth two,
and its `B_g!=0` branch is unchecked. Neither formula closes R6.

For **sole-active R7**, `w9r2-r7-sole-active-stein-trace/proof.md`,
Steps 0–1, kills inactive meridians by their **normal closure**, factors
the monodromy through the complement of the coprime active curve, and uses
the actual end-to-complement surjection to obtain a global central action.
Its first missing condition is invariance of the original plane open:
inactive missing index-one primes may be sent to retained primes.
Its Step 3 also fails if index-one missing caps are treated as trivial
fillings. Their actual surgery slopes remain. Thus even `o=1` alone does
not supply the full sole-active surgery consumer.

## 2. General peripheral theorem, with all residue ends retained

Fix one actual connected boundary torus cover, of an actual missing or
retained prime, in one fixed connector frame. Let `(l,m)` be the target
integral basis, with positive normal meridian `m`. Let `e>=1` be the normal
index and `n>=1` the degree of this **end** over its target normalization
end. A positive source meridian maps to `e m`. Choose a source longitude;
its image is `n l+k m` for an integer `k`, defined modulo `e` by that
choice. Thus the image lattice and degree are

```
Lambda=<n l+k m,e m>,              [Z^2:Lambda]=ne.
```

This is a conditional torus-cover statement: its use on a source requires
this actual peripheral adapter. It does not assert a global monomial chart
or smoothness of the normalization. The local index `n` is not in general
the global residue degree `f`. On compact normalized curves the indices
over each target end sum to `f`; a one-end polynomial `A1 -> A1` map has
`n=f`. Every end is retained in that sum.

**Theorem.** For any primitive target slope `h=a l+b m`, its action on this
connected torus block has common orbit length

```
o=ne/gcd(ne,ae,ak-bn).                              (T)
```

Its action on the `n` meridian cycles is translation by `a` modulo `n`,
with orbit length `n/gcd(n,a)`. In particular

```
o=1  <=>  n|a and e | (b-k*a/n).                    (G)
```

**Proof.** The torus action is translation on `Z^2/Lambda`. Its quotient
by the meridian action is `Z/n`, giving the asserted permutation of normal
inertia cycles. Put `g=gcd(n,a)`, `n'=n/g`, `a'=a/g`. A closed lift of
`Lh` requires integers `x,y` with `ny=La` and `ky+ex=Lb`.
The first condition forces `L=n'q`; substitution in the second gives
`e|q(n'b-ka')`. Its least positive solution is
`L=n'e/gcd(e,n'b-ka')`. Since `gcd(n',a')=1`,
`gcd(ne,ae,ak-bn)=g*gcd(e,ka'-bn')`, proving (T).
Taking `L=1` gives (G). All cosets have the same translation order. QED.

Changing source longitude replaces `k` by `k+te`, without changing (T)
or (G). The target fibre and longitude must change together under a target
frame change. This prevents the apparent contradiction between `k` and
`k-J` in the historical formulas.

For the final end basis `l=-h_eta`, the innermost fibre has `(a,b)=(-1,-J)`.
Consequently

```
o=ne/gcd(e,k-nJ),
o=1  <=>  n=1 and e|(k-J).                          (I)
```

Equation (I) is the repaired residue-sensitive gate at this precise boundary.
It does not apply an innermost fibre to an adjacent outer torus, where its
longitudinal coefficient can have absolute value greater than one.

## 3. Two failed extensions and their exact controls

**Variant 1: erase characteristic terms and use primitive leading weights.**
For the archived end `P(t)=t^8+t^6+t^5`, `Q(t)=t^12`, write `u=1/t`:
`A(u)=1+u^2+u^3`. At fixed `Q`, root labels are `u'=zeta u`, `zeta^12=1`.
The leading term distinguishes only the quotient by `mu_4`. The `u^2`
term separates two of these four labels but still identifies `u` and `-u`;
the `u^3` term separates the remaining pair. Erasing it collapses two
distinct points, so the proposed deformation cannot be a labelled isotopy.
Erasing both terms collapses all four labels in each leading cluster.

The repair retains the chain `4 -> 2 -> 1` and `J=3`, precisely the
reviewed Theorem E. At `b=0`, `k=19`: for `e=2`, the uncorrected corner
formula gives order two but the actual innermost formula gives one; for
`e=19`, the uncorrected formula gives one but the corrected one gives 19.
These are exact lattice controls, not asserted Keller sources. The repaired
end calculation survives; the unrestricted source and consumer do not follow.

**Variant 2: correct the end twist but keep the residue-one formula.**
Take `n=2,e=3,k=0,J=0`. The connected finite torus cover

```
(v,w) -> (t=v^2,eta=w^3),       (v,w) in (C*)^2,
```

has six labels. Its normal meridian has two 3-cycles. A target longitude
swaps those two cycles and has order two. The false residue-one formula
`e/gcd(e,k-nJ)` gives one. Formula (I) gives two. This is minimal with
both nontrivial residue index and ramification index at least three;
the absolute smallest such failure allowing index one is `n=2,e=1`.
It is an actual connected torus cover, with no invented retained labels;
it is not a plane Keller source and has no source cap or full support.

Retaining `n` repairs the arithmetic, but then the desired `o=1` conclusion
is impossible on this block for any `k,J`. This is a scoped no-go for an
extension of the gate that silently admits higher-residue one-end blocks.
The archive's `w8r3-r6a-cable-end-residue-one/proof.md`, Lemma F, already
identifies `f` with the innermost fibre's orbit length on meridian cycles
in its one-end scope. Its `A8` control shows that global centre arguments
alone do not force the piece fibre to become global or force `f=1`.

## 4. Consequence for the conditional actual `e=3,f=2` ledger

Keep exactly one original source
`R=C[P,Q] subset S=C[x,y]`, its fields `K subset L`, normalization
`A`, `Y=Spec(A)`, plane open `X=Spec(S)`, and complete omitted divisor.
The current `r4-residue/e3-f2-source/result.md` and its independent scoped
review conditionally supply an actual component map `psi(t)=t^2`, including
its unique infinity point of degree two. They do not supply a new source
or the end/Seifert admission. Their C3 and boundary-budget inputs remain
explicit premises.

**Conditional narrowing.** If this same component's actual end admits the
peripheral adapter of section 2, then its block has `n=2,e=3`. If the
consumed fibre has longitudinal coefficient `a=+1` or `-1`, its order is
necessarily two or six. In the innermost frame it is exactly

```
o=6/gcd(3,k-2J) in {2,6}.
```

Thus an admission that asserts `o=1` while retaining this component and this
fibre is inconsistent. A successful whole-source argument could use that
inconsistency after independently forcing `o=1`; the peripheral calculation
does not force it. Alternatively the consumer must use a different actual
slope or a direct bypass. Deleting one of the two meridian cycles changes
the actual degree-six torus block and is not a residue-one reduction.

All other missing and retained primes, all carrier factors, every analytic
branch and infinity place, and the same based connectors remain in the
source record. No finite marks from this component are substituted for
marks elsewhere. Index-one fixed meridian labels are not designated as
retained. Both `P` and `Q` are retained in the end reconstruction, and
neither ordinary complement generation nor a global fibre follows from
the peripheral group calculation.

## 5. Evidence, first gap and surviving suffix

`check_peripheral.py` independently builds the longitude and meridian as
permutations of all `ne` labels and computes cycle decompositions, rather
than calling the gcd expression to construct the action. Its exact finite
box is `1<=n<=6`, `1<=e<=8`, `0<=k<e`, primitive `(a,b)` with each
coordinate from `-5` through `5`: 17,280 checks pass. Positive and negative
controls include a slope with `a=2,n=2` where the gate does hold, preventing
an unjustified extension of `n|o` to arbitrary slopes. Two mutated formulas
are rejected. Root separation uses exact orders of roots of unity, not
floating point phases. `oracle-results.json` is the bounded certificate;
the universal statement is proved in section 2.

**First gap:** produce on the same actual complete source the required
marked peripheral block, and then the global or per-piece mechanism that
forces its fibre action to be trivial. For admitted residue-one deep
sources, the end-recognition prefix is already available; the all-depth
consumer remains open. For the higher-residue one-end block, no arithmetic
repair makes the primitive longitudinal fibre trivial.

**Surviving conditional suffix:** use the historical coprime slope theorem
in its original scope; use the reviewed all-characteristic end and
`k-J` lift on literal SP1/SP3 sources; use (T)/(G) once an actual general
peripheral block is supplied. The separate global-centralizer marking
result supplied by the sibling remains author evidence and is not used
as a proved premise here.

**Non-claims:** no new proof of the archived `f=1` slope formula, no new
proof of Theorem E, no construction of a Keller pair, no universal central
fibre, no trivialization of inactive caps, no transfer to the literal
`m=7/m=9` chart, and no R4/R6/R7 or parent closure.

**Next distinct test:** on the full source record containing the conditional
index-three residue-two component, identify the actual innermost fibre and
its inclusion into the full monodromy group. If it is a global centralizer
element preserving every actual retained marking, the separate complete
marking criterion would force order one and contradict its degree-two
residue-end permutation. The missing item is that global/marking producer,
not another enumeration of the peripheral lattice.
