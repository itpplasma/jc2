# Independent review: actual (6,9), I=1, j=2,e=3 gluing

23 September 2026. Fresh reviewer, not the author. No authority edits.

VERDICT: PASS

REVIEWED SCOPE: the exact complete irreducible actual plane Keller source
admitted by the reviewed (6,9), I=1 shared-edge theorem, at j=2,e=3.
Its supplied same-source filling cannot be S3. This excludes that cell;
it neither excludes other cells nor constructs a Keller source.

FIRST BAD BRIDGE: none within this scope.

## Frozen evidence and dependencies

Base 4da77022870789282966614411f775bd970e53a6; candidate patch SHA256
fd0926910c29f1b283fe6035e4c952029ea00baea594113dbb9742be703c7490.
Every candidate and dependency hash in freeze.json matched. I read the
frontier/route context, the shared-edge proof and scoped review, and Bridge B
with its review, and used the context tree for their relationship. The
shared-edge actual-source entrance is an unchanged reviewed premise; this
review does not purport to independently reprove its entire historical
geometry. Bridge B by itself is conditional, whereas the shared-edge source
adapter supplies those conditions here. The closest hostile control is
precisely the shared-edge degree-three marked companion: it survives all
earlier arithmetic and fibre-order restrictions.

The proof-audit skill and mathematical contract were applied. Checkout state
was inspected and origin fetched; unrelated files were left alone. Hashes
are provenance, not mathematical tests.

## Reconstruction

Here q divides 2. For q=1 the Euler equation gives r=0, and the ordinary
condition n|16, gcd(n,6)=1 gives n=1. For q=2 it gives r=1 and only an
order-two inherited cone. The sheet equations imply s=3-k and a0=3k-3,
where s is the sum of nonordinary fibre degrees. Thus k=1,2,3 are the only
possibilities. At k=2 there are three ordinary companions and at least one
nonordinary companion, so t=4 and the cable equation fails. At k=3 all six
companions are ordinary and it fails again. At k=1, t=2,v=1, and s=2
forces both fibre degrees to equal one. The companion actions are therefore
transitive degree-three trefoil actions with trivial central fibre, a
transposition for x, and a three-cycle for y. They are unique up to labelling.

The cable distinguished degree is four. Restoring its one retained tube
leaves a planar three-boundary Seifert base with one order-three cone.
The exact source basis has h*=4m_M-lambda; therefore capping by lambda
adds order four, leaving annulus base with orders 3 and 4. This uses the
signed source cap, not a chosen surgery.

I reconstructed the Schreier calculation in the stated right-action
convention. With the given spanning tree, the three lifted relators are
a d^-1 c^-1, a c^-1 d^-1, b^2 c^-1 d^-1; the retained singleton gives
c^-1. Consequently c=1 and a=d=b^2, with b freely generating. Starting
on the double peripheral orbit, m0^2 lifts to a d^-1 b=b, x^2 to a=b^2,
and ell0=x^2 m0^-6 to b^-1. Thus the primitive boundary kernel is U+V.
The filled companion really is a solid torus by its disk/one-cone Seifert
description, so this kernel is its meridian, not only a homological candidate.
Reversing its orientation changes both coefficients together and does not
change the distance. The preferred-longitude sign is essential.

On each common torus, the target covering lattice is exactly <2m0,ell0>.
The primitive cable fibre is 8U+3V, whose determinant with U+V is 5.
Boundary conjugation and deck relabelling cannot change the kernel in that
fixed target lattice. Thus both actual solid-torus fillings extend the cable
fibration with multiplicity five. Together they give a closed orientable
Seifert manifold over S2 with orders 3,4,5,5. The entire argument concerns
the source's actual simultaneous gluing, and never infers it from companion
existence alone.

In its abelian presentation over F5, either order-five relation kills h,
the order-three and order-four relations kill their sections, and the
global section relation leaves exactly one free difference between the
two order-five sections. Therefore dim H1(-;F5)=1 for every Euler twist
and every admissible cone residue. It cannot be S3. The plane-specific
input is precisely the supplied source sphere; no dimension-free
normalization argument or claim against the three-dimensional control occurs.

## Counterattachment and independent checks

A concrete attempted evasion is to replace each companion meridian by
3U+V. It is primitive and has distance |8-9|=1 from the cable fibre,
so unrestricted solid-torus attachments could avoid the repeated order-five
obstruction. But 3U+V maps to b^2 in the actual restored companion group:
it is the companion regular fibre, not a disk boundary. Such an attachment
changes the marked cover and is inadmissible. The sign-flipped U-V likewise
maps to b^2 rather than zero. This identifies exactly the extra information
used beyond the previous hostile control.

`independent.py` enumerates all degree-three transitive trefoil actions
with the peripheral (2,1) profile, and checks the boundary cocycles directly
on their six oriented graph edges without the author's tree contraction or
Seifert-order computation. All six labelled actions give V=-U, H=2U and
nonzero U. The hand nonabelian calculation above supplies integral
primitivity. It separately checks all 480 normalized residue/Euler choices
modulo five by row reduction; every presentation has rank four on five
generators. Its concrete distance-one counterfeit fails the companion kernel.

The author oracle was replayed from a copy in this review directory, so
frozen author files were not overwritten. All eight normalized full-cover
attachments give H1=Z/35; exponent-nine cap mutation gives Z/45, exponent
eleven is not closed, and the degree-one meridian filling has trivial H1.
I checked the presentation normalization: d=5m0+ell0, h=16m0+3ell0
invert to m0=h d^-3 and ell0=d^16 h^-5; h0=h d^-2. The cable homology
relations imply 3(d+m1)=h, agreeing with c^3h=1 and m1=(cd)^-1.
Finally lambda=m1^12 h^-1 is precisely -ell1-36m1. Thus this stronger
finite calibration uses the intended markings. It is unnecessary for the
all-attachment mod-five proof and is not used to universalize a search.

CONDITIONAL SUFFIX THAT SURVIVES: all marked component covers exist; their
simultaneous specified filling has nontrivial mod-five homology.

UNNECESSARY DEPENDENCIES: the integral Z/35 computation and exact Seifert
Euler invariant are unnecessary for exclusion. No new literature theorem,
formalization, or finite-degree extrapolation is needed.

NON-CLAIMS: no exclusion of other j,e, no full (6,9) theorem, no unrestricted
JC2 resolution, and no independent reaudit of unchanged upstream geometry.

REOPENING CONDITION: a changed actual-source adapter, cap marking,
longitude convention, or companion boundary map requires a new review.
