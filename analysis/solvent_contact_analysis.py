import mdtraj as md
import numpy as np
import pandas as pd

# === Load trajectory and topology ===
traj = md.load("md.nc", top="system_hmass.prmtop")  # <-- Update these file names
traj=traj[:100]
# === Define cutoff ===
cutoff = 0.35  # in nanometers (3.5 Å)

# === Atom selections ===
residues = traj.topology.residues
residue_indices = [res.index for res in residues if res.is_protein]

water_atoms = traj.topology.select("resname HOH or resname WAT")
ethanol_atoms = traj.topology.select("resname ETA or resname EOH")

# === Initialize contact dictionaries ===
water_contacts = {res: [] for res in residue_indices}
ethanol_contacts = {res: [] for res in residue_indices}

# === Process each frame ===
for frame in traj:
    for res_idx in residue_indices:
        res_atoms = [atom.index for atom in traj.topology.residue(res_idx).atoms]
        
        # Water contacts
        if len(water_atoms) > 0:
            pairs = [[i, j] for i in res_atoms for j in water_atoms]
            dists = md.compute_distances(frame, pairs)
            water_contact = np.sum((dists < cutoff).any(axis=1))
            water_contacts[res_idx].append(water_contact)

        # Ethanol contacts
        if len(ethanol_atoms) > 0:
            pairs = [[i, j] for i in res_atoms for j in ethanol_atoms]
            dists = md.compute_distances(frame, pairs)
            ethanol_contact = np.sum((dists < cutoff).any(axis=1))
            ethanol_contacts[res_idx].append(ethanol_contact)

# === Compute and organize results ===
ethanol_data = []
water_data = []

for res_idx in residue_indices:
    res = traj.topology.residue(res_idx)
    res_label = f"{res.name}{res.index}"
    avg_water = np.mean(water_contacts[res_idx]) if water_contacts[res_idx] else 0
    avg_ethanol = np.mean(ethanol_contacts[res_idx]) if ethanol_contacts[res_idx] else 0
    
    ethanol_data.append([res_label, avg_ethanol])
    water_data.append([res_label, avg_water])

# === Save to separate .dat files ===
pd.DataFrame(ethanol_data, columns=["Residue", "AvgContact"]).to_csv("ethanol.dat", sep="\t", index=False)
pd.DataFrame(water_data, columns=["Residue", "AvgContact"]).to_csv("water.dat", sep="\t", index=False)

print("Saved: ethanol.dat and water.dat")
