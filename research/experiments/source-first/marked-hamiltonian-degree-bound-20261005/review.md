# Independent audit of the marked Hamiltonian degree bound

VERDICT: PASS

REVIEWED SCOPE: The general marked-divisor inequality, its conditional
actual-Keller corollary, and the complete finite free normalization and marked
ramification calculation for every integer a >= 2. The all-order sharpness
claim is included. This is an independent correctness audit, not promotion of
shared theorem status.

FIRST BAD BRIDGE: none within the claimed scope. The unresolved implication
is still that simultaneous polynomial Keller data should exclude an actual
missing prime compatible with the displayed inequality. The packet does not
assert that implication.

## Frozen inputs and reconstruction order

The audited base is `7c76643bcb148429e947f08e734544de4d11a15a`.
The new-file patch digest is
`2323697e73cad7b6f456c0dc60a5e2eb1fa869776de6a31e129a9c095a945901`;
the `freeze.json` digest is
`9f8fad75ab2449476c0d334c09f922f1c810e8a8462b5430e9ec44e2210160ff`.
I independently reproduced the prescribed concatenated `git diff --no-index
--binary /dev/null PATH` digest. All three candidate-file hashes match.
All five cited source hashes match bytes retrieved with `git show BASE:PATH`,
and those source bytes also match the working tree. HEAD was the stated base.

I read the statement, mathematical contract, target and cited source evidence,
then reconstructed the proofs before reading `verify.py`. Prior packets were
used to check source conventions and nearest failures; their review status was
not imported as a theorem premise. I inspected and replayed the checker only
after reconstructing the argument.

## The first derivative proves the bound

At the generic point of E, use a coefficient field l for its completed DVR
l[[u]], with a separating residue parameter z. Characteristic zero makes
l/C(z) finite separable and extends partial_z to l. A nonconstant element of
l has nonzero partial_z derivative: the constants of this one-dimensional
function field derivation are C. Equivalently, choose the residue of G itself
as the separating parameter. Thus G_z is a unit, while G_u has order at
least zero. This requires only nonconstant residue, not that G is a target
coordinate or has a polynomial mate.

The contraction identity gives

    H_G = u^(-k) sigma^(-1)(G_z partial_u-G_u partial_z).

For an original coordinate f with order -M, write its leading term as
b(z)u^(-M), with b nonzero. Its normal derivative has order -M-1 and leading
coefficient -M b; its tangential derivative has order at least -M. Therefore
the two contributions to H_G(f) have respective orders -M-k-1 and at least
-M-k. The leading normal contribution cannot cancel. In particular H_G(f)
is nonzero and has order exactly -M-k-1, for any integer k.

Every source monomial of degree j has order at least -Mj. Summing monomials
can increase the order, so v(h) >= -M deg(h) for every nonzero polynomial h.
Since deg(H_G(f)) <= d-1, comparison yields

    -M-k-1 >= -M(d-1), hence k+1 <= M(d-2).

The degree and coordinate conventions are essential and are preserved.
Nonconstant residue excludes d=0. If k >= 0, d=1 and d=2 are impossible
already by this first inequality. There is no implicit degree cutoff.

For any negative-order function with order m, the same normal-leading-term
argument gives order m-k-1 after applying H_G. When k >= 0 all subsequent
orders stay negative, proving the stated all-n formula by induction. For
d >= 2 the degree estimate deg(H_G(h)) <= deg(h)+d-2 gives the stated degree
growth. The degree-one vector field has zero second iterate on a coordinate,
consistent with the fact that no instance with k >= 0 and d=1 exists.
No all-order assertion for unrestricted negative k is needed.

## Actual Keller adapter and its limit

For an actual missing height-one prime of the full Keller normalizer, at
least one original coordinate has a pole. If both were regular in its DVR,
the rational inverse inclusion into the source plane would extend over that
DVR, placing the prime in the source open, a contradiction. Thus M > 0.

At a generic target curve point, a transverse equation has pullback
u^e times a unit. A separating tangential parameter has a unit tangential
derivative. The determinant order is e-1: its transverse derivative has
leading coefficient e times a unit, and the competing term has order at
least e. This uses the actual finite map and separability. With the SAME
constant nonzero source Jacobian, dP wedge dQ = kappa dx wedge dy, so k=e-1.
At least one of P,Q has nonconstant residue because the prime maps finitely
and dominantly to a target curve. Application of the proved inequality gives

    e <= M(deg G-2)

for each polynomial output or constant target linear combination whose
residue varies, using its actual ordinary source degree. Both varying
outputs can be used separately, but this supplies no extra joint relation.
The inequality permits e=1 as well as e>1; M is not bounded here. Neither
commutation nor preservation of the polynomial source forces preservation
of the normalization.

## Full normalization and free algebra

The homogeneous equation has precisely the two claimed whole plane charts:
on V != 0, p is eliminated; on X != 0, q is eliminated. Their nonempty
overlap has x=1/u and q=u^(2a)p-u^a. They give an irreducible smooth surface
with function field C(x,y). No projective fibre is the entire P^1, since
the middle coefficient is 1. Properness and finite fibres therefore give
a finite morphism. The polynomial q x^(2a)+x^a-p is irreducible: it defines
a prime ideal in C[p,q,x] because eliminating p leaves C[q,x], and it is
primitive in x over C[p,q]. Gauss's lemma then applies over C(p,q).
The field degree is exactly 2a, not the ordinary degree 2a+1 of p.

