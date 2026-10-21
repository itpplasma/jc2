Read base: 51a3e9ba6a17e36e4298e8ab1b5230da1d2fa5c3.

VERIFIED verdict: SLACK LOCATED — infinity compensation Theta=2Delta_inf-r;
no new Keller restriction. Author reconstruction; independent review NOT RUN.

VERIFIED BEFORE/AFTER: unchanged, including the reviewed mu<=d-4 and
d>=2mu+5 restrictions and all actual missing primes (e=1 retained).

VERIFIED exact common-frame ledger, with S_pole the numerical pole budget:

    r=N+n, d=mu+eta+S_pole,
    chi(C)=2-(d-1)(d-2)+2Delta_inf-r=mu-R_aff-B,
    Theta=d(d-3)+mu-R_aff-B,
    old Keller slack=L_local+d(d-3)-Theta.

VERIFIED loss audit: global-degree-field-slack-20261007/result.md:123–137
drops 2g+r-2 via chi<=0; it does not use the plane degree/genus formula.
Its delta_i is a pole-order difference, not a singularity delta.

VERIFIED checks: 217 exact checks; 13 plane rows plus the original 3D map.
G0 degree five: (g,r,Delta_inf,R_aff)=(0,3,6,2).
Polar-unit degree five: (2,2,4,11). Inverse shears lower both delta totals
to one, with all degree and valuation data transported in separate rows.
Unbounded two-shear automorphisms have Delta_inf=(d-1)(d-2)/2.
The 3D curve has degree 16 in P3 and chi=-5=3-8; P2 adjunction fails there.
Positive, negative and deliberately mutated controls are included.

VERIFIED files (all inside this owned directory), SHA-256:
result.md: 64018e48c6c7336490a2fdbeb56aed2ade10cfd0f4193e40bd1957d28ea29bef
check.py: 3118905ebbc692911eda5cd1ce02b4a22b6cc0dec61c51d675e4adeec89572f0
checks.json: 585b5525df555e9a604b0553941a1d0556bc1677421b373c1aa8536182254f60
freeze.json records these, this handoff, and read-source hashes; excludes itself.
Concurrent PLAN strategy additions were traced; mathematical evidence is unchanged.

VERIFIED rerun from /Users/ert/proj/jc2:

    MPLBACKEND=Agg /Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/reciprocity-ledger-20261021/check.py

HYPOTHESIS first unproved implication: the SAME global polynomial Keller pair
forces Theta<=d(d-3)-h(profile), with a source-forced h>0 that excludes a
previously surviving class. Neither genus adjunction nor polar totals do so.

HYPOTHESIS recommended next step: park this ledger; reopen only with a
concrete bound on infinity branch self-deltas/contact terms in this fixed
pencil, using both polynomial outputs and the global constant Jacobian.
No shared files, Git history, cluster jobs, other agents or models were changed
or invoked. See result.md for the traced checker correction and scope limits.
