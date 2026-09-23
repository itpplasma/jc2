R.<X,Y> = QQ[]
comp1 = R.ideal([R('Y^2 - 86*X - 12*Y - 102'), R('X^2 + 17*X + 2*Y + 17')])
comp2 = R.ideal([R('Y^2 - X + Y'), R('X*Y - 4*X + 7*Y - 1'), R('X^2 - 13*X + 27*Y - 5')])
print("colength comp1:", comp1.vector_space_dimension())
print("colength comp2:", comp2.vector_space_dimension())
E1 = comp1.elimination_ideal(R.gen(1))
E2 = comp2.elimination_ideal(R.gen(1))
print("E1(X only):", E1)
print("E2(X only):", E2)
