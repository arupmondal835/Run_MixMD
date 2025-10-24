#A0A0D3Q2P7  A0A2Z5WAB3  ethanol_parameter  F6IEX3  NA  P00791  P15477  Q28035  Q4WFA9  Q8WRD8  script  script_HT  W6CX26
#0  05  0_50  05_50  0_90  10  100  100_50  10_50  20  20_50  30  30_50  40  40_50  50  50_50  60  60_50  70  70_50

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
fig, axes = plt.subplots(4,3, figsize=(20, 10))
axes = axes.flatten()

for idx, (system, tests) in enumerate(aa.items()):
    ax = axes[idx]
    for i, test in enumerate(tests):
        all_trial=[]
        for trial in range(1, 4):
            trial_dir = f"./{system}/{test}/trial_{trial}"
            rmsd_file = os.path.join(trial_dir, "tp.dat")
            print(rmsd_file)
            if os.path.exists(rmsd_file):
                # Assuming rmsd.dat has two columns: time and rmsd values
                data = []
                with open(rmsd_file, 'r') as f:
                    next(f)
                    for j, line in enumerate(f):
                        #if j >= 4000:
                         #   break
                        parts = line.split()
                        data.append(float(parts[0]))

            all_trial.append(data)
        min_length = min(len(rmsd) for rmsd in all_trial)
        all_trial = [rmsd[:min_length] for rmsd in all_trial]
        avg_data=np.mean(np.array(all_trial),axis=0)
        if data:  # Only plot if data is not empty
            ax.plot(avg_data,'.', label=f"{test}", color=colors[i % len(colors)], alpha=0.5)
#                if data:  # Only plot if data is not empty
                    #rmsds = zip(*data)
#                    ax.plot(data, label=f"{test}_trial_{trial}", color=colors[i])

    ax.set_title(system)
    ax.legend()
    ax.set_xlabel("Time")
    ax.set_ylim(75,90)
    ax.set_ylabel("TP")

# Adjust layout
plt.tight_layout()
plt.savefig('TP_wpi.png')
plt.show()

