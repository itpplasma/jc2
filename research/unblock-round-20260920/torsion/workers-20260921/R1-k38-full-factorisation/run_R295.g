Read("../gap_checks.g");
Read("R295_data.g");; Print("[R295] pieces (braid, expsum, S): ", List(pieces, pc -> [pc.braid, pc.expsum, pc.S]), "\n");
for j0 in [1..5] do BadOnlyChain("R295_data.g", j0, 200000, 5); od;
BadOnlyChain("c295_data.g", 1, 200000, 5);
BadOnlyChain("K38n_data.g", 3, 200000, 5);
QUIT;
