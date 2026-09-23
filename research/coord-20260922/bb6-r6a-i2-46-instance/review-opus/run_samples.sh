# p,q of C_(s,m,k) from the reviewer's own sympy derivation (alg_sympy.py)
pq() { s=$1; m=$2; k=$3; echo "t^4+(2*($m)-2*($s)^2)*t^2+4*($s)*($m)*t" "t^6+(4*($s)*($m)-2*($s)^3+($k)/3)*t^3+(3*($s)^2*($m)-3*($m)^2-($s)*($k)/2)*t^2+($m)*($k)*t"; }
for smp in "1 3 5" "2 -1 7" "0 -1 3" "-3/2 5/7 11/3"; do
  set -- $smp; read P Q <<< "$(pq $1 $2 $3)"
  timeout 110 python3 bm_num.py "s${1}_m${2}_k${3}" "$P" "$Q" | sed 's#/#o#'
done
