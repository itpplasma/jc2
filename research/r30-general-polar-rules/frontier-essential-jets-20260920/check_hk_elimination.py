#!/usr/bin/env python3
"""Exact Singular check of the six-generator elimination presentation."""
from __future__ import annotations

import subprocess


SCRIPT = r"""
option(redSB);
ring r=0,(x,y,H,K,L,U,V,W),lp;
ideal I=H-y2+x3+2*x,K-x*H+1,L-x*K2,U-y*K3,V-y*H*K,W-y*H2;
ideal E=eliminate(I,x*y);
ideal J=KU-LV+U,HV-KW,HU+KV-LW,HL-K3-K2,
 HK6+2*K4*L+L3-U2,
 H3*K2+2*H*K3+2*H*K2+K2*L+2*K*L+L-V2,
 H4*K+2*H2*K2+2*H2*K+K4+3*K3+3*K2+K-V*W,
 H5+2*H3*K+2*H3+H*K3+3*H*K2+3*H*K+H-W2;
ideal EJ=std(E);
ideal JJ=std(J);
int bad=0;
for(int i=1;i<=size(E);i++) { if(reduce(E[i],JJ)!=0){bad=bad+1;} }
for(int i=1;i<=size(J);i++) { if(reduce(J[i],EJ)!=0){bad=bad+1;} }
if(bad==0) { "PASS_EXACT_SIX_GENERATOR_KERNEL"; } else { "FAIL"; bad; }
"""


def main() -> None:
    result = subprocess.run(
        ["Singular", "-q"], input=SCRIPT, text=True, capture_output=True, check=True
    )
    if "PASS_EXACT_SIX_GENERATOR_KERNEL" not in result.stdout:
        raise SystemExit(result.stdout + result.stderr)
    print("PASS_EXACT_SIX_GENERATOR_KERNEL")


if __name__ == "__main__":
    main()
