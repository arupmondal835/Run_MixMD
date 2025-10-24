#!/bin/bash
#SBATCH --account=bpms
#SBATCH --partition=gpu-h100 
#SBATCH --nodes=1
#SBATCH --gres=gpu:h100:1
#SBATCH --ntasks-per-node=1 
#SBATCH --cpus-per-task=1
#SBATCH --time=48:00:00
#SBATCH --job-name=mixmd
#SBATCH --mem=10GB

module purge
module load mamba cuda/12.2
source /projects/robustmicrob/jlaw/tools/amber24/amber.sh


pmemd.cuda -O -i ../../../script_25/md.in -o md.out -p system_hmass.top -c npt2.rst -r md.rst -x md.nc -inf md.mdinfo -ref npt2.rst
