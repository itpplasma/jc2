# Luna proof audit: canonical quartic peripheral words

VERDICT: FAIL WITH SCOPE

The actual loop-transport computation passes in the four-root braid frame.
The stronger literal identification of that frame with C/14's protected
generators is not established by C/21 and, under the natural literal reading,
is false.  The finite root-frame subgroup statement survives exactly; the
marked C/14-coordinate statement needs a word-level source-basis transport.
There is a second, separate boundary: the checker verifies one finite
q+epsilon push-off but does not certify its homotopy to an infinitesimal
normal-circle push-off.

## REVIEWED SCOPE

I reviewed C/21, its Sage checker, the C/14 protected raw presentation,
the H-root adapter, all four finite normalization loops, the normal square,
the large affine loop, and the stated Hopfian source-to-root argument.
No cover enumeration or centralizer substitution was used.

## Frozen inputs and evidence pin

The requested review pin was research HEAD
`682c65de2c98d3e58d434706772a4ddcd6efb485`.

| input | SHA-256 | git blob |
|---|---|---|
| C/21-quartic-peripheral-words.md | `f285153b0544d17dd0ee15bede7849a6528b6539319b13fd53d7c92ddbb8bba7` | `c8216f47c5f7f7571d998813aabb514441ffb42b` |
| check_quartic_peripheral_words.sage | `42908a5ebd7721772c1f831bd8dbbe7cbf6d8b7446b1a13f72bcb6e3914c5c20` | `55feda98c04c7559c98780d4744b390d0d47d397` |

The two frozen files remained unchanged.  Shared HEAD later advanced to
`fa9684b40c82fa15566c113b09be5da2fed1eb1a`; that later movement is not the
review input.

## FIRST BAD BRIDGES

C/21 computes the three explicitly chosen q-fiber meridians in the standard
root braid group as

```text
(A, B, B*C*B^-1),   A=s0, B=s1, C=s2.
```

This is a valid, generating root-frame triple.  It is not the image of the
C/14 protected generators if the displayed C/14 letters are read literally.
C/14's frozen raw relators are R1,R2,R3.  Substituting
`a=A, b=B, c=B*C*B^-1` into them in exact `BraidGroup(4)` arithmetic gives

```text
raw relators vanish = [ False, False, True ]
A*(B*C*B^-1) != (B*C*B^-1)*A
```

Thus the proposed triple cannot be the marked image of C/14's protected
presentation: a homomorphism must kill every R_i.  C/21's q-fiber paths
are an alternate geometric basis unless an additional source-basis
transport is supplied.  C/14 pins p0 and root ordering but does not pin
the q-plane anchor/arcs used by C/21.  The checker only asserts the
root-frame triple; it does not compare it to C/14's protected generators.

The exact repair is to retain distinct notation.  Write A,B,C for the
root-frame generators and conclude
`phi(Gamma) = <A,C,B*A^2*B>` in the root B4.  To state the subgroup in
C/14's protected coordinates, provide the actual words for the C/21
q-fiber basis in C/14's x0,x1,x2 basis (or explicitly amend the source
basis convention and rerun the marked van Kampen transport).  Do not set
the C/14 protected tuple to `(A,B,B*C*B^-1)`.

Separately, C/21 calls the finite section q(t)+epsilon a normal-circle
representative.  The checker proves that the selected finite paths have no
detected root collision, but it does not check the two-parameter homotopy
q(t)+lambda*epsilon for 0<lambda<=1, nor give a tubular-neighborhood
bound.  At lambda=0 the path is on the curve, so continuity at zero alone
is not a proof.  The exact root-frame words are still valid for the finite
paths; the normal-bundle interpretation requires either a scaling/interval
certificate for lambda in [delta,1] and a small delta tubular argument,
or an explicit tubular-neighborhood lemma.
The exact obstruction is elementary: for a scalar offset r,

```text
F(p(t),q(t)+r) = -r * (r^2 + 3*r*(t^4-2*t^2-2)
                      + 3*(t-1)^3*(t+1)^3*(t^2-3)).
```

Thus an interval/root-isolation bound excluding the two nonzero quadratic
roots from the segment 0<r<=epsilon on every listed path would be an exact
repair; the current checker does not perform that two-parameter check.

## Exact algebraic and source checks

For H(z;p,q)=z^4-6z^2-4pz+3q, exact symbolic arithmetic gives
`disc_z(H) = -2^8*3^3*F(p,q)` and substitution gives
`H(z;p(t),q(t))=(z-t)^2(z^2+2tz+3t^2-6)`.
The normalization derivative roots are t=+/-1; the only nontrivial
parameter collision is t=-u, t^2=3.  Hence the four finite puncture
branches are exactly +1,-1,+sqrt(3),-sqrt(3).

At p0=9/2-(9/2)i, exact QQbar selection with algebraic-real inequalities
chooses the unique t0 with real part < -1 and imaginary part < 0.
The three q roots are, in exact-real-part order, approximately

```text
-9.7634926435 + 6.6746690300 i
 1.7651554180 + 6.8990759237 i
13.9983372255 -13.5737449537 i.
```

