# Fresh Luna review: all-singular multiprime R5, H >= 3

23 September 2026. Independent review of the frozen author packet. No
authority edits.

## Freeze

Reviewed the candidate at base commit
`dd72e915459052f021e4f7738f6942365895a3bc`.

- Candidate proof SHA256:
  `20bfde9344f276cba11daaac02a3f43d2e0d6f7d03927534cceaba39ce0ac3ca`.
- Frozen candidate patch SHA256:
  `02d9e5cb0e69ac9c567c3ac9a147e6bc730d6f2ada7cf0c39cf7f1b63450813b`.
- Every dependency digest in `freeze.json` matches the checkout, including
  Theorem R and its Opus review, the reviewed arbitrary-H smooth-cap proof,
  the reviewed two-singular-prime proof, BB1 Lemma S and its review, and the
  pinned Ozsvath--Szabo and Bogomolov--de Oliveira PDFs.
- The base commit is available locally. The checkout HEAD has since advanced;
  this review is of the recorded frozen packet and its recorded dependencies.
- No computation is claimed or needed.

## Verdict

**VERDICT: PASS. First bad bridge: none found within the stated scope.**

**REVIEWED SCOPE:** The packet excludes an actual plane Keller source whose
complete nonproper curve is irreducible, has a non-special marked coprime
`T(r,s)` end with `2 <= r < s`, and has `H >= 3` missing primes, all singular
on the normalizer. The reviewed quotient-chart contract gives one cyclic
quotient point on each singular prime; there is no bound on `H`, the quotient
orders, or the degree. This proves no unrestricted JC2 conclusion. Special
ends, reducible nonproper curves, and the remaining R5 sectors are outside
scope.

## Reconstruction of the source adapter

Theorem R is applicable to this actual finite normalizer and supplies
residue degree one and trivial monodromy for the same marked outer regular
fibre `h` at every missing-prime corner. The corner calculation and the
reviewed Lemma S quotient cap give, for every index,

```text
beta_i = a_i*m_i - g_i*h,       a_i*e_i = g_i*(r+s)-1,
```

with positive integral `a_i`, `g_i >= 2`, and `e_i | k_i`. These are local
identities on disjoint closures; no smooth-prime adjunction statement is
used. The arbitrary-H simultaneous collar construction therefore carries
all quotient caps to one decomposition of the original source sphere,
`S3 = V0 union (union_i P_i)`, with retained fillings kept in `V0`.
Filling all normal meridians gives the actual outer normalizer boundary
`V0(m_1,...,m_H)`. Each operation is supported at its own torus, so the
finite-family argument from the reviewed arbitrary-H adapter extends here
without requiring a smooth missing prime.

## All-H equations and positive class

Let `A_l` be the genuine cone orders of `V0`, `D=product A_l`, and
`Pi=D*product_i a_i`. Since filling the `beta_i` slopes gives the original
Seifert `S3`, the total number of genuine cone points is at most two and
`Pi*abs(E)=1`. The actual marked-end orbifold equation and the local cap
identity give

```text
L*E = 2-H-t + sum_l(1/A_l) - sum_i(1/a_i) < 0,
E = -1/Pi,       L = r+s.
```

The singular indices cancel from this equation exactly; the surviving
`H-2` term is correct for arbitrary `H` and is not imported from the
two-prime case. Fibre-degree-one transfer on the same complete marked
exterior gives `h=-Pi*sum_i(beta_i/a_i)`. In the actual link exterior in
`S3`, the `beta_i` are a meridian basis. Comparing longitude coefficients
then gives

```text
lk(K_i,K_j) = -Pi/(a_i*a_j),
Q = diag(g_i/a_i) - Pi*v*v^T,       v_i=g_i/a_i.
```

This is the intersection matrix of the actual cable handles, including
each winding `g_i`; it is not the form of an abstract lattice or of a
proper subtrace. For any two distinct indices the integral compact class
`Z_ij = g_j*a_i*Sigma_i - g_i*a_j*Sigma_j` lies in the kernel of `v^T`, so

```text
Z_ij^2 = g_i*g_j^2*a_i + g_j*g_i^2*a_j > 0.
```

The cycles are in the same resolved normalizer core and avoid its disjoint
quotient-resolution chains. A null absolute class has zero self-intersection,
so this calculation proves `b2+ >= 1` for the whole core without assuming
that all trace homology injects.

## Whole boundary and Stein filling

Every normal filling in `V0(m_1,...,m_H)` adds a regular fibre, leaving at
most the original two genuine cone points. The fibre Euler number is the
actual pullback `E_Y=mu/(r*s) != 0`; consequently the boundary is a rational
homology sphere and the two-disk Seifert splitting identifies it as a lens
space (including `S3`), not `S1 x S2`.

For the deformation step, the larger resolved normalizer core is a smooth
relatively compact strictly pseudoconvex surface. Any compact analytic
curve maps to a point in affine `Y`; it is therefore among the exceptional
cyclic quotient chains. Minimal cyclic quotient resolutions have only
components of square at most `-2`, so the entire larger surface is minimal
in the sense needed by Bogomolov--de Oliveira. Their Theorem (2') applies to
the full finite exceptional set; the proof explicitly reduces the general
disconnected case to the one-component case and deforms until no exceptional
curve remains. Proposition (2) gives the differentiably trivial family.
The packet retains a collar around the inner normalizer core, whose strict
pseudoconvexity persists for a sufficiently small deformation. Thus the
transported *whole inner core* is a relatively compact Stein domain with
the stated lens boundary and with the positive class preserved. This is a
same-boundary filling argument; it does not treat the embedded handle trace
alone as a filling.

Ozsvath--Szabo Theorem 1.4 applies to any symplectic filling of an L-space
and says `b2+=0`. Lens spaces in either orientation are L-spaces. The
complex-tangency boundary of the Stein domain is a strong symplectic
filling, so the positive class contradicts that theorem. The primary
statement imposes no standard-contact-structure hypothesis.

## Evidence boundaries

No finite calculation supports the result. The proof depends on the
reviewed actual-source contract: Theorem R, the per-prime quotient-cap
identity, the simultaneous arbitrary-H collar/source construction, and
the transfer equation on the complete marked exterior. If an adapter is
withheld, the all-H cable matrix and L-space contradiction remain a
conditional obstruction for any source satisfying those equations.

**CONDITIONAL SUFFIX THAT SURVIVES:** The signed Euler/transfer equations,
the actual cable intersection form, and the whole-boundary filling
contradiction apply whenever the displayed simultaneous source
decomposition and its marked meridian slopes hold on one original `S3`.

**UNNECESSARY DEPENDENCIES:** The final obstruction does not use the actual
Keller Chern divisor pairings or any smooth-cap inequality. Retaining them
in the source adapter does not strengthen the claim.

**NON-CLAIMS:** No conclusion is drawn for special or reducible ends,
remaining R5 cases, R6/R7/R8c, or unrestricted JC2.

**REOPENING CONDITION:** Reopen if a frozen dependency changes, if the
simultaneous disjoint corner construction or complete-exterior transfer
fails for all-singular `H >= 3`, if `Pi*|E|=1` is not the Euler order of
the actual source `S3`, or if the larger resolved normalizer core does not
deform with a collar carrying the whole inner boundary.
