B = BraidGroup(3); F = FreeGroup(3); s0,s1 = B.gens()
x0,x1,x2 = F.gens()
print([x*s0 for x in F.gens()])
print([ (x*s0)*s1 for x in F.gens()], [x*(s0*s1) for x in F.gens()])
tau = s0^2; beta = s1*s0*tau*s0^-1*s1^-1
c = tau.conjugating_braid(beta); print(c, c^-1*tau*c == beta)
