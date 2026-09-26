from pathlib import Path
F=FreeGroup(3); x,y,z=F.gens()
def parse(path):
 s=Path(path).read_text(); raw=s.split('G := F / [',1)[1].split('];;',1)[0]
 return [sage_eval(r.strip(),locals={'g':[None,x,y,z]}) for r in raw.split(',')]
old=parse('research/coord-20260922/existential-generation/d_C25.g')
new=parse('research/autonomous-20260923/ffc-c25-all-index-low/review-astra/recomputed.g')
G=F/old; H=F/new
phi=G.hom([H(z),H(y),H(y^-1*x*y)],H,check=True)
psi=H.hom([G(y*z*y^-1),G(y),G(x)],G,check=True)
assert all(psi(phi(g))==g for g in G.gens())
assert all(phi(psi(h))==h for h in H.gens())
print('PASS inverse presentation homomorphisms: old (a,b,c) -> (z,y,y^-1*x*y)')
