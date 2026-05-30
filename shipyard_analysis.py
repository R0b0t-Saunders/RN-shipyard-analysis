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

# --- 5. Plot ---
plt.figure(figsize=(14, 7))

for yard in pivot.columns:
    plt.plot(pivot.index, pivot[yard], marker="o", label=yard)

plt.title("Synthetic Royal Navy Warship Construction by Dockyard (1700–2020)")
plt.xlabel("Decade")
plt.ylabel("Ships Built")
plt.grid(True, linestyle="--", alpha=0.4)
plt.legend(title="Dockyard", fontsize=8)
plt.tight_layout()

# --- 6. Save plot ---
output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "shipyard_analysis.png")
plt.savefig(output_path, dpi=300, bbox_inches="tight")
print(f"Plot saved to {output_path}")

plt.show()
