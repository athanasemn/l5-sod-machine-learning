import pandas as pd

# Load the mathematics student dataset
df = pd.read_csv(
    "data/raw/ucidata/student-mat.csv",
    sep=";"
)

# Display the first five records
print("\nFIRST FIVE RECORDS:")
print(df.head())

# Display dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Display data types and missing values
print("\nDATASET INFORMATION:")
df.info()

# Display statistical summary
print("\nSTATISTICAL SUMMARY:") 
print(df.describe())