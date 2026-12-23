import pandas as pd

data = {
    "Depth_mm": [10, 20, 30, 40, 50],
    "Measurement": [95, 88, 76, 65, 54]
}

df = pd.DataFrame(data)

print(df)
print("Average:", df["Measurement"].mean())

print("Maximum:", df["Measurement"].max())

print("Minimum:", df["Measurement"].min())

print("Total:", df["Measurement"].sum())

df.to_csv("phantom_data.csv", index=False)

print("Data saved successfully!")