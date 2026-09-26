Read("check.g");
for f in ["I_A1A1","I_A1A2","I_A2A1","I_A2A2","II_A1A1","II_A1A2","II_A2A1","II_A2A2","III_A1A1","III_A1A2","III_A2A1","III_A2A2","IIneg_A1A1","ctrlLstar","ctrlNstar","ctrl_V"] do
  Chk(Concatenation(f, ".g"), 5);
od;
QUIT;
