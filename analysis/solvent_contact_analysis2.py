import mdtraj as md
import numpy as np
import pandas as pd
from collections import defaultdict
from datetime import datetime
# Load trajectory
traj = md.load("md.dcd", top="system_hmass.prmtop")  # <-- Update these file names
# Cutoff for solvent contact (in nm)
cutoff = 0.35
# === Atom and residue selection ===
protein_atoms = traj.topology.select("protein")
residue_indices = sorted(set(atom.residue.index for atom in traj.topology.atoms if atom.index in protein_atoms))
atom_to_res = {atom.index: atom.residue.index for atom in traj.topology.atoms if atom.index in protein_atoms}
residue_labels = {res.index: f"{res.name}{res.index}" for res in traj.topology.residues if res.index in residue_indices}

water_atoms = traj.topology.select("resname HOH or resname WAT")
ethanol_atoms = traj.topology.select("resname ETA or resname EOH")

# === Initialize dictionaries ===
water_contacts = defaultdict(list)
ethanol_contacts = defaultdict(list)

# === Loop over frames ===
for frame in traj:
    # Water
    if len(water_atoms) > 0:
        water_pairs = np.array(np.meshgrid(protein_atoms, water_atoms)).T.reshape(-1, 2)
        water_dists = md.compute_distances(frame, water_pairs)
        #water_mask = water_dists[:, 0] < cutoff
        water_mask = water_dists[0] < cutoff
        water_contacted_protein_atoms = water_pairs[water_mask][:, 0]

        res_counts = np.bincount(
            [atom_to_res[i] for i in water_contacted_protein_atoms], minlength=max(residue_indices) + 1
        )
        for res_idx in residue_indices:
            water_contacts[res_idx].append(res_counts[res_idx] if res_idx < len(res_counts) else 0)

    # Ethanol
    if len(ethanol_atoms) > 0:
        ethanol_pairs = np.array(np.meshgrid(protein_atoms, ethanol_atoms)).T.reshape(-1, 2)
        ethanol_dists = md.compute_distances(frame, ethanol_pairs)
        #ethanol_mask = ethanol_dists[:, 0] < cutoff
        ethanol_mask = ethanol_dists[0] < cutoff
        ethanol_contacted_protein_atoms = ethanol_pairs[ethanol_mask][:, 0]

        res_counts = np.bincount(
            [atom_to_res[i] for i in ethanol_contacted_protein_atoms], minlength=max(residue_indices) + 1
        )
        for res_idx in residue_indices:
            ethanol_contacts[res_idx].append(res_counts[res_idx] if res_idx < len(res_counts) else 0)

# === Average and save ===
ethanol_data = []
water_data = []

for res_idx in residue_indices:
    label = residue_labels[res_idx]
    ethanol_avg = np.mean(ethanol_contacts[res_idx]) if ethanol_contacts[res_idx] else 0
    water_avg = np.mean(water_contacts[res_idx]) if water_contacts[res_idx] else 0
    ethanol_data.append([label, ethanol_avg])
    water_data.append([label, water_avg])


pd.DataFrame(ethanol_data, columns=["Residue", "AvgContact"]).to_csv("ethanol.dat", sep="\t", index=False)
pd.DataFrame(water_data, columns=["Residue", "AvgContact"]).to_csv("water.dat", sep="\t", index=False)

print("✅ Saved exact counts to: ethanol.dat and water.dat")

