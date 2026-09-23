# Independent GAP Tietze check of the selected exact Sirocco relators.
# Sage generator x0,x1,x2,x3 is GAP f.1,f.2,f.3,f.4 respectively.

FA := FreeGroup(4);;
a := GeneratorsOfGroup(FA);;
GA := FA / [
  a[1] * a[3]^-1,
  a[2] * a[3] * a[2]^-1 * a[3]^-1,
  a[3]^-1 * a[1] * a[2] * a[1]^-1 * a[3] * a[4]^-1
];;
PA := PresentationFpGroup(GA);;
TzGoGo(PA);;
HA := FpGroupPresentation(PA);;
Print("A selected-relator simplification: ", RelatorsOfFpGroup(HA),
      " ; H1-invariants ", AbelianInvariants(GA), "\n");

FT := FreeGroup(4);;
g := GeneratorsOfGroup(FT);;
GT := FT / [
  g[1] * g[3] * g[1]^-1 * g[3]^-1,
  g[2] * g[3] * g[2]^-1 * g[3]^-1,
  g[3]^-1 * g[1] * g[2] * g[1]^-1 * g[3] * g[4]^-1,
  g[1] * g[4]^-1 * g[3] * g[4] * g[1]^-2
];;
PT := PresentationFpGroup(GT);;
TzGoGo(PT);;
HT := FpGroupPresentation(PT);;
Print("T selected-relator simplification: ", RelatorsOfFpGroup(HT),
      " ; H1-invariants ", AbelianInvariants(GT), "\n");
QUIT;
