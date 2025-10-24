import matplotlib.pyplot as plt
import os
import numpy as np
# Define your dictionary
# Define your dictionary
aa = {
    'CbHbd2': ["0",  "15",  "30"],
    'CnAcaT': ["0",  "15",  "30"],
    'CnPhaC': ["0",  "15",  "30"],
    'GsAcaT': ["0",  "15",  "30"],
    'GsAdh': ["0",  "15",  "30"],
    'SpNox': ["0",  "15",  "30"],
    'TtAldh': ["0",  "15",  "30"],
    'OpAdh3': ["0",  "15",  "30"],
    'BsAldh': ["0",  "15",  "30"],
    'BsAldh_P443C_I440T': ["0",  "15",  "30"],
    'SpNox_A405S': ["0",  "15",  "30"],
    'SpNox_A405S': ["0",  "15",  "30"],
}
# Define colors for different tests
colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'orange', 'purple']

# Create a 3x3 grid of subplots
fig, axes = plt.subplots(4, 3, figsize=(20, 15))
axes = axes.flatten()

for idx, (system, tests) in enumerate(aa.items()):
    ax = axes[idx]
    for i, test in enumerate(tests):
        all_trial=[]
        for trial in range(1, 4):
            trial_dir = f"./{system}/{test}_50/trial_{trial}"
            rmsd_file = os.path.join(trial_dir, "rmsf_full.out")

            if os.path.exists(rmsd_file):
                # Assuming rmsd_backbone.out has two columns: time and rmsd values
                times = []
                rmsds = []
                with open(rmsd_file, 'r') as f:
                    next(f)  # Skip the header if there is one
                    for j, line in enumerate(f):
                        #if j >= 4000:
                         #   break
                        parts = line.split()
                        if len(parts) >= 2:
                            times.append(float(parts[0]))
                            rmsds.append(float(parts[1]))

            all_trial.append(rmsds)
        min_length = min(len(rmsd) for rmsd in all_trial)
        all_trial = [rmsd[:min_length] for rmsd in all_trial]
        avg_rmsd=np.mean(np.array(all_trial),axis=0)

        if times and rmsds:  # Only plot if data is not empty
            ax.plot(avg_rmsd, label=f"{test}_50", color=colors[i % len(colors)])
#                if times and rmsds:  # Only plot if data is not empty
#                    ax.plot(times[5:-5], rmsds[5:-5], label=f"{test}_trial_{trial}", color=colors[i % len(colors)])
    ax.set_ylim(0,10)
    ax.set_title(system)
    ax.legend()
    ax.set_xlabel("Time")
    ax.set_ylabel("CA RMSF")

# Adjust layout
plt.tight_layout()
plt.savefig('rmsf_50.png')
plt.show()

