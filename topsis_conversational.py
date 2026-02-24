import numpy as np
import pandas as pd

# Step 1: Create Decision Matrix
data = {
    "Model": ["DialoGPT", "BlenderBot", "FLAN-T5", "GPT-2", "OPT-350M"],
    "Parameters": [345, 400, 250, 117, 350],
    "Size": [1.3, 1.6, 1.0, 0.5, 1.3],
    "Speed": [7, 6, 8, 9, 7],
    "Perplexity": [20, 18, 22, 35, 23],
    "Performance": [8, 9, 7, 5, 7]
}

df = pd.DataFrame(data)
models = df["Model"]

decision_matrix = df.iloc[:, 1:].values

# Step 2: Normalize Matrix
norm_matrix = decision_matrix / np.sqrt((decision_matrix**2).sum(axis=0))

# Step 3: Apply Equal Weights
weights = np.array([0.2, 0.2, 0.2, 0.2, 0.2])
weighted_matrix = norm_matrix * weights

# Step 4: Define Criteria Type
# Cost = -1, Benefit = 1
criteria = np.array([-1, -1, 1, -1, 1])

# Step 5: Determine Ideal Best and Worst
ideal_best = np.where(criteria == 1,
                      weighted_matrix.max(axis=0),
                      weighted_matrix.min(axis=0))

ideal_worst = np.where(criteria == 1,
                       weighted_matrix.min(axis=0),
                       weighted_matrix.max(axis=0))

# Step 6: Calculate Distances
distance_best = np.sqrt(((weighted_matrix - ideal_best)**2).sum(axis=1))
distance_worst = np.sqrt(((weighted_matrix - ideal_worst)**2).sum(axis=1))

# Step 7: Calculate TOPSIS Score
topsis_score = distance_worst / (distance_best + distance_worst)

df["TOPSIS Score"] = topsis_score
df["Rank"] = df["TOPSIS Score"].rank(ascending=False)

df = df.sort_values(by="TOPSIS Score", ascending=False)


# Round TOPSIS Score
df["TOPSIS Score"] = df["TOPSIS Score"].round(4)

# Convert Rank to int
df["Rank"] = df["Rank"].astype(int)

print("\n===== TOPSIS Ranking Results =====\n")
print(df[["Model", "TOPSIS Score", "Rank"]].to_string(index=False))

print("\n===== Final Ranking Order (Best to Worst) =====\n")

ranking = df.sort_values(by="Rank")

for i, row in ranking.iterrows():
    print(f"Rank {row['Rank']} → {row['Model']}")

print("\n=====================================\n")