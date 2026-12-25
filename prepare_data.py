import pandas as pd

# Load original dataset
df = pd.read_csv(
    "data/raw/ucidata/student-mat.csv",
    sep=";"
)

# Select important columns for academic prediction
selected_columns = [
    "age",
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2",
    "G3"
]

# Keep only selected columns
df = df[selected_columns].copy()

# Select 150 records randomly
df = df.sample(n=150, random_state=42)

# Create prediction target
# Grade 10 or above = Pass; below 10 = Fail
df["result"] = df["G3"].apply(
    lambda grade: "Pass" if grade >= 10 else "Fail"
)

# Save processed dataset
df.to_csv(
    "data/processed/student_performance.csv",
    index=False
)

# Display results
print("PROCESSED DATASET:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nPASS AND FAIL COUNTS:")
print(df["result"].value_counts())

print("\nDATASET SAVED SUCCESSFULLY!")