The displayed multiplication table follows for all a from

    q x^a = r-1,       r x^a = p,       r^2 = r+pq.

For each product split the index sum below or above a; the remaining index
stays in the displayed range. The field-basis determinant has absolute sign
q^(2a-1), so the 2a spanning elements are independent over C[p,q]. Thus B
is a finite free algebra of rank 2a, and its fraction field is L.

On D(r), r_1/r=x. On D(r-1), z_(a-1)/(r-1)=u. Conversely, on that second
open all displayed generators become polynomials in u,p, since

    r=u^a p, z_i=u^(a-i)(u^a p-1), r_i=u^(a-i)p.

These recover exactly the two claimed localized polynomial rings. The two
opens cover because r-(r-1)=1. They prove B is normal, without assuming it.
Any element integral over C[p,q] is also integral over B and hence belongs
to B. This independently identifies B as the FULL integral closure and its
two opens as the entire smooth host. No exceptional fibre or point is lost.

## Complete markings, canonical balance and sharpness

The source is exactly the V != 0 chart; its entire complement is the single
line M={u=0}. Write T for the closure of the retained source curve {r=0},
and L_y for the retained line {y=0}. Direct identities give

    div(p)=a L0+T, div(q)=L_y+a M,
    4pq+1=(2r-1)^2.

The complete generic fibre markings at the relevant target curves are:

| Prime | Target image | e | residue degree f | Mark |
| --- | --- | ---: | ---: | --- |
| L0={x=0} | p=0 | a | 1 | retained, ramified |
| T | p=0 | 1 | a | retained |
| L_y | q=0 | 1 | a | retained |
| M | q=0 | a | 1 | missing, ramified |
| C={2r-1=0} | 4pq+1=0 | 2 | a | retained, ramified |

Each target row group sums e f to 2a. Over q=0 there is one retained prime
with residue degree a; after geometric generic base change, or at a general
closed complex point, it gives the a distinct retained points stated in the
packet. C has parameter x != 0 and p=x^a/2, giving f=a. Factorization of
the Jacobian in both whole charts shows there are no additional ramification
divisors and no additional missing primes.

At M the source volume has order k=2a-2, while the source Jacobian has
order 1-a. The actual determinant order is therefore a-1 and e_M=a.
This proves the exact adjustment e_M=k+1+v_M(J); identifying k+1 with the
index on this non-Keller map would be invalid. The asserted ramification
divisor and class balance follow from

    div(x)=L0-M, div(2r-1)=C, div(dx wedge dy)=(2a-2)M.

The original primitive extends polynomially for a >= 2. H_p acts on C[x]
as x^(2a) partial_x. Its stated iterate formula follows immediately by
induction, with nonzero integer coefficients. Since deg(p)=2a+1 and M=1,
the general bound and every degree/pole-growth estimate attain equality.
This proves sharpness of the GENERAL inequality, not optimality under the
additional Keller hypotheses.

## Executable evidence and limitations

Before reading the checker, I independently constructed multiplication by x
in the field basis and computed the trace Gram determinant of the proposed
B basis for a=2,3,4. The result was

    (-1)^(a+1) a^(2a) p^(a-1) q^(a-1) (1+4pq)^a.

An independent polynomial discriminant/resultant calculation agreed. Its
three factors agree with all marked branch curves and ramification totals.
This focused local calculation completed in under one second. I also checked
degree edge controls x=1/u,y=z,G=y (d=1,k=-2) and x=1/u,y=uz,G=xy
(d=2,k=-1); both achieve equality. They confirm why the k >= 0 hypothesis
must accompany the low-degree impossibility statement.

The supplied checker replay completed in under one second, with 656 checks.
I intercepted its report write in memory, so no frozen candidate file was
changed. The generated report was byte-identical to `verification.json`.
Generic-field reduction and coefficient reconstruction give a behavioral
oracle for finite-range algebra closure, independently of the printed product
table. Direct chart differentiation tests Jacobians and the chain rule.
The positive shear controls check all four polynomial inverse identities.
The mutations distinguish the asserted bound from the proposed stronger one.

The checker covers a=2,...,6 and n=0,...,6. It does not establish universal
quantifiers, irreducibility, properness, normalization, or residue degrees by
itself. Some reconstruction equalities are internal consistency checks; the
source-chart recovery equality is automatic after cancellation. The hand
arguments above supply those missing obligations and the complete markings.
The final paragraph's description of what the checker tests should be read
at this finite supporting scope, not as a separate proof of all markings.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: If an actual Keller missing prime exists,
the stated degree inequality and all-order pole growth hold at it. The
explicit non-Keller family supplies the full finite host and sharpness of the
general bound, with its retained ramification visible.

UNNECESSARY DEPENDENCIES: The general bound needs neither a mate, commuting
derivations, finite normalization, exactness of the volume nor all-order
iteration. The normalizer has two independent complete proofs; the localized
free-algebra proof can stand without the proper/quasi-finite argument.

NON-CLAIMS: No JC2 proof or counterexample; no missing-prime exclusion under
the full Keller hypotheses; no e=1 consequence; no extension of the lifted
derivations to A; no claim that the general sharp host is a Keller source.

REOPENING CONDITION: A new restriction using BOTH polynomial outputs and
the SAME constant source Jacobian that rules out missing primes still
compatible with e <= M(deg G-2). Repeating these derivatives or replacing
the source Jacobian by the host's exact volume does not provide that input.
