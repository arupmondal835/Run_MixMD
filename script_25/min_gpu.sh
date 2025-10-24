#!/bin/bash
#SBATCH --account=robustmicrob
#SBATCH --reservation=h100-testing
#SBATCH --partition=gpu-h100 
#SBATCH --nodes=1
#SBATCH --gres=gpu:h100:1
#SBATCH --ntasks-per-node=1 
#SBATCH --cpus-per-task=1
#SBATCH --time=24:00:00
#SBATCH --job-name=md
#SBATCH --mem=10GB


module purge
module load mamba cuda/12.2
source /projects/robustmicrob/jlaw/tools/amber24/amber.sh

pmemd.cuda -O -i ../../script/min1.in -o min1.out -p A0A023I7E1_eth_solvated.prmtop -c A0A023I7E1_eth_solvated.inpcrd -r min1.rst -inf min1.mdinfo -ref A0A023I7E1_eth_solvated.inpcrd
pmemd.cuda -O -i ../../script/min2.in -o min2.out -p A0A023I7E1_eth_solvated.prmtop -c min1.rst -r min2.rst -inf min2.mdinfo -ref min1.rst


#ml cuda apptainer/1.1.9
#python -m inferenceVS -p protein.pdb -l ./ -out TEST -j 1 -t 10:00:00 -gpu --no_slurm
