#!/bin/bash
# workstation -> clusters: push this directory (code only) to ~/jc2run/hpc-algebra and pull the checkout
cd "$(dirname "$0")"
for H in acluster scluster; do
  if [ $H = scluster ]; then SSH="ssh -J faepmac1 scluster.tugraz.at"; DST=scluster.tugraz.at; RSH="ssh -J faepmac1"; else SSH="ssh acluster"; DST=acluster; RSH=ssh; fi
  $SSH 'mkdir -p ~/jc2run/hpc-algebra ~/jc2run/runs; cd ~/proj/jc2-hpc && git pull -q --ff-only' || echo "pull failed on $H"
  rsync -a --delete --exclude '__pycache__' --exclude 'results' -e "$RSH" ./ $DST:jc2run/hpc-algebra/
done
