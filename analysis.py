
import pandas as pd

# Load CSV file
df = pd.read_csv("jobs.csv")

# Total job listings
print("Total Jobs:", len(df))

# Top 10 job titles
print("\nTop 10 Job Titles:")
print(df["Job Title"].value_counts().head(10))

# Top 10 companies
print("\nTop 10 Companies:")
print(df["Company"].value_counts().head(10))

# Top 10 locations
print("\nTop 10 Locations:")
print(df["Location"].value_counts().head(10))

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Count unique companies
print("\nTotal Unique Companies:", df["Company"].nunique())

# Count unique job titles
print("Total Unique Job Titles:", df["Job Title"].nunique())
