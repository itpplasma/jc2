# R17 experiments recorded before execution
Base main 8176093bf1f9687b69b1d4e2d674e2fcad58d0c3.

E4: Multi-cluster norm extension of U2 RB.
Conjecture: for L(z) nonconstant with L(0)!=0 and F(h) nonconstant,
P=y F(y L(xy))+D(x) has an affine critical point whenever D is nonconstant.
When D is constant, a polynomial Keller mate is excluded by the integrated
source-line lemma (critical points need not exist in that stratum).
Expected norm witness: divide F,F' by their gcd, construct the full residual
critical polynomial C=L*A+(L+z L')*h*B (divide by h when F(0)=0), and take the
norm of P_x on C=0. A root of A_r=(r+1)L+r z L' outside L supplies a pole;
the norm has no zero at infinity, so assuming no actual affine critical point
must contradict its divisor degree. This uses all branches, not cluster decoupling.
Tests: native derivatives vs cleared equations; exact resultants for small
multi-cluster F and repeated L; zero-root F; constant-D submersion falsifier;
constant-L polynomial automorphism with four inverse identities. A failing
resultant or missing boundary case invalidates the universal theorem.

E1: test the whole-mate determinant transport and norm-index identity, as
recorded in committed 00-frontier.md. These identities alone are not a claim
of degree one or of polynomial inverse.

E3b (before execution): falsify extension of MC's criticality statement from
D(x) to arbitrary R(x,xy). Start with the verified submersion
P0=xy^3-y^2-y and apply the legal shear y -> y+x. Prediction: the negative
rows remain exactly y*(y*(xy-1)-1), while all added terms lie in C[x,xy].
The resulting nonconstant R gives a submersion, not a critical point;
it still has no Keller mate by the inverse shear and MC. This would rule
out silently extending the norm's infinity estimate to arbitrary R.

E5 (before execution): compress EVERY p-row at once by the formal d-th root.
Assume a legal source direction in which P is monic of y-degree d>=2. Let
S=P^(1/d)=y+O(1) in C[x]((y^-1)), and Phi_m=(S^m)_+.
Conjectured universal theorem:
  (i) deg_y J(P,Phi_m)<=d-2 for every m>=0;
  (ii) every polynomial mate Q has a UNIQUE expansion Q=sum a_m(x) Phi_m,
       and J(P,Q)=kappa forces every a_m to be a complex constant;
  (iii) hence Q=[C(S)]_+ for one C(T) in C[T], while W=C(S)-Q has only
        negative y-powers and J(P,W)=-kappa;
  (iv) after the legal depression of P, the first negative coefficients obey
        w_1,...,w_(d-2) in C and w_(d-1)=kappa*x/d+constant.
This would be an arbitrary-rank whole-row classification, not yet JC2: the
non-multiple residue classes of exponents of C modulo d may remain coupled.
Falsifiers/tests: composed polynomial automorphisms P=x+y^d,Q=y+P^k; shifted
coordinates; random monic P for the formal commutator bound; and the rational
primitive P=y^2,Q=-x/(2y), which MUST fail the finite polynomial C-expansion.
A failed degree bound or a nonconstant coefficient a_m in an exact Keller
control invalidates the theorem.
