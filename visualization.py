
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("jobs.csv")

# 1. Top 10 Job Titles
top_jobs = df["Job Title"].value_counts().head(10)

plt.figure(figsize=(10, 6))
top_jobs.sort_values().plot(kind="barh")

plt.title("Top 10 Job Titles")
plt.xlabel("Number of Job Listings")
plt.ylabel("Job Titles")

plt.tight_layout()
plt.savefig("top_10_job_titles.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()


# 2. Top 10 Companies
top_companies = df["Company"].value_counts().head(10)

plt.figure(figsize=(10, 6))
top_companies.sort_values().plot(kind="barh")

plt.title("Top 10 Companies by Job Listings")
plt.xlabel("Number of Job Listings")
plt.ylabel("Company Names")

plt.tight_layout()
plt.savefig("top_10_companies.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()


# 3. Top 10 Job Locations
top_locations = df["Location"].value_counts().head(10)

plt.figure(figsize=(10, 6))
top_locations.sort_values().plot(kind="barh")

plt.title("Top 10 Job Locations")
plt.xlabel("Number of Job Listings")
plt.ylabel("Locations")

plt.tight_layout()
plt.savefig("top_10_locations.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

print("All three charts saved successfully!")
