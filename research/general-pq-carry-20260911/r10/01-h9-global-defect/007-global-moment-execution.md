# Exact global-moment execution record

Status: AUTHOR PROOF / finite exact verification; no independent review or
universal H9 closure. Predictions were committed in 005 and 006, and the
checker was committed at 4e985d0cadad0ff1d7cf2d966232500712679cbb before execution.

Command:

    python3 check_005_006_global_moment.py

Output:

    status=PASS, checks=170, core_constructor_checks=4,
    both_quadratic_roots=true, universal_H9=OPEN,
    elapsed_seconds=0.867.

Local checker content hash:

    git blob SHA1: 4619a1d6ebf4fe3759697e4f6c0252bb46809579
    SHA256: 5ea9a5c904c350252ea7c68a39aae87de9b40c6f65b0d6a247f372c1117cfabe

The tests separately cover the invertible polynomial tangent coordinates,
the r=S resonant constant, exact binomial-algebra division, rejection of a
root-dependent class, the stronger global constant-fixing mark, both
quadratic contact roots, zero/nonzero shear parameters, negative radial
modes and an independently differentiated polynomial automorphism.

The original R9-02 plane source was independently reconstructed in q=x*y^4-1,
y coordinates. All Laurent y coefficients were retained; the only nonzero
Jacobian row was y^-4 with coefficient -beta*e*(q+1). Multiplication by
J_xy(q,y)=y^4 gives EXACTLY J_xy(P0,Q0)=-beta*e*x*y^4. The original chart
Jacobian -4*t^6 then gives C*(t^6+z*t+t^-10). Both algebraic embeddings of
the quadratic coefficient field passed. This discharges the explicit
source-identity replay obligation in 004; it is exact verification of that
symbolic fixed-family identity, not extrapolation to arbitrary m,n.

The full finite shear was also expanded, not merely linearized: its exact
source survived and its forbidden Laurent residue was nonzero. The zero
shear parameter passed, so the checker does not silently delete that stratum.

Together with check_002_defect_source.py, 402+170 assertions passed in the
two named suites; the second suite additionally checked four contact
constructors. The first suite's diagnosed coefficient-domain failure is
retained in 003 and history. No failed mathematical prediction has been
hidden. These checks are regression evidence for the written proofs,
not independent review, Lean formalization or a unit-ideal certificate.
