OrderInQuotient := function(Mrows, v, mu)
  local n, p, q, found;
  for n in [1..mu] do
    found := false;
    for p in [-mu..mu] do
      if (n*v[1] - p*Mrows[1][1]) = 0 then
        if Mrows[1][2] <> 0 then
          q := (n*v[2] - p*Mrows[1][2]) / Mrows[2][2];
        else
          q := (n*v[2]) / Mrows[2][2];
        fi;
        if IsInt(q) and n*v[1] = p*Mrows[1][1] then
          found := true; break;
        fi;
      fi;
    od;
    if found then return n; fi;
  od;
  return -1;
end;
mu:=8;
for a in DivisorsInt(mu) do
  d := mu/a;
  for b in [0..d-1] do
    M := [[a,b],[0,d]];
    oa := OrderInQuotient(M, [1,0], mu);
    ob := OrderInQuotient(M, [0,1], mu);
    Print("a=",a," d=",d," b=",b," M=",M," oa=",oa," ob=",ob,"\n");
  od;
od;
