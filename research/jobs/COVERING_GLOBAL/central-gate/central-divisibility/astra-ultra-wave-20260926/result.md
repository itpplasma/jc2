# Central divisibility: the complete, framed Kummer obstruction

26 September 2026. AUTHOR PROOF / two scoped no-go controls and a conditional
producer. Fresh independent Luna review is required. Consumer:
`COVERING_ROW8C_GATE`. No project state is promoted.
Base: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
Archive: `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

## Frontier

**Terminal claim:** force the historical central-fibre orbit LENGTH to be
one on every actual required piece, in its prescribed target-normal frame.
**Established inputs used:** the archived literal corner has
`eta=u^k w^e`, `k=eb+r+s-1`; under the coprime marked-end adapter the fibre
is a negative u-turn with eta fixed. These are conditional SP1--SP4 source
statements, not an admission theorem. The archived later depth repair uses
`k-J`; it is not reproved here.
**First gap:** derive triviality of this framed Kummer class from the same
complete original source. A principal target divisor or a root of its
unframed normal coefficient is insufficient.
**Falsifier:** a finite local-source control satisfying the exact volume
identity with nontrivial prescribed fibre, including every pullback prime.
**Mode/result:** FALSIFY then REPAIR. Two exact controls defeat volume-only
and global-divisor-root variants. The surviving complete-curve criterion
identifies a precise new source input; it does not produce it.

## 1. One complete localized family

Over C, fix coprime integers `2<=r<s`, `e>=2`, and put
`d=r+s-1`, `c=(r-1)(s-1)`. Consider the SAME two outputs

```
Y=Spec C[t,t^-1,z],  U=Spec C[P,Q,Q^-1],
P=t^r+t^(1-s)z^e,   Q=t^s,
M={z=0},            X=Y\M=(C*)^2.
```

This is an actual finite normal map `Y -> U` of degree `es`. Indeed its
coordinate algebra has successive monic equations

```
t^s=Q,        z^e=t^(s-1)(P-t^r).
```

The first makes t a unit, and the second presents exactly the stated
Laurent polynomial source ring. Their monomial bases show freeness of rank
`es`. Direct differentiation, keeping BOTH outputs, gives

```
dP wedge dQ = -es z^(e-1) dt wedge dz.
```

Thus `X -> U` is etale. The single actual omitted prime is M, of normal
index e and residue degree one over the cusp `D:{P^s=Q^r}` in U. Its
normalization parameter is t. This is a localized, non-plane control:
`X != A2`, the finite target line `Q=0` is deleted, and P has a pole at
t=0 on the proposed affine completion. It is NOT a Keller counterexample.

All factors above D must be retained. For every `s`-th root `xi` of one,

```
P-xi*t^r = t^(1-s)(z^e-(xi-1)t^d).
```

For `xi=1` this gives M with multiplicity e. For each `xi!=1`, let
`g=gcd(e,d)`; the polynomial `z^e-(xi-1)t^d` has exactly g irreducible
Laurent-binomial factors. Each gives a retained prime, normal index one,
residue degree `e/g`. To verify irreducibility after factoring, write
`m=e/g`, `n=d/g`: the remaining equation is `z^m=alpha*t^n`, with
`gcd(m,n)=1`, and has normalization `t=v^m,z=beta*v^n`, `v in C*`.
Its Laurent coordinate ring is C[v,v^-1], by Bezout. Each factor therefore
has exactly two completion places v=0 and infinity; neither is erased.
The residue parameter on D is a fixed root-of-unity multiple of t, so the
residue degree is m. The complete degree sum is

```
e + (s-1)*g*(e/g) = es.
```

M also has both places t=0 and infinity. Every retained prime is defined
by the actual open X, not by fixed labels. Normal index one does not mean
that a missing prime could be relabelled retained. This control makes no
ordinary-generation statement about an original complement.

In the compactification `P1_t x P1_z`, Mbar has self-intersection zero.
At its infinity point, use `u=1/t`, `w=z`, so b=0 and exactly

```
Q=u^-s,  P=u^-r(1+eta),  eta=u^d w^e.
```

Hence the historical corner volume identity `k=eb+r+s-1` holds with k=d.
At fixed nonzero eta, direct continuation around one negative u-turn
multiplies w by `exp(2*pi*i*d/e)`; its order is the least positive L with
`e | Ld`. This uses the same eta, meridian, and longitude throughout.

## 2. Failed variant A: exact volume and full component multiplicities

Take `(e,r,s)=(3,2,3)`. The degree is nine and the Jacobian is `-9z^2`.
There is one missing `(e,f)=(3,1)` prime and exactly two retained
`(e,f)=(1,3)` primes:

```
M: z=0,
E_1: z^3=(xi_3-1)t^4,
E_2: z^3=(xi_3^2-1)t^4.
```

Their normalizations are all C*, each with two explicitly retained ends.
The degree sum is `3+3+3=9`. The exact corner is `eta=u^4 w^3`, and the
central orbit length is three, not one. Thus the volume identity and all
these multiplicity/residue data do not imply divisibility.

The missing compact-curve input is visible: in a rational finite normal
frame the coefficient is `a_eta=t^-4`. Its complete divisor on P1 is
`-4[0]+4[infinity]`. The deleted finite place compensates the infinity
residue modulo three. A one-infinity slogan has silently lost t=0.

## 3. Failed substantive repair B: root the global divisor coefficient

The original target divisor has the global equation `G=P^s-Q^r`.
Its pullback's first normal term along M is

```
G(F) = s*t^c*z^e + terms divisible by z^(2e),
a_G=s*t^c,       c=rs-r-s+1.
```

This is a literal associated-graded coefficient. But the target framing
consumed by the fibre is eta, and their EXACT relation is

```
G=t^(rs)*((1+eta)^s-1),
a_eta=a_G/(s*t^(rs))=t^-d.
```

Take `(e,r,s)=(2,3,5)`. The finite map has degree ten, Jacobian `-10z`,
one missing `(2,1)` prime, and four retained `(1,2)` primes
`z^2=(xi_5^j-1)t^7`, `j=1,...,4`. Each has both normalized ends.
The global-divisor coefficient is `a_G=5t^8`, a square in C(t), whose
complete divisor `8[0]-8[infinity]` is even. Even supplying this root,
normal-line triviality on the cap, and `Pic(P1)[2]=0` does not help:
`a_eta=t^-7` has odd valuations and the prescribed fibre has order two.
The transition `t^-15` between target frames carries the obstruction.

This is a failure of the proposed root-to-fibre inference, not a claim
that the two target markings are interchangeable. A correct source
argument MUST retain the frame transition. The example has the smallest
possible transverse index two; among coprime `2<=r<s` it first fails at
`(r,s)=(3,5)` when ordered by r then s within this family. No minimality
claim is made among all geometric controls.

## 4. Surviving complete-curve producer, with exact scope

Let C=P1 be the normalization of ONE actual cap curve. Suppose a
prescribed source rational normal frame and the ACTUAL target marking
of the consumed fibre produce a meromorphic coefficient `a in C(C)*`.
Changing the source frame multiplies a by an e-th power, so the class
`[a] in C(C)*/C(C)*e` is unchanged. Changing the target frame by c
multiplies this class by [c]; it cannot be forgotten as in section 3.

**Complete-curve criterion.** If `e | ord_p(a)` at every point other than
one possible distinguished infinity point, then `[a]=1`, every local
Kummer monodromy is trivial, and the cover `w^e=a` splits into e rational
sections. In particular the infinity winding is divisible by e.

**Proof.** A rational function has divisor of degree zero, so the missing
valuation is also a multiple of e. In an affine coordinate T, write
`a=c0*product(T-alpha)^(v_alpha)` including every finite zero and pole.
Each `v_alpha/e` is integral. Thus `a=c0*b^e` for a rational function b;
a constant e-th root exists over C. The e factors `w-zeta_e^j*c0^(1/e)*b`
are ALL the sections. Locally a unit has an analytic e-th root, so the
ramification index of a component is `e/gcd(e,ord_p(a))`. This also proves
the equivalent formulation: a Kummer cover of P1 unramified outside at
most one point cannot be nontrivial. No connected-component factor is
suppressed. QED.

The local hypothesis is about the FRAMED coefficient, not just a divisor
class or its total degree. For a higher-genus completion, a divisor
multiple of e can leave an e-torsion Picard obstruction; the elementary
P1 proof deliberately does not claim a general-curve analogue.

For the historical normal bundle of degree -b, its source-frame transition
adds eb to the infinity exponent and hence does not alter its class modulo
e. For a corrected depth fibre, the supplied J twist must also be included
before applying this criterion. These observations do not produce J,
residue-one admission, the complete cap curve, or global centrality.

## 5. Evidence, exact gap, next tactic

`check.py` differentiates the two Laurent-polynomial controls, expands
`G(F)` independently, checks every expected prime factor via the root-of-
unity product identity, reads coefficient valuations, and computes orbit
length by iterating the residue permutation. `check-results.json` records
both controls and positive/mutated frame tests. Its arithmetic is exact;
it certifies these controls, not a universal source producer. The proofs
above establish the stated family and conditional criterion.

Read sources: archived `research/frontier-prompts-20260921/R1-TUBE/
slack-one-445e31a3-astra/03-marked-collar-repair.md` and
`research/connector-20260923/recursive-end-descent/source_lift.md`; current
job capsule, mathematical contract, sibling reconstruction packet, and
unreviewed bank I071/I080/I146. Bank entries are hypotheses only.

**First actual-source gap:** on the unchanged
`R=C[P,Q] subset S=C[x,y]`, produce the consumed fibre's framed normal
coefficient on the complete normalization and prove vanishing modulo e of
EVERY other finite and infinity valuation, including singular image marks,
residue ramification and all intersections with retained/missing support.
Alternatively prove cancellation of the exact target-frame transition by
a different global mechanism. Polynomiality of both outputs is the key
source distinction missing from these localized controls, but no theorem
here derives the necessary valuation statement from polynomiality.

**Surviving suffix:** once this source input and the P1/residue-one/fibre
adapters are supplied, section 4 forces the historical divisibility. Keep
all carrier factors, analytic branches, prime markings, infinity places,
and the same based connector frame for the eventual group consumer.

**Non-claims:** no Keller source, no new nilpotent or unmarked-formal
obstruction, no substitute scalar ledger, no ordinary complement
generation, no extension to higher residue, no global centralizer producer,
and no R4/R6/R7 or parent closure.

**Next distinct tactic:** inspect the actual finite places of the framed
normal coefficient, including its transition from the principal target
curve equation. A proposed source theorem must kill the specific t=0
compensation in control A AND the non-e-divisible target-frame transition
in control B; merely rooting the principal divisor fails the second test.
