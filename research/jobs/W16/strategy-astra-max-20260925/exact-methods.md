# Exact computation methods and scope

The computations are discovery/control evidence. They contain no source existence test and no universal JC2 proof. All code and output stay in this capsule. Each computation command used timeout 110s; the main profile/resultant run reported 0.815 seconds. The membership runs completed in less than one second each.

## Rational exactness at 29 specified profiles

Input field QQ; independent variable s. Roots are the consecutive integers 0,...,r-1. Multiplicities run through every nonincreasing partition of total degree 1,...,6. The equation is R*g' + R'*g/2 = 1. Put D=product(s-a_j)^(m_j-1) and g=N/D with deg N<=deg D. A rational solution has no poles outside the roots of R. At a root of multiplicity m and a pole of order k, its leading term has multiplier m/2-k; cancellation cannot permit k>m-1. At infinity no positive-degree polynomial part can occur for nonconstant R. Thus the ansatz is complete for each displayed polynomial. The exact linear matrix is the coefficients of 2R(N'D-ND')+R'ND-2D^2. Ranks and augmented ranks are computed over QQ. A passing solution is substituted directly into the rational ODE. Inconsistent rank is evidence for that specified R with this justified ansatz; arbitrary root positions and arbitrary degrees were not enumerated. This is an author-level bounded result pending independent review if promoted.

The genus column is the genus of the reduced nontrivial double cover: max(0,floor((o-1)/2)), where o counts finite roots of odd multiplicity; if o=0 the extension is trivial and the displayed genus is 0. For the illustrative h=2,k=3,d=2 carrier, N=9 and D+delta=9. The arithmetic mask uses r_*=1 if all multiplicities are even, otherwise 2, and r_* divides D. It does not claim those arithmetic conditions suffice for any coefficient array. The delta=1 shapes are already classified in reviewed work; the plot calibrates that filter and exhibits the delayed surviving profile.

## Exact eliminant controls

For each m=2,...,6, the script uses the exact literal-I control from the freshly reviewed resultant packet. It recomputes the original-source determinant by differentiation and compares it to the all-m symbolic expression. It computes H(X,Y)=Res_k(X-p(k),Y-q_m(k)) over QQ and clears scalar denominators/content. An independent substitution H(p(k),q_m(k)) is zero. The data store every nonzero monomial of Phi=s^(3m-1)H(X/s,s^2Y), with exact coefficients; no coefficient magnitude is plotted. The boundary specialization is checked against a nonzero scalar times (Y+1/4)(Y+m/4). The all-m claim is inherited from the reviewed proof, not the finite run. No exact-J source is created: all five determinants are nonconstant.

## Full literal membership of the fixed delayed profile

Input field QQ; parameter coefficients may later take values in C. Leading arrays are p_4=[s^3(s-1)]^2 and q_6=[s^3(s-1)]^3. The degree bound deg_s f_i<=m+2i comes from the reviewed strict-tail packet and is applied to every lower coefficient. The negative powers of u in every H_j row produce one exact affine linear system for each source polynomial. The systems have respectively 32 unknowns/rank 10 and 72 unknowns/rank 21. The data store the full affine solution with 22+51 free parameters.

Independent behavioral oracle: construct F(s,t) from the solved coefficient array, directly substitute (s,t)=(1/u,u^3*c-u^2), and check it is polynomial in u,c. This does not reuse the H-row extraction used to build the linear equations. All lower coefficients are retained. The power identity, Jacobian equations, kappa*gamma saturation and any nonlinear elimination have NOT been solved or tested. The parameterization is preparation for that complete fixed-profile system.

## Reproduction

Run, from any directory:

    python3 /home/ert/proj/jc2/research/jobs/W16/strategy-astra-max-20260925/exact_trials.py
    python3 /home/ert/proj/jc2/research/jobs/W16/strategy-astra-max-20260925/membership_parameterization.py
    python3 /home/ert/proj/jc2/research/jobs/W16/strategy-astra-max-20260925/render_figures.py

Required local tools are Python, SymPy, NumPy, Matplotlib and Graphviz dot. The source/result hashes are frozen in sources/input-hashes.json and final-provenance.json. Rendering uses fixed discrete positions, exact stored data and no smoothing, stochastic samples or normalization.
