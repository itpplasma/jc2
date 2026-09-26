Read("orbifold_lowindex.g");
bad := 0; cnt := 0; t0 := Runtime();
for n in [3, 3+6 .. 999] do
  r := Run(n, "xy", false);
  exp := Collected(Factors(2*n/3));
  exp := List(exp, c -> c[1]^c[2]);
  cnt := cnt + 1;
  if Length(r) <> 1 or SortedList(r[1][1]) <> SortedList(exp) then bad := bad + 1; Print("MISMATCH n=", n, " ", r, "\n"); fi;
od;
Print("range ", 3, "..", 999, " values=", cnt, " mismatches=", bad, " ms=", Runtime()-t0, "\n");
QUIT;
