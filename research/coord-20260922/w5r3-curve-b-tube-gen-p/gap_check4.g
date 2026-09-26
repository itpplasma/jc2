CountTransB := function(n)
  # shear-2 relations:
  # x1^-1*x3*x1*x3^-1
  # x2*x0*x2^-1*x0^-1
  # x3*x0*x3^-1*x0^-1
  # x1*x2*x1*x2^-1*x1^-1*x2^-1
  # x0*x1*x0^-1*x1^-1*x0^-1*x1
  # x3*x2*x3*x2^-1*x3^-1*x2^-1
  local Sn, elts, cnt, x1,x2,x3,x0, gens;
  Sn := SymmetricGroup(n);
  elts := AsList(Sn);
  cnt := 0;
  for x0 in elts do
    for x2 in elts do
      if x2*x0 <> x0*x2 then continue; fi;
      for x3 in elts do
        if x3*x0 <> x0*x3 then continue; fi;
        if not (x3*x2*x3*x2^-1*x3^-1*x2^-1 = ()) then continue; fi;
        for x1 in elts do
          if not (x1^-1*x3*x1*x3^-1 = ()) then continue; fi;
          if not (x1*x2*x1*x2^-1*x1^-1*x2^-1 = ()) then continue; fi;
          if not (x0*x1*x0^-1*x1^-1*x0^-1*x1 = ()) then continue; fi;
          gens := [x0,x1,x2,x3];
          if IsTransitive(Group(gens), [1..n]) then
            cnt := cnt + 1;
          fi;
        od;
      od;
    od;
  od;
  return cnt;
end;

r5b := CountTransB(5);
Print("S5 shear2 transitive homs: ", r5b, "\n");
QUIT;
