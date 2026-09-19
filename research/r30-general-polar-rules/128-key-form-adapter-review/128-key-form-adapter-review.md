# Independent review: KF-1/KF-2 key-form source adapter

19 September 2026. This is a bounded review of section 4 of
frontier-cross-domain-20260919/06-literature-history-and-unorthodox-transfer.md.
It audits only the proposed source adapter, not the cited literature claims
generally, and makes no key-form computation.

## Verdict and frozen inputs

VERDICT: PASS WITH SCOPE

The KF-1/KF-2 obligation is well-posed as an explicitly open adapter task:
before any primitive-compactification or polynomial-curve criterion is used,
one must connect the actual finite Keller normalization to an algebraic model
that preserves the relevant valuations, all boundary branches, and the
original coefficient data. Packet 06 already identifies this as the dangerous
first arrow and does not claim that it has been proved.

The reviewed inputs were frozen at
HEAD=fcc19ee2918f1fff8b9777e86399ec4ff3556532:

~~~text
0104c1b9eb45c316948afc846b2bb81206e822c470fad5a28833fa0bf4b308fa  frontier-cross-domain-20260919/06-literature-history-and-unorthodox-transfer.md
8cd6b36d00cd0401b7d520f3661cac2bd99966912e0a0fc9bfc98796b3ee3faa  frontier-native-fiber-trace-20260919/02-finite-normalizer-and-surface-control.md
78c0d3f8f699cd8fedeef2b6a0ddfc8086c05bc9f8093088f175d8e81013c02d  frontier-cross-domain-20260919/08-boundary-degree-versus-sheet-degree.md
0258022a85b0b2a4ec2b368595563ea28d85970c874bf9659f8d75c49ce934da  123-reconstruction-screen-review/123-reconstruction-screen-review.md
d5821daa35f615e6ca032d4083c37102e936ea027ed974ac06a643d54987d5a8  125-boundary-degree-review/125-boundary-degree-review.md
~~~

No PLAN, proof graph, route ledger, or frozen registry was edited.

## Exact source object and proposed consumer

For an actual polynomial Keller pair, the available source object is the finite
normalization

~~~text
A = C[P,Q] subset B = C[x,y],   L=Frac(B),
S = integral closure of A in L,  Y=Spec(S),
pi:Y -> Spec(A)=A2,              X=Spec(B)=A2 open in Y.
~~~

The finite-normalizer note supplies Y as a normal affine surface finite over
the target, with boundary divisors E_i=Y minus X. This is an actual algebraic
object. It does not, by itself, supply a projective compactification with one
irreducible curve at infinity, a contraction of all other boundary components,
or a polynomial curve carrying every relevant branch.

The intended consumer is coefficient-sensitive key-form algebraicity. Its
logical use is legitimate only after an adapter has produced one of the
following exact objects:

1. An algebraic primitive compactification of the source plane, with a normal
   compactification, one specified irreducible curve at infinity, the chosen
   divisorial valuation, and a common algebraic resolution/birational map
   relating it to the actual finite normalization. The map must identify the
   original rational functions and their key-form coefficients, not only the
   dual graph.

2. An explicit polynomial-curve adapter, including its equations or
   parametrization, all branches at the required infinity, the field-degree
   and ramification data, and a proved source/target map identifying its
   Puiseux valuations with the actual boundary valuation. A formal branch or
   a favorable common prefix is insufficient.

These are concrete, checkable deliverables. They make KF-1 (valuation and
primitive-model identification) and KF-2 (algebraic contraction or
polynomial-curve realization) a well-posed research obligation, while keeping
KF-3 key-form calculations downstream.

## First unsupported bridge

FIRST BAD BRIDGE: passing from the actual finite normalization Y, or from one
of its formal/analytic boundary valuations, to a certified algebraic
primitive compactification or an all-branch polynomial-curve adapter whose
global key forms are the actual source key forms.

The finite-normalizer facts establish only an affine normal surface containing
the source plane and a finite map to the target. They do not imply:

- that the several boundary divisors can be contracted to one irreducible
  boundary while retaining an algebraic normal compactification;
- that an analytic contraction is algebraic, or that it is compatible with
  the finite map and the functions P,Q;
- that one selected divisorial valuation represents every branch and
  collision relevant to the original map; or
- that prescribed formal Puiseux data are realized by a polynomial curve with
  all required branches and the original coefficient field.

Thus a negative key form obtained after an unproved analytic contraction would
show only that this auxiliary contraction is nonalgebraic. It would not
contradict the original polynomial Keller normalization. This is precisely
the source-to-adapter gap that KF-2 must close.

## Minimal adapter contract

A successful KF-1/KF-2 result should record, at minimum:

~~~text
INPUT:
  actual (Y, X=A2, pi, boundary divisors E_i) from a finite Keller pair;

VALUATION:
  selected divisorial valuation(s), centers, residue fields, ramification,
  and a proof that all branches needed by the consumer are included;

ALGEBRAIC ROUTE:
  a common normal algebraic model W, morphisms/rational maps to Y and the
  primitive compactification, an algebraic contraction certificate, and one
  irreducible boundary curve at infinity;

POLYNOMIAL-CURVE ROUTE (alternative):
  explicit polynomial curve/parametrization, all infinity branches, field
  degree, and a source-faithful map realizing the same valuation data;

PRESERVATION:
  equality of the relevant rational functions, key-form coefficients, and
  branch/ramification data under the adapter;

CONSUMER INTERFACE:
  exact hypotheses needed before any key-form algebraicity or existence
  criterion is applied.
~~~

A relative-Proj or section-ring construction could be an algebraic contraction
certificate, but merely drawing a negative-definite analytic configuration or
contracting it analytically is not one. Likewise, a polynomial curve satisfying
one Puiseux branch is not an all-branch adapter.

## What remains valid

The packet's four-stage architecture is useful conditionally:

~~~text
actual finite normalization
  -> certified algebraic primitive model or polynomial curve
  -> coefficient-preserving global key forms
  -> key-form obstruction
  -> separately proved contradiction.
~~~

The first arrow is open; the later arrows cannot be consumed until it is
closed. Packet 06 correctly keeps current trace and retained-divisor proofs
independent of KF-2. The finite-normalizer/Y_a surface is a valid control and
does not itself provide the primitive source adapter.

## Controls and non-claims

The reviewed controls distinguish source geometry from formal data: packet 03
excludes only its affine-in-one-source-coordinate class, packet 08 supplies a
finite Y_a boundary-degree restriction, and 118/119 remain bounded
reconstruction evidence. None constructs the compactification/curve adapter.

This review does not audit Mondal or any other literature theorem, does not
assert algebraicity or nonalgebraicity of a proposed contraction, and does not
compute key forms. It does not classify actual finite normalizers, exclude
other boundary surfaces, or advance unrestricted JC2.

REOPENING CONDITION: provide the adapter certificate with the exact
valuation/branch/source-map preservation above. Only then is a coefficient
obstruction from the primitive key-form criterion evidence about the original
Keller normalization rather than an auxiliary analytic model.
