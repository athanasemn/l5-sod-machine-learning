import pandas as pd

# Load dataset
df = pd.read_csv(
    "data/raw/ucidata/student-mat.csv",
    sep=";"
)

# Check missing values
print("MISSING VALUES:")
print(df.isnull().sum())

# Count all missing values
print("\nTOTAL MISSING VALUES:")
print(df.isnull().sum().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Check dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)