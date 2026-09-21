# Theorem T check: for the configurations without certificate (corrected criterion), the fibre rank of ev(L) (= rank_{C[p]} M_L) should be <= 2;
# for configurations with a certificate it is >= 3. Uses the enumerator's stratum() by loading it in library mode.
import sys
sys.argv = ["x", "3", "3"]   # neutralize the enumerator's main loop (r range empty)
load("vertical_config_enumerator.sage")
K = QQbar
def fibre_rank(p, s, mus, Ks, cs, u0=QQ(13)/7):
    pp = prod((xi - c)^m for c, m in zip(cs, mus)).integral(); st = stratum(pp, s, list(zip(cs, mus, Ks))); qp, ker = st; qstar = xi^s + qp
    roots = [z for z, _ in (pp - u0).roots(K)]
    E = matrix(K, [[K(q(z)) for z in roots] for q in [qstar] + [qstar + m for m in ker]]); E0 = matrix(K, [[K(m(z)) for z in roots] for m in ker])
    return E.rank(), E0.rank(), len(ker)
for (r, s, mus, Ks, cs, tag) in [(4,5,[1,1,1],(2,0,0),[0,1,-1],"even p, no cert, member Z"), (4,7,[1,1,1],(2,1,1),[0,1,-1],"no cert, Z"), (4,7,[1,1,1],(3,0,0),[0,1,-1],"no cert, Z"),
        (4,7,[3],(4,),[0],"no cert, undecided"), (4,5,[2,1],(2,0),[0,1],"E6 (4,5): certificate"), (3,5,[1,1],(1,1),[0,1],"two cusps (3,5): certificate"), (3,5,[1,1],(1,2),[0,1],"cusp+A4 rigid nonabelian"), (4,5,[1,1,1],(2,0,0),[0,1,3],"generic p: rigid")]:
    rL, r0, d = fibre_rank(None, s, mus, Ks, cs)
    print(f"({r},{s}) mus={mus} K={Ks} cs={cs}: dim L_0={d}, fibre rank of ev(L)={rL}, of ev(L_0)={r0}  [{tag}]")
