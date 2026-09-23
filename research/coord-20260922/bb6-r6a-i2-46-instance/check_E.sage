# Receipt: the bad set E (with the X-leading coefficient of f4 added), its values at the samples and the calibration.
E = load('E_factors.sobj'); Cr = E[0].parent(); s,m,k,X = Cr.gens()
lc = 6*s^3 + 6*s*m - k
E = sorted(set([Cr(lc)] + list(E)), key=str)
print("E has", len(E), "irreducible factors; weighted degrees (s,m,k)=(1,2,3):")
for e in E: print("  ", e if len(e.monomials()) < 12 else "nterms %d, deg %s" % (len(e.monomials()), [e.degree(v) for v in (s,m,k)]))
for smp in [(1,3,5), (2,-1,7), (0,-1,3)]:
    vals = [e(*smp, 0) for e in E]; print("sample", smp, "zero factors:", [str(E[i]) for i,v in enumerate(vals) if v == 0])
