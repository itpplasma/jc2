#!/bin/bash
# workstation -> clusters: pull the checkout and push this directory (code only) to ~/jc2run/hpc-generation
cd "$(dirname "$0")"
for H in ${@:-acluster scluster}; do
  if [ $H = scluster ]; then SSH="ssh -J faepmac1 scluster.tugraz.at"; DST=scluster.tugraz.at; RSH="ssh -J faepmac1"; else SSH="ssh acluster"; DST=acluster; RSH=ssh; fi
  $SSH 'mkdir -p ~/jc2run/hpc-generation ~/jc2run/runs/hpc-generation; cd ~/proj/jc2-hpc && git pull -q --ff-only && git log -1 --format=%h' || echo "pull failed on $H"
  rsync -a --delete --exclude '__pycache__' --exclude 'results' --exclude '*.log' -e "$RSH" ./ $DST:jc2run/hpc-generation/
done
