#!/bin/bash
# Regenerates the .log files of this folder; every single run is bounded by its own timeout (< 2 min).
cd "$(dirname "$0")"
export SCR=${SCR:-/tmp}
P=536870909; P1=1073741827; P2=2147483629
case "$1" in
cond) for n in 1 2 3 4; do timeout 110 python3 kindS_conditions.py $n; done > kindS_conditions.log 2>&1 ;;
member) { timeout 60 python3 kindS_member.py 1 30 0 50; timeout 60 python3 kindS_member.py 2 30 0 50
          timeout 110 python3 kindS_member.py 3 40 $P1 100; timeout 118 python3 kindS_member.py 3 20 0 110; } > kindS_member.log 2>&1 ;;
chart) { timeout 60 python3 kindS_chart.py 1 0 50; timeout 60 python3 kindS_chart.py 2 0 50; timeout 60 python3 kindS_chart.py 3 $P1 50; timeout 60 python3 kindS_chart.py 3 $P 50
         timeout 118 python3 kindS_chart.py 3 0 110; } > kindS_chart.log 2>&1 ;;
msolve) { for n in 1 2 3; do timeout 60 python3 kindS_msolve.py $n $P1 50; done; timeout 60 python3 kindS_msolve.py 3 $P 50
          timeout 118 python3 kindS_msolve.py 4 $P1 110; } > kindS_msolve.log 2>&1 ;;
quad) { timeout 60 python3 kindS_quadratic.py 2 $P1 50; timeout 60 python3 kindS_quadratic.py 3 $P1 50
        for p in $P1 $P2 $P; do timeout 118 python3 kindS_quadratic.py 4 $p 112 24; done
        timeout 119 python3 kindS_quadratic.py 5 $P 115 28; } > kindS_quadratic.log 2>&1 ;;
quadQ) { timeout 60 python3 kindS_quadratic_Q.py 1 50; timeout 60 python3 kindS_quadratic_Q.py 2 55; timeout 119 python3 kindS_quadratic_Q.py 3 115; } > kindS_quadratic_Q.log 2>&1 ;;
zero) { timeout 60 python3 kindS_mu1zero.py 1 0 mu1 50; timeout 60 python3 kindS_mu1zero.py 2 0 mu1 50; timeout 60 python3 kindS_mu1zero.py 2 0 mu2 50
        timeout 60 python3 kindS_mu1zero.py 3 $P mu1 50; timeout 110 python3 kindS_mu1zero.py 4 $P mu1 100
        timeout 119 python3 kindS_mu1zero.py 3 0 mu1 115; } > kindS_mu1zero.log 2>&1 ;;
lift) { timeout 30 python3 kindS_lift.py 1 A $P 0 20; timeout 30 python3 kindS_lift.py 1 Z $P 0 20; timeout 30 python3 kindS_lift.py 1 Z 0 0 20
        for s in A C Z; do timeout 60 python3 kindS_lift.py 2 $s $P 0 50; done
        timeout 60 python3 kindS_lift.py 2 Z 0 0 50; timeout 60 python3 kindS_lift.py 2 Tz 0 12 50; timeout 60 python3 kindS_lift.py 2 Tzeta 0 4 50
        timeout 60 python3 kindS_lift.py 2 C 0 0 50
        for s in A C Z; do timeout 110 python3 kindS_lift.py 3 $s $P 0 100; done
        timeout 60 python3 kindS_lift.py 3 Tzeta 0 4 50; timeout 60 python3 kindS_lift.py 3 Tzeta $P 8 50
        timeout 118 python3 kindS_lift.py 3 Z 0 0 110; timeout 118 python3 kindS_lift.py 3 Tz 0 12 110
        timeout 60 python3 kindS_lift.py 4 A $P 0 50; } > kindS_lift.log 2>&1 ;;
esac
