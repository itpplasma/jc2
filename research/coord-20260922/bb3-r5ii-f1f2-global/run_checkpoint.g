# bb3 checkpoint: (A,g,D,|x|,r,s,e,mu)=(1,6,5,1,3,5,7,15); g=6, e=7; beta with delta<=3.
Read("branched_lens.g");
Print("== calibration: family-E germs must appear (H1=Z_g) ==\n");
ReportFox(2,3,2,3,4,4); ReportFox(2,5,3,4,5,6); ReportFox(2,11,6,7,8,12);
Print("== RS-vs-Fox H1 cross-check ==\n");
Report(2,3,6,7,8,15); Report(2,5,3,4,5,6);
Print("== two presentations of T(p,p+1) agree (e=2..5, d<=8) ==\n");
for pq in [[2,3],[3,4]] do for e in [2,3,4,5] do
  a := ScanKnotFox(pq[1], pq[2], 0, e, e+1, 8);
  b := ScanFox2(TorusKnotGroup2(pq[1], pq[2]), 0, e, e+1, 8);
  Print(pq, " e=", e, " equal=", Collected(List(a[3], z->[z[1],z[2]])) = b[2], "\n");
od; od;
Print("== checkpoint g=6 e=7 ==\n");
ReportFox(2,3,6,7,8,15);
ReportFox(2,5,6,7,8,15);
ReportFox(2,7,6,7,8,12);
r := ScanFox2(TorusKnotGroup2(3,4), 6, 7, 8, 15);
Print("FOX2 beta=T(3,4) g=6 e=7 d in [8,15]: ", r[1], " reps; hits(H1=[6])=",
      Number(r[2], z -> z[1][2] = [6]), "; (d,H1): ", r[2], "\n");
QUIT;
