# Weighted completion pilot: the first bridge splits for a finite fold

24 September 2026. Bounded falsification/repair pilot; no authoritative
status or graph change. The tested proposal is:

    Normalize T=P(1,d,e) in C(x,y), for a finite polynomial map
    F=(P,Q) of degree pair (d,e). The preimage of L_infty is one
    irreducible D_infty, pi^*L_infty=k D_infty, where k is the order
    of meridian monodromy, and D_infty^2=mu/(k^2 d e).

Here L_infty={z=0} in T, with weights (1,d,e), and mu is the field
degree. The first precise implication to test is the single-component
assertion. It is false for finite polynomial maps, even for a simple
fold.

## 1. Exact divisor bookkeeping

At the generic point of L_infty, let the extensions of its DVR be
the primes D_i, with ramification e_i and residue degree f_i. Then

    pi^*L_infty = sum_i e_i D_i,
    mu = sum_i e_i f_i,
    ord(monodromy around L_infty) = lcm_i(e_i).

The weighted intersection identity is always only

    (sum_i e_i D_i)^2 = mu/(d e),

because L_infty^2=1/(de) on P(1,d,e). Replacing the sum by kD_infty
requires the extra hypothesis that there is exactly one prime over the
generic infinity valuation. The order of the meridian does not supply
that hypothesis: it forgets the number of cycles and all residue degrees.

## 2. Automorphism calibration (the bridge passes)

Take

    A(x,y)=(P,Q)=(x,y+x^2),  mu=1,  (d,e)=(1,2),  J_A=1.

On the p!=0 target chart put s=z/p and u=q/p^2. Then

    s=P^{-1},   u=Q/P^2=1+y/x^2.

The field extension is trivial, so the normalization is T itself. The
generic divisor s=0 is one prime, e_1=f_1=k=1, and

    pi^*L_infty=D_infty,   D_infty^2=L_infty^2=1/2
                       =mu/(k^2 d e).

The affine complement T minus L_infty is A^2 and has trivial pi_1;
any tube-to-that-complement map is therefore onto, but this says nothing
about the missing divisor in a nontrivial cover.

## 3. Named fold calibration (the bridge also passes here)

For the repository fold control

    W(z,w)=(P,Q)=(z^3+wz,w),  mu=3,  (d,e)=(3,1),
    J_W=3z^2+w.

On the q!=0 chart set s=z_target/q, u=p/q^3, r=z/w. The exact equation is

    u=r^3+s r.

At s=0 the polynomial r^3-u is irreducible over C(u): u is not a cube
in C(u). Hence there is one prime over the generic infinity valuation,
with e_1=1 and f_1=3. The meridian is unramified, k=1, and

    pi^*L_infty=D_infty,   D_infty^2=3/(1^2*3*1)=1.

This is only a calibration. Finiteness and a fold do not prove the same
one-prime conclusion in general.

## 4. Decisive finite-fold counterexample

Take the polynomial fold

    F(x,y)=(P,Q)=(x, y^2+x^2 y).

It is finite of degree mu=2 because y satisfies the monic equation

    Y^2+P^2Y-Q=0

over C[P,Q]. Its Jacobian is J_F=2y+x^2, and the ramification is a
simple fold after the exact coordinate change u=y+x^2/2:

    Q=u^2-x^4/4.

Its target degree pair is (d,e)=(1,3). On the p!=0 chart of
P(1,1,3), put

    s=z_target/p=1/x,   u= q/p^3=Q/P^3,   r=y/x.

Then in the function field

    u=r+s r^2,                    (4.1)
    s r^2+r-u=0.                  (4.2)

The two places over s=0 are visible without approximation:

* Place D_1: r is regular and r mod s=u. The equation has
  partial derivative 2sr+1=1 at s=0, so s is a uniformizer. Here
  ord_D1(x)=-1 and ord_D1(y)=-1.

* Put v=sr=y/x^2. Then the integral equation is

      v^2+v-us=0.                 (4.3)

  The branch v=0 is D_1; the other branch v=-1 at s=0 is a distinct
  prime D_2. Since 2v+1=-1 at (s,v)=(0,-1), s is again a uniformizer.
  Here ord_D2(x)=-1 and ord_D2(y)=-2.

Both residue fields are C(u), so e_1=e_2=f_1=f_2=1. The two local
branches are analytic and single-valued around s=0; the meridian
permutation is the identity on the two sheets and therefore k=1. Thus

    pi^*L_infty=D_1+D_2,

not kD_infty for any irreducible D_infty. The valid numerical identity
is

    (D_1+D_2)^2=mu/(de)=2/3,

with cross/intersection data between the two components retained. There
is no single D_infty self-intersection from which to read the proposed
cap framing. This is an exact characteristic-zero counterexample to the
finite-map version of the earliest bridge.

## 5. Source/control audit and repair

The actual-plane Keller material is weaker and more careful. The resolved
source result in `docs/normalization-boundary-budget.md`, section 2, proves
that the full infinity support is connected in the point-blowup model; it
does not prove that it is irreducible. The fold above shows why finite
normalization alone cannot upgrade connectedness to one prime.

The relevant controls impose further limits on a framing argument:

- C/58 (`research/frontier-global-20260920/C/58-luna-review-seifert-source.md`)
  rejects “one place at infinity => smooth disc” and the resulting target
  zero-framing assertion. A normalization A1 can still have finite nodes,
  and a singular image has no automatic solid-torus zero framing.
- C/65-C/75 repair a slope-independent genus/one-place obstruction using
  actual normal-circle/plumbing pieces and connected exterior hypotheses.
  Their accepted scope explicitly does not identify missing fillings with
  target zero-framed longitudes or compute the missing slope from the
  weighted target intersection alone.
- C/70-C/77 prove peripheral surjectivity only for the scoped squarefree
  graph-dual family, and retain a separate root-map injectivity gap. It is
  not a theorem for an arbitrary finite polynomial map.
- `bb1-r8c-graph-manifold-covers/proof.md` gives an exact degree-48 cover
  whose filled total space is S3 but whose Seifert fibre degree is o=2.
  Thus S3, finite-cover data, and T1-T3 do not force meridian/fibre order
  one or an exact source framing.

A valid repair must add, as an independent source hypothesis, one prime
over the generic L_infty valuation (or a proof of that fact for the actual
Keller carrier). It must then compute each missing cap on a source-labelled
SNC resolution, including singular/plumbing pieces and the integer slope
term; the identity D^2=mu/(k^2de) alone supplies only a total intersection.
No Keller conclusion follows from this finite-map pilot, and no T1-T3
inference is used.

**Verdict:** `REFUTED` for the stated finite-map implication; `OPEN` for
the stronger actual-Keller one-prime hypothesis. First bad bridge:

    finite polynomial map + weighted target
        => one irreducible preimage of L_infty.

