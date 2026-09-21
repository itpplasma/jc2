# E6-degenerate graph dual on (5,6): P = xi^6 + a xi^5 + b xi^4 + c1 xi + c0 with P''(0) = P'''(0) = 0 (double root of P'' at 0),
# curve (p, q) = (P', xi P' - P). Certified group (SIROCCO) exported to G_e6_dual_56_full.g for the fingerprint against B_6.
import re, time
S.<xi> = QQ[]; R.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
P = xi^6 + xi^5 - 3*xi^4 + 2*xi + 1; p = P.derivative(); q = xi*p - P
F = R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0)); J = R.ideal([F, F.derivative(u), F.derivative(v)])
print("P'' =", P.derivative(2).factor(), "| deg F", F.degree(), "squarefree", F.is_squarefree(), "| Tjurina", J.vector_space_dimension(), "local", sorted(Q.vector_space_dimension() for Q in J.primary_decomposition()))
C = Curve(F); t0 = time.time(); G = C.fundamental_group(); print("simplified:", G.ngens(), "gens", len(G.relations()), "rels;", f"{time.time()-t0:.0f}s"); Gf = C.fundamental_group(simplified=False)
rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(r)) for r in Gf.relations()]
open("G_e6_dual_56_full.g", "w").write(f"F := FreeGroup({Gf.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n"); print("exported")