The first is q(t0), so the checker and independent replay use the same
q-base anchor q(t0)+epsilon.  Exact tests gave p(t0)=p0, F(p0,q(t0))=0,
and F(p0,q(t0)+epsilon) != 0.  The independently chosen t0 passed exact
AA inequalities; the candidate's floating selection has large margins.

The normal square vertices are q0+epsilon, q0+i epsilon, q0-epsilon,
q0-i epsilon, q0+epsilon.  Its signed area is positive
(2*|epsilon|^2 > 0), so it is positively oriented.  Since p'(t0) != 0,
the fixed-p q-offset is transverse at the regular base point.  The four
small t-squares have the stated bottom-right-top-left orientation.

## Independent actual loop replay

I independently rewrote the path construction with Sage 10.9 and ran it
under a 180-second timeout.  It used exact QQbar coefficients and
`braid_in_segment` on each affine segment, with no import of C/21's
expected words.  Exit status was 0; stdout SHA-256 was
`00a27522e3b99324a6e92ce95370dd3ed29e1f59fd6a38c7bc47e967d3b21367` and
stderr was empty.  The returned words were

```text
cusp+ : s1*s0*s2*s1*s2^-1*s1*s2*s0^-1*s1^-1
cusp- : s1*s0^2*s1*s0^-1
node+ : s1*s0*s2*s1*s0*s1^-1*s2^-1*s0^-1*s1^-1
node- : s0*s2*s0^-1
normal : s0
large  : s1*s0*s2*s1*s0*s2^-1*s1*s2*s0*s1*s2*s0^-1
```

With U=B*A^2*B, exact B4 equality checks give the finite structural forms
`A^-1*C^-1*U*C`, `U*A^-1`, `A*C*A^-1`, `A*C*A^-1`, and `A`.
The finite product equals the printed large loop.  Its inverse is the
positive projective infinity loop because a positive CCW loop in the local
coordinate w=1/t is clockwise in the affine t-coordinate.  This validates
C/21's infinity orientation and word as a root-frame computation.

A second independently written replay forced 212-bit interval precision
on every segment.  All five expected root-frame words matched; exit status
was 0 and stdout SHA-256 was
`7a2c002b471ecc5cf04f8af92a19fde43133da0be5ac39063fad73a23f352a2d`.
The candidate checker itself also exited 0 under Sage 10.9; its stdout
SHA-256 was `2fe38aa6adf1bfa473b045cfb08fbbcdc92e9f43d5a416325f72ab17f5e23d01`.

## Independent common-root-frame replay

I separately replayed the three q-fiber meridians at the same p0 and
anchor, using the exact-real q-root order above and 212-bit intervals.
The result was

```text
fiber_images = [s0, s1, s1*s2*s1^-1]
qbase_is_first = True
recover_c = s1^-1*(s1*s2*s1^-1)*s1 = s2
```

This proves that the explicitly chosen C/21 fiber basis maps onto the root
B4 and that its root-frame images generate A,B,C.  It does not prove that
this basis is C/14's protected x0,x1,x2 basis; the raw-relator test above
shows why that distinction matters.

## Onto, injectivity, and Hopfian scope

Once the C/21 q-fiber loops are declared as a geometric source basis, their
images generate root B4.  Zariski--van Kampen says fiber meridians generate
the affine source group, so the source-to-root map is onto.  C/14 supplies
an abstract source isomorphism G ~= B4.  Since B4 is finitely generated and
residually finite, it is Hopfian; composing the source isomorphism with the
onto root map gives a surjective B4 endomorphism, hence an isomorphism.
The needed implication is 'finitely generated residually finite implies
Hopfian'; Hopfianity is not literally equivalent to residual finiteness.

This proves full unmarked source-faithfulness/root-frame injectivity under
the explicit geometric-basis convention.  It does not transport the
C/14 protected marking.  The standard centralizer lemma is unnecessary
for both generation and the displayed root-frame word calculation.

## CONDITIONAL SUFFIX THAT SURVIVES

The following exact statement survives unchanged:

* For the canonical H-root map, the image of the normal square and the four
  finite deleted-parameter loops, with the stated positive finite framing,
  is `<A,C,B*A^2*B>` in the root B4.
* The positive affine large loop is the product of the four finite words,
  and the positive projective infinity loop is its inverse.
* The root map is onto, and is injective after the stated geometric-basis
  convention and the standard finitely-generated-residually-finite
  Hopfian input.

## NON-CLAIMS AND REOPENING

This review does not certify Sage's interval implementation in a kernel;
it certifies reproducible exact-algebraic inputs plus independent discrete
replays.  It does not establish a projective-complement group, arbitrary
two-cuspidal quartics, or a literal C/14 protected-generator formula.
Reopen the marked claim only after C/14's q-plane anchor/arcs are fixed and
an explicit word transport to the C/21 basis is checked against all C/14
raw relators and the protected Tietze images.

REPLACEMENT ARGUMENT: use the root-frame statement above; for a C/14-marked
statement, add the missing source-basis transport and then rerun this
independent root replay.

UNNECESSARY DEPENDENCIES: the centralizer lemma and any cover enumeration.
