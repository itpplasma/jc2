# Primary import and proposed canonical bibliography entry

21 September 2026. Coordinator proposal; shared bibliography not edited.
This import is used only in growing-loss-control.md, not in Theorems CP/BT.

F. Pakovich and A. K. Zvonkin, Minimum Degree of the Difference of Two
Polynomials over Q, and Weighted Plane Trees. arXiv:1306.4141v1.
Version history: submitted 18 June 2013. The PDF itself prints 21 June 2018;
that printed date is not being substituted for the arXiv version identifier.
Primary URL: https://arxiv.org/pdf/1306.4141v1

Read at theorem level: Proposition 2.11 (Riemann existence for bicolored
plane maps), Proposition 2.12 (hook-pole passport/difference-degree
correspondence), Example 2.13, Theorem 2.24 and Theorems 3.1/3.3 with the
forest-stitching proof. Printed pp.7,10--12; PDF zero-based pages 6,9--11
were visually inspected with screenshots. The relevant definitions and
polynomial factorization assumptions on printed pp.2--4 were read too.

Exact imported content: partitions alpha,beta of n with gcd of all entries
d and lengths p,q admit the sharp coprime polynomial difference degree
n+1-(p+q) when p+q<=n/d+1. Roots within and between the two polynomials are
distinct before applying the specified powers. Equivalently, the indicated
connected spherical ribbon map realizes the polynomial data by Prop.2.11.

Instance: alpha=(b repeated 2k times), beta=(2 repeated bk times), b=3 or7,
k>=1. Then d=1, n=2bk, p+q=(b+2)k<=n+1. Therefore monic squarefree coprime
p(z),q(z), of degrees 2k,bk, exist with deg(p^b-q^2)=k(b-2)+1.
The note also constructs the explicit plane graph for every k, to make
its source-to-polynomial adapter auditable. Rational coefficients for
all k are NOT asserted or needed; coefficients over C suffice.

Attribution: the existence/bound is classical Davenport--Stothers--Zannier
work, re-proved by the checked primary paper. Zannier's original 1995
paper was located, but its publisher PDF and EuDML access returned 403 in
this session; no direct reading of that original is claimed. Do not claim
the present finite-germ control proves a new DZ existence theorem.

Does NOT give: a polynomial Keller map, a complete nonproper divisor with
specified global degrees, actual source meridians/collars, or an Euler/T123
passing source. The local finite-map homogenization and higher-tail lift
are proved separately in growing-loss-control.md and await fresh review.

Suggested literature-statements entry ID: PZ13-DZ-ODD-SQUARE-EXISTENCE.
Class: CLASSICAL-IMPORTED / primary checked; new application AUTHOR-PROOF.
The exact raw version URL, theorem hypotheses and this restricted adapter
must accompany any coordinator import into the canonical registry.
