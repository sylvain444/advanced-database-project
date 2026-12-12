
from database.connection import get_database


def main():
    db = get_database()
    collection = db["crime_records"]

    # Index for category-only searches
    category_index = collection.create_index(
        [("Crime Category", 1)],
        name="idx_crime_category"
    )

    # Compound index for year and category searches
    year_category_index = collection.create_index(
        [
            ("Year", 1),
            ("Crime Category", 1)
        ],
        name="idx_year_category"
    )

    print("Indexes created successfully!")
    print("Category index:", category_index)
    print("Compound index:", year_category_index)

    print("\nCurrent indexes:")
    print(collection.index_information())


if __name__ == "__main__":
    main()
