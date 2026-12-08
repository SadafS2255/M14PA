# Sadaf Sayed
# PalmerPenguinsM14.py
# December 7, 2026
# NumPy/Pandas/Matplotlib demonstration

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Sample Palmer Penguins data
species = ["Adelie", "Chinstrap", "Gentoo"]
counts = [151, 68, 123]

# Part 1: NumPy
penguin_counts = np.array(counts)

total = np.sum(penguin_counts)
print("Total penguins:", total)

# TODO 1
average = np.mean(penguin_counts)
print("Average penguins:", average)

# Part 2: Pandas
penguin_data = pd.DataFrame({
    "Species": species,
     "Count": counts
})

print("\nPenguin Data")
print(penguin_data)
print("\nFirst two rows:")

# TODO 2
print(penguin_data.head(2))

# Part 3: Matplotlib
plt.bar(species, counts)

# TODO 3
plt.title("Palmer Penguins by Species")

# TODO 4
plt.xlabel("Species")

# TODO 5
plt.ylabel("Penguin Count")

plt.show()
