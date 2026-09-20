# Nilpotent fold images cannot survive C4

21 September 2026. AUTHOR-PROOF, conditional on C/32 and its C/29
dependency. Source pin: b9993e8e. Discovery: Sol-low; development: controller.
No independent review or unrestricted JC2 conclusion is claimed.

## Statement and proof

Let F be the kernel of the standard fold B4 -> B3, a,c -> a, b -> b.
Let rho be a finite transitive B4 action on Omega, H a point stabilizer,
and L=H intersect F. Assume the two explicit conditions

    rho(F) is transitive;
    image(L -> F_ab) = F_ab.

If Q=rho(F) is nilpotent, then |Omega|=1.

Indeed K=rho(L) is exactly the stabilizer in Q: a lift in F of an element
fixing the base point belongs to H. Hence Omega=Q/K. The epimorphism
F -> Q induces an epimorphism F_ab -> Q_ab, so K maps onto Q_ab.
If K were proper, take a maximal subgroup M containing K. In a finite
nilpotent group every maximal subgroup is normal of prime index, whence
[Q,Q] is contained in M. Surjectivity gives Q=K[Q,Q], a contradiction.
Thus K=Q and Omega has one point.

C/22 supplies the first condition for a C4 survivor; C/32 supplies the
second at author scope. This excludes every nontrivial C4 action with
nilpotent fold image, not merely regular actions or normal stabilizers.
The proof does not say that surjectivity to abelianization forces equality
in an arbitrary finite solvable group.

## Explicit application: Burau parameter t=-1

In odd characteristic p the three-dimensional reduced Burau matrices at
t=-1 are defined over the prime field, even when written over a larger
field. On the normalized dual affine plane their generators are

    a(x,y)=(x,y+x), b(x,y)=(x-y,y), c(x,y)=(x,y+x-1).

These are the C/35 row/right actions: matrix words act left-to-right on
rows, so the affine map of gh is the map of h after the map of g.
The fold generator x0=c a^-1 is the
translation by (0,-1). The other free generator
z0=(b x0 b^-1)x0^-1 is the translation by (-1,0).
Thus the fold image is precisely the additive group F_p^2. These two
translations commute and generate all its elements, so no classification
of finite matrix groups is needed. Every transitive action factoring
through this matrix image has abelian fold image (possibly a quotient),
and the preceding theorem applies. This is an all-action exclusion
conditional on C/32, not just an exclusion of the natural affine action.
The C4 application also requires the marked retained-half-twist hypotheses
of C/22 (reviewed in C/23); the geometric source adapter is separate.

The displayed affine action faithfully represents the original matrix
image: a linear map fixing the distinguished vector and acting trivially
on all covectors taking value one on it fixes their differences and one
such covector, hence fixes the whole dual space.

## Boundary of the result

Primitive fourth-root parameters are not covered by this argument.
For those parameters a stabilizer intersection with a translation group
is initially only an F_p-subspace, not necessarily a subspace over the
minimal parameter field. Irreducibility over the latter field therefore
does not justify a zero-or-full dichotomy. A repair is being developed.

The cubic reflection quotient is another proposed consumer, but its exact
fold-image certificate is separate and is not asserted here. Neither
proper nonnilpotent Burau images nor arbitrary B4 representations are
excluded by this note. C/32's independent review remains load-bearing.
