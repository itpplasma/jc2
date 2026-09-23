# Independent GAP cross-check of the f=2 end witness (second code path).
# Images are inverses of the stored permutations, so GAP's left-to-right
# products evaluate the right-to-left words of witness_f2.py.
Read("witness.g");
F := FreeGroup("gX","gY","gq","gt","gH");; x:=F.1;; y:=F.2;; qq:=F.3;; tt:=F.4;; hh:=F.5;;
M0 := y^-1*x;; L0 := x^2*M0^-6;; B := qq*tt;;
rels := [x^2*y^-3, Comm(hh,qq), Comm(hh,tt), qq^2*hh^-1,
         M0^-1*B^2*hh^-1, L0^-1*B^-3*hh^2];;
G := F/rels;;
Print("abelian invariants of amalgam (knot group => [0]): ", AbelianInvariants(G), "\n");
imgs := List([pX,pY,pq,pt,pq^2], p -> p^-1);;
phi := GroupHomomorphismByImages(G, SymmetricGroup(8), GeneratorsOfGroup(G), imgs);;
Print("relations hold (hom exists): ", phi <> fail, "\n");
im := Image(phi);;
Print("|image| = ", Size(im), ", transitive: ", IsTransitive(im,[1..8]),
      ", |centre| = ", Size(Centre(im)), "\n");
Hc := pq^2;; h0 := pX^2;; tm := pt;; ell1 := Hc*pt^-6;;
Print("rho(h0) = ", h0, "  rho(h') = ", Hc, "  h' central: ", Hc in Centre(im), "\n");
Print("t cycles: ", Cycles(tm,[1..8]), "\n");
Print("ell1 = ", ell1, "  [t,ell1] = ", Comm(tm,ell1), "\n");
Print("<t,ell1> orbits: ", Orbits(Group(tm,ell1),[1..8]), "\n");
QUIT;
