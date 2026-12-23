import pandas as pd

# Phantom measurement data
data = {
    "Depth_mm": [10, 20, 30, 40, 50],
    "Measurement": [95, 88, 76, 65, 54]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display all measurements
print("PHANTOM MEASUREMENT DATA")
print(df)

# Calculate statistics
print("\nDATA ANALYSIS")

print("Average:", df["Measurement"].mean())
print("Maximum:", df["Measurement"].max())
print("Minimum:", df["Measurement"].min())

# Save data
df.to_csv("phantom_data.csv", index=False)

print("\nData saved successfully!")