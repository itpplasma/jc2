# Independent proof-audit: E6 peripheral paths

VERDICT: PASS (scoped; path-avoidance and positive-radius peripheral homotopy only)

## REVIEWED SCOPE:

I reviewed the frozen normalization, discriminant calculation, six based
square paths, the radial interval certificate, and the fixed-t0 normal
circle. I did not review the separate claim that the displayed words
generate C_{B5}(s2), nor any other group-generation argument.

## FROZEN INPUTS AND EXECUTION:

The reviewed hashes are:

~~~
6e37ea5c942c29a72c54a095156479508d10dd2a0594a69a6a04155841da3534  /tmp/sol-e6-peripheral-certified.md
537842c97f496a850a07d3bd2dbe6ba73cac5f2f7c46da4b9584dcf0347a8bdd  /tmp/sol-e6-peripheral.sage
2ac84ce586995f5fdd799c734569ec59f0338abdefd05f74208de3cc080084d3  /tmp/sol-e6-peripheral.md
5b9d52849447c9c81ee7212f0b209465509e4a614bc2ed743c3b358f5bad45b1  /tmp/sol-e6-peripheral-certified.log
~~~

The certified script also records the pre-certification script hash
fc5ba58cd488f9793956e33c1358a7f68b05569b4beea78cfba8706e09142c3a.
The fresh replay from /home/ert/proj/jc2, with the same script, exited 0
and reproduced the log hash above (37 certified directed segments, maximum
subdivision depth 16). It printed 20 'Singularity detected. Abort Sirocco'
lines; their significance is addressed below.

## EXACT DISCRIMINANT:

For f(z)=z^5-(5/3)z^4, a=-f', and b=t f'-f, direct exact algebra gives

~~~
q_t = z^3+(2t-5/3)z^2+(3t^2-10t/3)z+4t^3-5t^2
disc_z(q_t) = -(200/81)*t^2*P(t)
P(t) = 81t^4-162t^3+36t^2+30t+25
~~~

An independent exact check gives gcd(P,P')=1, P(0)=25, and P(1)=10.
Thus the six finite normalization punctures are exactly 0, 1, and the four
simple roots of P. For F(z,t,r)=f(z)+a(t)z+b(t)+r, independent symbolic
expansion agrees with

~~~
disc_z(F) = (3125/243)*r*K(t,r)
K = k0 + r*k1 + r^2*k2 + 243*r^3
k0 = 768*t^8*(t-1)^3*P(t)
~~~

The k1 and k2 coefficients are exactly those in the reviewed Sage script.
There is no algebraic mismatch in the certificate's main identity.

## PUNCTURE AND PATH COVERAGE:

The script uses rho=1/200 and the positively oriented diamond

~~~
s-i*rho -> s+rho -> s+i*rho -> s-rho -> s-i*rho
~~~

with the straight stem from t0=2-2i to the bottom vertex and back. An
independent Sage QQbar comparison gave

~~~
minimum pairwise center distance squared > (2*rho)^2 = 1/10000
displayed minimum: approximately 0.000830102220282966
~~~

so the six radius-rho disks are pairwise disjoint. Every diamond is inside
its such disk and therefore surrounds exactly its assigned normalization
puncture. The interval inequality below also proves every stem and every
diamond edge avoids all punctures: at r=0 it implies k0(t) != 0, whose zero
set is precisely the six listed points. Hence the based paths are genuine
paths in the punctured normalization, not merely plotted paths.

## RADIAL CERTIFICATE AND PERIPHERAL HOMOTOPY:

For every dyadic subinterval of all 36 path edges (six loops, six edges each)
and the constant-t0 normal-disk check, the script proves with outward-rounded
212-bit complex intervals

~~~
|k0(t)| > |epsilon|*|k1(t)| + |epsilon|^2*|k2(t)| + 243*|epsilon|^3.
~~~

The exact QQbar endpoints and real dyadic parameter intervals enclose every
point of each affine segment. Reverse triangle inequality therefore gives
K(t,r) != 0 for every point on every segment and every complex r with
0 < |r| <= |epsilon|. Since the other discriminant factor is r, the
pushed-off paths lie in the polynomial complement, and the whole
positive-radius annulus is free of the discriminant. The same argument at
t=t0 makes the four-sided r-loop a genuine normal meridian.

The word “contraction” must be read in this positive-radius sense: use
r=u*epsilon with u in [delta,1] for any delta>0, then choose delta as small
as needed. A homotopy whose endpoint is r=0 would not lie in the complement,
because r=0 is on the discriminant. With that standard open-annulus
qualification, the radial argument is valid.

It also supplies an actual framing, not just a formal parameter loop. Here
a'(t)=-f''(t)=-20*t^2*(t-1); on every frozen edge the interval proof gives
t != 0,1. Thus the map (t,r) -> (a(t), b(t)+r) has nonzero Jacobian a'(t)
along the boundary/stems, so the vertical r-direction is a transverse local
framing there. The small diamond boundary, pushed at any sufficiently small
positive radius, is consequently the corresponding peripheral longitude;
the fixed-t0 r-circle is its meridian. No limit through the discriminant is
being used.

## CONTINUATION WORD STATUS:

The interval calculation certifies geometric path avoidance and the
positive-radius homotopy independently of root continuation. It does not
certify that Sage's printed Artin words are the unique/correct braid words
for those paths. 'braid_in_segment' invokes Sirocco continuation; its
'followstrand' catches continuation exceptions and retries at doubled
precision. The 20 diagnostic lines in the receipt are therefore evidence
of numerical fallback, not a failed interval certificate and not a
kernel-level certificate of the word block. Exact QQbar endpoints and
term-for-term replay improve reproducibility but do not change this trust
class. The printed commutation and permutation checks likewise do not
certify the infinite braid subgroup equality.

## FIRST BAD BRIDGE:

None within the reviewed radial/path scope, after the explicit positive-radius
interpretation above. If the packet is read as claiming that
'braid_in_segment' plus a successful exit proves the displayed words as
exact Artin continuations, that bridge is unsupported; it is outside the
scoped radial certificate and must not be imported as a theorem.

## REPLACEMENT ARGUMENT:

None needed for the scoped claim. The exact repair for any literal
“contraction to r=0” wording is to state the annular homotopies for
r=u*epsilon, u in [delta,1], for arbitrary delta>0, followed by the
standard local peripheral interpretation. The interval inequality is
already strong enough for every such delta.

## CONDITIONAL SUFFIX THAT SURVIVES:

The normalization, six correctly based puncture loops, actual positive-radius
normal framing, and the existence of genuine geometric peripheral loops all
survive. The displayed braid list may be retained as a reproducible
computational candidate, conditional on an independent certified
continuation/word-identification audit.

## UNNECESSARY DEPENDENCIES:

No group-generation, centralizer-equality, permutation-surjectivity, or
fiber-meridian enumeration is needed for this scoped pass. The large-epsilon
negative control is useful sanity evidence but is not used in the proof.

## NON-CLAIMS:

This report does not establish the seven words' equality to the full
C_{B5}(s2), any subgroup-generation statement, or a certified braid word
transcript. It does not audit the separate centralizer/group bridge.

## REOPENING CONDITION:

Reopen the scoped pass if the path list, rho, epsilon, endpoint ordering, or
polynomial changes; if any interval segment loses its strict margin; or if
the claim requires the endpoint r=0 to lie in the complement. A separate
review is required before treating the printed Sirocco words or their group
equality as proved.
