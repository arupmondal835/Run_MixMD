#A0A0D3Q2P7  A0A2Z5WAB3  ethanol_parameter  F6IEX3  NA  P00791  P15477  Q28035  Q4WFA9  Q8WRD8  script  script_HT  W6CX26

import matplotlib.pyplot as plt
import os

# Define your dictionary
# Define your dictionary
aa = {
    'A0A0E3GT19_25': ['0', '15_85_25', '50_60_25'],
    'A0A1H4GDW3_25': ['0', '10_76_25'],
    'A0A367YQ97_25': ['0', '10_47_25'],
    'P04842_30': ['0', '30_28_30'],
    'P06278_40': ['0', '25_105_40'],
    'P14756_30': ['0', '50_62_30'],
    'Q72KT6_30': ['0', '25_70_30'],
    'Q8E990_25': ['0', '30_20_25','50_1_25'],
    'Q8VP44_50': ['0', '20_2_50'],
    'P80092_40': ['0','50_90_40','100_90_40'],
    'P80092_70': ['0','50_2_70','100_0_70'],
    'P80092_70': ['0','50_2_70','100_0_70']
    
}   


# Define colors for different tests
colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'orange', 'purple']

# Create a 3x3 grid of subplots
fig, axes = plt.subplots(3, 4, figsize=(20, 15))
axes = axes.flatten()

for idx, (system, tests) in enumerate(aa.items()):
    ax = axes[idx]
    for i, test in enumerate(tests):
        for trial in range(1, 4):
            trial_dir = f"./{system}/{test}/trial_{trial}"
            rmsd_file = os.path.join(trial_dir, "tp.dat")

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
                
                if data:  # Only plot if data is not empty
                    #rmsds = zip(*data)
                    ax.plot(data, label=f"{test}_trial_{trial}", color=colors[i])

    ax.set_title(system)
    ax.legend()
    ax.set_xlabel("Time")
    ax.set_ylabel("TP")

# Adjust layout
plt.tight_layout()
plt.savefig('TP.pdf')
plt.savefig('TP.png')
plt.show()

