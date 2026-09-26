# groups.g: replay of the complement-group claims.  For each frozen presentation TAG.g (written by
# bm2gap.sage or words2gap.sage) print the Tietze-simplified presentation and abelian invariants.
Read("pres.g");
for T in ["N37", "N37w2", "N37_dirtyA", "N49", "N49w2", "N49_dirtyA", "N411s2", "N411s2_nearc",
          "N413s8", "N413s8_g2", "S46", "E6a", "E6b", "E6c", "C1", "C2", "d_T34", "d_c295"] do
  Print(T, ": "); Read(Concatenation(T, ".g")); ShowPres();
od;
QUIT;
