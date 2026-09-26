NMAX:=7;
# Enumerate conjugacy classes of subgroups H of index <= NMAX in pi_1(E); keep covers in which every
# lifted boundary torus is retained (m fixes the sheet) or missing (sig fixes the sheet, orbit >= 2),
# each K_i has >= 1 missing torus; fill and test the source.
Read("group.g");
iso0 := IsomorphismSimplifiedFpGroup(G);; G := Image(iso0);;
m1:=Image(iso0,m1);; h1:=Image(iso0,h1);; m2:=Image(iso0,m2);; h2:=Image(iso0,h2);;
sig1 := h1^-1*m1^4;; sig2 := h2^-1*m2^4;;
if not IsBound(NMAX) then NMAX:=6; fi;
tori := function(act, n, m, h, sig)
  local pm, ph, ps, orbs, res, O, x, typ;
  pm := Image(act,m); ph := Image(act,h); ps := Image(act,sig);
  orbs := Orbits(Group(pm,ph), [1..n]); res := [];
  for O in orbs do
    x := O[1];
    if x^pm = x then typ := "R";
    elif x^ps = x then typ := "M";
    else typ := "X"; fi;
    Add(res, rec(pt:=x, typ:=typ, size:=Length(O), o:=Length(Orbit(Group(ph),x))));
  od;
  return res;
end;;
stats := rec(total:=0, typeok:=0, bothmiss:=0, h1zero:=0);;
out := [];;
for n in [2..NMAX] do
  L := LowIndexSubgroupsFpGroup(G, n);;
  L := Filtered(L, H -> Index(G,H) = n);;
  for H in L do
    stats.total := stats.total+1;
    act := FactorCosetAction(G, H);; P := Image(act);;
    T1 := tori(act, n, m1, h1, sig1);; T2 := tori(act, n, m2, h2, sig2);;
    if ForAny(Concatenation(T1,T2), r -> r.typ="X") then continue; fi;
    stats.typeok := stats.typeok+1;
    if not (ForAny(T1, r->r.typ="M") and ForAny(T2, r->r.typ="M")) then continue; fi;
    stats.bothmiss := stats.bothmiss+1;
    # filling relators in H: g c g^-1 with 1^g = pt
    fill := [];;
    for pair in [[T1,m1,sig1],[T2,m2,sig2]] do
      for r in pair[1] do
        g := PreImagesRepresentative(act, RepresentativeAction(P, 1, r.pt));
        if r.typ="R" then c := pair[2]; else c := pair[3]; fi;
        Add(fill, g*c*g^-1);
      od;
    od;
    iso := IsomorphismFpGroup(H);; HH := Image(iso);;
    Q := FreeGroupOfFpGroup(HH) / Concatenation(RelatorsOfFpGroup(HH), List(fill, w -> UnderlyingElement(Image(iso, w))));;
    ai := AbelianInvariants(Q);;
    rec1 := rec(n:=n, T1:=List(T1,r->[r.typ,r.size,r.o]), T2:=List(T2,r->[r.typ,r.size,r.o]), H1:=ai);
    if ai = [] then
      stats.h1zero := stats.h1zero+1;
      Qs := SimplifiedFpGroup(Q);; rec1.gens := Length(GeneratorsOfGroup(Qs));
    fi;
    Add(out, rec1);
  od;
  Print("n=",n," ",stats.total," ",stats.typeok," ",stats.bothmiss," ",stats.h1zero,"\n");
od;
for r in out do if r.H1=[] then Print(r, "\n"); fi; od;
Print("nonzero-H1 covers with both missing: ", Number(out, r->r.H1<>[]), "\n");
QUIT;
