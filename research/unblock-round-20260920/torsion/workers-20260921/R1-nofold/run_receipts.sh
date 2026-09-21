#!/bin/bash
# run_receipts.sh : replay of the bounded exact checks quoted in 02-result.md (logs are the receipt)
cd "$(dirname "$0")"
{
echo "### $(date -Is) profiles"
python3 profile.py "-5*t**4-2*t" "4*t**5+t**2"
python3 profile.py "t**4+t**2+t" "24*t**5+20*t**3+15*t**2"
python3 profile.py "t**4+2*t**2+t" "24*t**5+40*t**3+15*t**2"
python3 profile.py "t**4-t**2+t" "24*t**5-20*t**3+15*t**2"
python3 profile.py "t**4-t**2" "12*t**5-10*t**3"
python3 profile.py "t**5+t**2+t" "5*t**6+4*t**3+3*t**2"
python3 profile.py "t**4+t" "80*t**7+112*t**5+175*t**4+70*t**2+140*t"
} > profiles.log 2>&1
{
echo "### $(date -Is) gap StdGen / ChainFibre / NoFoldProve(gam0) / T^-1 control"
timeout 2400 gap -q <<'GEOF' 2>&1 | grep -v '^#I\|Syntax\|^ *F := \|^ *\^'
Read("nofold_test.g");; Read("nofold_words.g");;
for N in ["c295","A1","A2","A3","F4","E5"] do
  StdGen(Concatenation(N,"_data.g"), 100000);
  for j0 in [1..4] do ChainFibre(Concatenation(N,"_data.g"), j0, 50000); od;
  r := NoFoldProve(Concatenation(N,"_data.g"), 1, 0, 30000, fail);;
od;
# Section 4 control: star of embedded disks, H = <s1, delta^-1 s2 delta>, delta = s1 s2, image in S3
s1 := (1,2);; s2 := (2,3);; delta := s1*s2;;
Print("T^-1 control: image of delta^-1 s2 delta = ", delta^-1*s2*delta, ", <s1, that> = ", Group(s1, delta^-1*s2*delta), " order ", Size(Group(s1, delta^-1*s2*delta)), " (S3 has order 6)\n");
Print("T control: <s1, delta s2 delta^-1> order ", Size(Group(s1, delta*s2*delta^-1)), "\n");
GEOF
echo "### done $(date -Is)"
} > chain_std_prove.log 2>&1
