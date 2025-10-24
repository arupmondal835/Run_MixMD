#!/bin/bash
#SBATCH --account=bpms
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --partition=shared
#SBATCH --time=12:00:00
#SBATCH --job-name=setup
#SBATCH --out=slurm%j.out
#SBATCH --mem-per-cpu=10GB

module purge
cp ../af_modeled.pdb .
python automated_MixMD_box_gen.py -li tleap.in -probe EOH


parmed -i ../../script_25/hmass.in
