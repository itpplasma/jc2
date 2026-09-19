# R30 fiber/δ repair 165 — an explicit ramified conversion

20 September 2026. **SCOPED AUTHOR RESULT / FRESH REVIEW REQUIRED.** This
note supplies one bounded non-Morse conversion for the open
`R30_FIBER_LABELED_POLAR_DELTA_PROGRAMME`. It does not promote a general
ramified δ formula, a native-source theorem, or JC2.

## Frozen inputs and exact control

The work was performed at main commit
`4616b2bd0ed5840670e9a8a2b3bb51aa6cc52166`. The reviewed valuation lemma is
`R30_FIBER_LABELED_VALUATION_LEMMA`; its independent review is note 45 and
explicitly leaves the ramified/non-Morse conversion open. The existing q=3
fiber controls were replayed without modification:

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_same_critical_value_delta.py
PASS R30 q3 [2,2,1,1] K0=K1 same-fiber delta closure

python3 research/r30-general-polar-rules/check_q3_two-one-one-one-one_fiber_delta.py
PASS R30 q3 [2,1,1,1,1] position-honest fiber/delta filter
```

The new exact replay is
`check_euler_binomial_nonmorse_delta.py`. It checks the valuation identity,
the normalized polar branch, the reduced two-branch factorization, the
normalization δ calculation, and an independent Milnor-quotient dimension
calculation for several coprime pairs.

## The explicit family

Let (m,qge 2) be coprime integers, let (Mge1) satisfy

\[
Mm>q(m+1),
\]

and define

\[
\Psi_{m,q}(s,v)=\frac{v^{m+1}}{m+1}-s^qv,
\qquad F=\Psi_v=v^m-s^q,
\qquad G=M\Psi-s\Psi_s.
\]

Use (c=0), so (f_0=\Psi). Since (gcd(m,q)=1), the polar curve has
one normalized branch

\[
\gamma:\quad s=\tau^m,
\quad v=\tau^q,
\quad n_\gamma=m,
\quad e_\gamma=1.
\]

Along this branch,

\[
\phi(\tau)=\Psi(\tau^m,\tau^q)
 =-\frac{m}{m+1}\tau^{q(m+1)}.
\]

Consequently the reviewed Euler identity gives

\[
G|_\gamma
 =\left(M-\frac{q(m+1)}m\right)
   \left(-\frac{m}{m+1}\right)\tau^{q(m+1)}.
\]

The coefficient is nonzero by the strict inequality on (M). Therefore the
valuation lemma applies in its (N<Mn) case with

\[
N=\operatorname{ord}_\tau(G|_\gamma)=q(m+1),
\qquad K_\gamma=0,
\qquad \operatorname{ord}_\gamma(f_0)=N.
\]

This is a genuinely ramified branch whenever (m>1); it is not covered by
the transverse-Morse specialization (n=e=1).

## Corrected local δ conversion for this family

The fiber germ factors as

\[
f_0(s,v)=v\left(\frac{v^m}{m+1}-s^q\right).
\]

The second factor is an irreducible reduced plane branch because
(gcd(m,q)=1). Its normalization is ((s,v)=(t^m,(m+1)^{1/m}t^q)), so

\[
\delta\!\left(\frac{v^m}{m+1}-s^q\right)
 =\frac{(m-1)(q-1)}2.
\]

Its intersection multiplicity with the line (v=0) is (q). The standard
union formula therefore gives

\[
\delta_0(f_0)
 =\frac{(m-1)(q-1)}2+q
 =\frac{mq-m+q+1}{2}
 =\boxed{\frac{N-n_\gamma+1}{2}}.
\]

Thus this family supplies a corrected, explicit ramified conversion:

\[
\boxed{
  \delta_0(f_0)=\frac{\operatorname{ord}_\gamma(G)-n_\gamma+1}{2}
}
\]

under the displayed binomial-Euler hypotheses. It explains the reviewed
counterexample (m=3,q=2,M=4): (N=8), (n=3), and (delta=3), whereas
(lfloor N/2\rfloor=4).

The correction is structural. The polar branch sees the binomial component,
while the fiber also contains the smooth component (v=0); its intersection
with the binomial branch contributes the extra term in the union formula.
No assertion is made that (N) and (n) alone determine δ for an arbitrary
ramified polar branch.

## Relation to the actual q=3 controls

The q=3 controls remain in the transverse-Morse regime at the marked
double-root graphs: (n=e=1), so their use of

\[
\delta=\lfloor I/2\rfloor
\]

is unchanged. The replayed outputs are the fixed packet-13 statements

```text
same critical value: genus 15, corner delta 6, away capacity 10,
minimum marked delta sum 11;
[2,1,1,1,1]: fixed contact 24, marked delta 12 > away capacity 10.
```

The new family does not alter those closures and does not provide the
missing source-to-packet bridge.

## Exact status and first remaining bridge

**Bounded result:** the displayed coprime binomial-Euler family has a proved
non-Morse conversion with an exact replay, and it recovers the previously
known (v^4/4-s^2v) warning as its first member.

**First unsupported bridge:** no theorem has been supplied that reduces an
arbitrary normalized branch of (F=\Psi_v=0) to this binomial family, or to
any single-edge Newton-nondegenerate family with a computable δ formula.
In particular, multiple polar branches, polar multiplicity (e>1), several
Newton edges, collisions, and nonreduced fiber factors remain outside the
conversion. The open programme therefore still needs branchwise
factorization/Newton data from the actual native source before this local
formula can be charged to a global fiber budget.

The note must be reviewed independently before promotion. It is a scoped
local result only; it does not close `R30_FIBER_LABELED_POLAR_DELTA_PROGRAMME`.
