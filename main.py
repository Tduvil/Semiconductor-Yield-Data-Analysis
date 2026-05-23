import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Create sample data
numbers = np.array([1, 2, 3, 4, 5])

# Create dataframe
df = pd.DataFrame({
    "Numbers": numbers,
    "Squared": numbers ** 2
})

print(df)

# Plot
plt.plot(df["Numbers"], df["Squared"])
plt.xlabel("Numbers")
plt.ylabel("Squared")
plt.title("Simple Plot")

plt.show()