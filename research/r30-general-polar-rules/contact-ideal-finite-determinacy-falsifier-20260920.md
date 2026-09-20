# R30 contact ideal: exact post-resonance falsifier and surviving local theorem

20 September 2026. **DISCOVERY / FALSIFICATION-SCOPED.** This packet does
not promote R30_CONTACT_IDEAL_FINITE_DETERMINACY, does not edit the proof
graph, and makes no Keller or JC2 claim. It isolates the exact implication
which is justified by the newest-band calculation and the first implication
which is not.

## Frozen context and controls

The review was run at base 50cd171e07a0998f36b6d0c71d1b97f9ccca5188.
The relevant reviewed inputs are R30 notes 00, 10, 13, and 14, the
branchwise pivot note 165, and the R29 triple-root/fourfold controls. The
exact controls replayed were:

    PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/165-contact-pivot/check_branchwise_nonresonant_band_pivot.py
    PASS branchwise nonresonant Euler-band pivot
    cases=450 resonant=15 root_jet=15

    PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_contact_staircase_hermite.py
    PASS R30 smooth contact staircase/Hermite compatibility checkpoint

    PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_three_root_confluent_hermite.py
    PASS R30 confluent-Hermite left-nullspace and three-root leakage

    PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_q3_two-two-two_next_contacts.py
    PASS R30 q3 [2,2,2] next-contact filter

    PYTHONDONTWRITEBYTECODE=1 python3 research/r29-local-repeated-root-polar/check_triple_root_newton_reduction.py
    PASS triple-root Newton reduction

    PYTHONDONTWRITEBYTECODE=1 python3 research/r29-local-repeated-root-polar/check_triple_root_generic_contact_compression.py
    PASS triple-root generic contact compression

    PYTHONDONTWRITEBYTECODE=1 python3 research/r29-local-repeated-root-polar/check_uniform_fourfold_exclusion.py
    PASS uniform multiplicity-four exclusion

These are fixed-system controls. In particular, the [2,2,2] control stops
before g5, and the triple/fourfold controls use Newton charts rather than a
uniform ordinary Hensel argument.

## Surviving local theorem

Let K have characteristic zero and

    Psi(s,v)=A(v)+sum_{j>=1} s^j C_j(v)
    F=Psi_v,  G=M*Psi-s*Psi_s.

If A'(alpha)=0 and A''(alpha)\ne0, the formal critical graph
v=v(s) through alpha is unique. Put

    phi(s)=Psi(s,v(s)),  g(s)=G(s,v(s)).

Then the Euler identity is exact:

    g_n=(M-n)*phi_n.

After adjoining a first-order band epsilon*s^n*R(v), its first variation
has

    delta(phi_n)=R(alpha),
    delta(g_n)=(M-n)*R(alpha),
    delta(g_k)=0 for k<n.

Thus the newest-band map is triangular on nonresonant rows after localizing
at M-n and the relevant root/Hermite pivot factors. At n=M the diagonal is
zero; this is a genuine Euler rank drop. For a normalized ramified branch
s=tau^q, the corresponding statement is

    delta(g)=(M-n)*R(alpha)*tau^(q*n)+O(tau^(q*n+1)),

provided a first-order branch lift exists. This is the precise surviving
theorem. It is not a contact-capacity or saturation theorem.

## Exact smooth post-resonance falsifier

Take M=4, A(v)=v^2, and the legal finite support

    Psi(s,v)=v^2+s^4*(1+c*v).

Then

    F=2*v+c*s^4,
    G=4*v^2.

The unique critical graph is v(s)=-c*s^4/2, and therefore

    G(s,v(s))=c^2*s^8.

Consequently E_1=...=E_7=0 identically, including the Euler row E_4,
while E_8=c^2. For c=1, the exact Groebner basis of the polar ideal is

    (F,G)=(2*v+s^4, s^8),

and its polynomial gcd is one. Hence there is no common polar component even
though all nonresonant equations through the resonance, and three further
post-resonant rows, vanish. In particular, the implication

    triangular nonresonant rows + Euler resonance
        => common component or unit contact ideal

is false without a post-resonant theorem. If the ideal is truncated at
N<=7, then I_N=(E_1,...,E_N)=0, so

    I_N : c^infinity = (0) != (1).

At N=8, saturation by c becomes unit in this example. Thus the example
does not refute a corrected support-dependent theorem; it proves that such a
theorem must (i) include the resonant-band derivative/leakage factor c (or
an equivalent residual factor), and (ii) set its order at least high enough
to see the nonlinear post-resonant coefficient (here 8, not 4). Euler's
identity alone supplies neither fact.

A second exact family makes the same point about a later native band:

    Psi(s,v)=v^2+s^4+a*s^5,
    F=2*v,
    G=4*v^2-a*s^5.

For a=1, E_1=...=E_4=0, while the first later native row is E_5=-1;
the ideal is (v,s^5), again with gcd one. A theorem that stops at the Euler
row cannot infer a common component merely because the displayed bands
before that row are exhausted.

## Changed multiplicity: ordinary Hensel is unavailable for m=3,4

For the same support and m=3,4, take

    Psi(s,v)=v^m+s^4*(1+c*v).

Then

    F=m*v^(m-1)+c*s^4,
    G=4*v^m,
    F_v(0,0)=0.

At c=1, the exact polynomial gcd is one for both m=3 and m=4, and the
Groebner bases contain s^8. Since F_v(0,0)=0, the ordinary simple Hensel
graph is unavailable: for m=3 the critical equation splits into two
K[[s]] branches after a Newton/factorization step, while m=4 requires a
Puiseux-ramified chart. Therefore a theorem
quantified over all A=v^m R(v), R(0)\ne0, needs an explicit Newton-chart,
normalization, and branch-lift hypothesis. The reviewed q=3 multiplicity-3
and multiplicity-4 systems illustrate exactly this split: their controls are
finite Newton/Hensel strata, not an arbitrary-m triangular system.

## Verdict and first unsupported bridge

**VERDICT: REPAIR REQUIRED for the proposed general contact-capacity claim;
PASS WITH SCOPE for the local branchwise pivot theorem above.**

The first unsupported bridge is the step from the nonresonant newest-band
triangularity and the Euler identity to

    (E_1,...,E_N):Lambda^infinity=(1)

or to the alternative “high contact forces a common polar component,” without
an explicit post-resonant order bound, resonant-jet/leakage factor, and
Newton-chart treatment of m>=3. The q=3 controls provide fixed-system
evidence only; they do not supply those missing uniform hypotheses.

No Keller-pair, source-uniform, arbitrary-terminal-A(W), or JC2 conclusion
is made.
