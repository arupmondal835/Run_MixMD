import matplotlib.pyplot as plt
import os

# Define your dictionary
aa = {
    'Adh_25': ['0_25'],
    'Adh_50': ['0_50', '15_50','100_50'],
    'Aldh_25': ['0_25','30_25','100_25'],
    'Aldh_50': ['0_50']

}

# Define colors for different tests
colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'orange', 'purple']

# Create a 3x3 grid of subplots
fig, axes = plt.subplots(2, 2, figsize=(20, 15))
axes = axes.flatten()

for idx, (system, tests) in enumerate(aa.items()):
    ax = axes[idx]
    for i, test in enumerate(tests):
        for trial in range(1, 4):
            trial_dir = f"./{system}/{test}/trial_{trial}"
            rmsd_file = os.path.join(trial_dir, "rmsd_backbone.out")

            if os.path.exists(rmsd_file):
                # Assuming rmsd_backbone.out has two columns: time and rmsd values
                times = []
                rmsds = []
                with open(rmsd_file, 'r') as f:
                    next(f)  # Skip the header if there is one
                    for j, line in enumerate(f):
                        if j >= 4000:
                            break
                        parts = line.split()
                        if len(parts) >= 2:
                            times.append(float(parts[0]))
                            rmsds.append(float(parts[1]))

                if times and rmsds:  # Only plot if data is not empty
                    ax.plot(times, rmsds, label=f"{test}_trial_{trial}", color=colors[i % len(colors)])
    ax.set_ylim(0,13)
    ax.set_title(system)
    ax.legend()
    ax.set_xlabel("Time")
    ax.set_ylabel("Backbone RMSD")

# Adjust layout
plt.tight_layout()
plt.savefig('rmsd.pdf')
plt.savefig('rmsd.png')
plt.show()

