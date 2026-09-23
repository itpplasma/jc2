F.<x0,x1> = FreeGroup()
G = F / [x1*x0*x1*x0^-1*x1^-1*x0^-1]
print("presentation:", G)
print("abelian invariants:", G.abelian_invariants())
