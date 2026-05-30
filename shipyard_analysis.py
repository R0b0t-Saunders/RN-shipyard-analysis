import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# --- 1. Define dockyards ---
dockyards = [
    "Portsmouth", "Chatham", "Deptford", "Woolwich",
    "Sheerness", "Plymouth", "Pembroke", "Belfast", "Clyde"
]

# --- 2. Define decades ---
decades = list(range(1700, 2030, 10))

# --- 3. Generate simple synthetic data ---
np.random.seed(42)
data = []

for decade in decades:
    for yard in dockyards:
        # Simple synthetic pattern: random 0–20 ships per decade
        ships = np.random.randint(0, 20)
        data.append([decade, yard, ships])

df = pd.DataFrame(data, columns=["decade", "dockyard", "ships_built"])

# --- 4. Pivot for plotting ---
pivot = df.pivot(index="decade", columns="dockyard", values="ships_built")

# --- 5. Create two plots side by side ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))

# Plot 1: Annual ships built per decade
for yard in pivot.columns:
    ax1.plot(pivot.index, pivot[yard], marker="o", label=yard)

ax1.set_title("Synthetic Royal Navy Warship Construction by Dockyard (1700–2020)", fontsize=12, fontweight='bold')
ax1.set_xlabel("Decade")
ax1.set_ylabel("Ships Built")
ax1.grid(True, linestyle="--", alpha=0.4)
ax1.legend(title="Dockyard", fontsize=8, loc='upper left')

# Plot 2: Cumulative ships built per dockyard
cumulative_pivot = pivot.cumsum()

for yard in cumulative_pivot.columns:
    ax2.plot(cumulative_pivot.index, cumulative_pivot[yard], marker="o", label=yard)

ax2.set_title("Cumulative Warship Construction by Dockyard (1700–2020)", fontsize=12, fontweight='bold')
ax2.set_xlabel("Decade")
ax2.set_ylabel("Cumulative Ships Built")
ax2.grid(True, linestyle="--", alpha=0.4)
ax2.legend(title="Dockyard", fontsize=8, loc='upper left')

plt.tight_layout()

# --- 6. Save plot ---
output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "shipyard_analysis.png")
plt.savefig(output_path, dpi=300, bbox_inches="tight")
print(f"Plot saved to {output_path}")

plt.show()
