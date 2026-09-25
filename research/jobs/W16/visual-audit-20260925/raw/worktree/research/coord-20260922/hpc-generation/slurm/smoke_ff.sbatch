#!/bin/bash
# FF smoke: T34 (3,4) and the (4,5) curves A2, A3, c295, F4 at index <= 9 (published: 66 / 10 actions, max D = 0)
#SBATCH -J hpg-ffsmoke
#SBATCH -c 1
#SBATCH --mem=4G
source $HOME/jc2run/hpc-generation/env.sh
cd $HPG/smoke && python smoke_ff.py $TMPDIR/ffsmoke T34 A2 A3 c295 F4
