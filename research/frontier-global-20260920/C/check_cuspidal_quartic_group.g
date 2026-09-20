# GAP 4.16 certificate for C/14-cuspidal-quartic-marked-group.md.
# This checks the exact braid product and the fixed-generator Tietze chain.

F := FreeGroup("a", "b", "c");;
a := F.1;; b := F.2;; c := F.3;;
raw := [
  c^-1*b^-1*a*b*c*b^-1*a*b*c^-1*b^-1*a^-1*b,
  c^-1*b^-1*a^-1*b*a*b*c*b^-1*a^-1*b^-1*a*b,
  b*a*b*a^-1*b^-1*a^-1
];;
standard := [
  c^-1*a*c*a^-1,
  b*c*b*c^-1*b^-1*c^-1,
  b*a*b*a^-1*b^-1*a^-1
];;

P := PresentationFpGroup(F / raw, 0);;
TzInitGeneratorImages(P);;
TzOptions(P).printLevel := 0;;
TzOptions(P).protected := 3;;
for i in [0..3] do
  Print("stage ", i, ": ",
        RelatorsOfFpGroup(FpGroupPresentation(P)), "\n");
  TzGo(P);
od;
final := RelatorsOfFpGroup(FpGroupPresentation(P));;
if Set(List(final, String)) <> Set(List(standard, String)) then
  Error("Tietze chain did not end at the standard relators");
fi;
if List(TzImagesOldGens(P), String) <> ["a", "b", "c"] then
  Error("generator marking changed");
fi;

Fb := FreeGroup("s0", "s1");;
s0f := Fb.1;; s1f := Fb.2;;
Bb := Fb / [s0f*s1f*s0f*s1f^-1*s0f^-1*s1f^-1];;
s0 := Bb.1;; s1 := Bb.2;;
beta_minus := (s0*s1)^2 * s0^3 * (s1^-1*s0^-1)^2;;
beta_zero := s0 * (s1*s0*s1*s0^-2)^2 * s0^-1;;
beta_plus := s0^3;;
if beta_minus*beta_zero*beta_plus <> (s0*s1)^4 then
  Error("finite braid product is not the degree-4 infinity braid");
fi;
Print("OK: fixed meridians a,b,c; product=(s0*s1)^4\n");
