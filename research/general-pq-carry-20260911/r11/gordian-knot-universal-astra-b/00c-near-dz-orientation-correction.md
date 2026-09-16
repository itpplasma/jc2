# Near-DZ orientation audit

2026-09-16. FOLLOW THROUGH with mandatory reading.
Evidence: AUTHOR PROOF of elementary formula corrections; independent review pending. No universal source exclusion.
Main refreshed: a193e0c5d630d84994d939c7e5daba4eb4915003.
Relevant R9-05 sibling refreshed: 189826fa435e7256af6b784ff1f96c90374197cd, unchanged.
Only worker/r11-gordian-knot-universal-20260916-astra-b is written.

Source: research/general-pq-carry-20260911/r9/05-h10-universal/24-near-dz-deformation-complex-and-d1-pivot-mechanism-gpt-5-6-sol-20260916.md, blob 403cb9e7ae16de00255407a3b65a65a3093cbf78. Its definition W=m*f*g'-n*f'*g is the NEGATIVE of the C convention in source note 18. This change of convention was not propagated into several formulas.

With J(F,G)=F_z G_sigma-F_sigma G_z and F0=f*sigma^(mD),G0=g*sigma^(nD), direct differentiation gives

    J(F0,G0)=-D*W*sigma^((m+n)D-1),

not the positive sign printed in source equation (3).

For alpha_r=deltaF*dG0-deltaG*dF0, one has d alpha_r=+L_r*sigma^(T-r-1) dz wedge d sigma, as independently calculated in 00b, not the negative sign in source equation (8). L_r itself is correctly displayed.

For r!=T, put A_r=(T-r)/D. The exact linear system used to define the primitive q is

    g'*a-f'*b=q',
    n*g*a-m*f*b=A_r*q.

Its determinant is -W. Therefore its inverse is

    a=(m*f*q'-A_r*f'*q)/W,
    b=(n*g*q'-A_r*g'*q)/W.

These are the negatives of the displayed source equation (11), with q held fixed by equation (10). At r=T the corresponding formulas are

    a=(m*f*q'-(c/D)*f')/W,
    b=(n*g*q'-(c/D)*g')/W.

In particular the displayed formulas in source equations (13) and (30) also need the overall minus sign when used with their named primitive and flux. The polynomial-divisibility conditions are unchanged by an overall minus sign. Thus the stated D1 condition q(0)=0 and the killing of its rational flux c by polynomiality are not refuted by these corrections; the parametrized kernel as a set is the same after q,c -> -q,-c. The actual source/primitive identities require consistent signs.

No computation was run. A later exact checker must independently differentiate the full Jacobian, exterior form, and reconstructed two-by-two system, rather than comparing two copied formulas.

NEXT EXECUTABLE STEP: read the entire R10-04 primal/Rees lane in order, then R10-09 dual, R10-05 invariant, and R10-11 no-go layers. The post-reading synthesis and all three structural attacks remain to be performed. These audit corrections are not substituted for the mission.
