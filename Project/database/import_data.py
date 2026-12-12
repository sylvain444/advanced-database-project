
import pandas as pd
from connection import get_database

# Read the Ohio crime dataset
df = pd.read_csv(
    "data/ohio_crime_statistics.csv.csv",
    encoding="utf-16",
    sep="\t"
)

# Convert text numbers into numeric values
df["Total Offenses"] = pd.to_numeric(
    df["Total Offenses"].str.replace(",", "", regex=False)
)

df["Population Used"] = pd.to_numeric(
    df["Population Used"].str.replace(",", "", regex=False)
)

# Convert rows into MongoDB documents
records = df.to_dict(orient="records")

# Connect to MongoDB
db = get_database()
collection = db["crime_records"]

try:
    # Prevent duplicate records when importing again
    collection.delete_many({})

    # Insert records
    result = collection.insert_many(records)

    print("Import successful!")
    print("Records imported:", len(result.inserted_ids))
    print("Total records:", collection.count_documents({}))

except Exception as error:
    print("Import failed:", error)

finally:
    db.client.close()
