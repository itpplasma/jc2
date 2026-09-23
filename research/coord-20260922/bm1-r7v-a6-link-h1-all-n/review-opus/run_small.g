Read("orbifold_lowindex.g");
for n in [3,5,7,9,11,15,21,27,33] do
  Print("n=", n, " ab: ", Run(n, "ab", true), "  xy: ", Run(n, "xy", true), "  expect Z/", 2*n/3, "\n");
od;
QUIT;
