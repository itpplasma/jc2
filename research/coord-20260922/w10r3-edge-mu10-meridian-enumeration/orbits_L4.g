# Step 1-2 of the method: class + centralizer orbit representatives for g2, mu=10 case.
g1 := (1,2,3,4,5);;
cls := Filtered(SymmetricGroup(10), p -> CycleStructurePerm(p) = [,,,1]);;
Print("class size = ", Length(cls), "\n");
Zc := Centralizer(SymmetricGroup(10), g1);;
Print("centralizer order = ", Size(Zc), "\n");
orb := Orbits(Zc, cls, OnPoints);;
Print("number of orbits = ", Length(orb), "\n");
Print("orbit sizes = ", List(orb, Length), "\n");
reps := List(orb, o -> o[1]);;
PrintTo("reps_L4_g2.g", "reps := ", reps, ";;\n");
Print("wrote reps_L4_g2.g\n");
QUIT;
