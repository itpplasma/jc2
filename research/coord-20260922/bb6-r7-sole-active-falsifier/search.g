# Search rho: G -> S_mu, mu<=8, active meridian a (and conjugate b) in cycle type 1^f m^c, f>=1,c>=1,m>=2
# relation R1 (trefoil): a*b*a = b*a*b
# relation R2 ((2,5)):    a*b*a*b*a = b*a*b*a*b
CheckRel := function(a,b,which)
  if which = 1 then
    return a*b*a = b*a*b;
  else
    return a*b*a*b*a = b*a*b*a*b;
  fi;
end;

SearchOne := function(mu, which)
  local S, ccs, cc, a, reps, found, b, cnt;
  S := SymmetricGroup(mu);
  found := [];
  for cc in ConjugacyClasses(S) do
    a := Representative(cc);
    # cycle type: must have >=1 fixed point and only cycles of one length m>=2 besides fixed pts
    if NrMovedPoints(a) = 0 then continue; fi;
    if mu - NrMovedPoints(a) < 1 then continue; fi; # need >=1 fixed point
    if Length(Set(CycleLengths(a, [1..mu]))) > 2 then continue; fi; # only fixed(1) + one other length
    if not 1 in Set(CycleLengths(a,[1..mu])) then continue; fi;
    cnt := 0;
    for b in AsList(cc) do  # b in same conjugacy class as a
      if CheckRel(a,b,which) then
        cnt := cnt + 1;
        if cnt <= 2 then Add(found, [mu, CycleStructurePerm(a), a, b]); fi;
      fi;
    od;
  od;
  return found;
end;

for which in [1,2] do
  Print("=== relation ", which, " ===\n");
  for mu in [3..8] do
    res := SearchOne(mu, which);
    if Length(res) > 0 then
      for r in res do
        Print("mu=", r[1], " cycletype(active)=", r[2], " a=", r[3], " b=", r[4], "\n");
      od;
    else
      Print("mu=", mu, ": none\n");
    fi;
  od;
od;
QUIT;
