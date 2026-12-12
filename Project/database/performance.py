
from database.connection import get_database


def show_query_performance(collection, description, query):
    result = collection.find(query).explain()
    stats = result["executionStats"]

    print("\n" + description)
    print("-" * 45)
    print("Documents examined:", stats["totalDocsExamined"])
    print("Index keys examined:", stats["totalKeysExamined"])
    print("Documents returned:", stats["nReturned"])
    print("Execution time (ms):", stats["executionTimeMillis"])


def main():
    db = get_database()
    collection = db["crime_records"]

    print("CURRENT DATABASE INDEXES")
    print(collection.index_information())

    show_query_performance(
        collection,
        "Search by Year",
        {"Year": 2020}
    )

    show_query_performance(
        collection,
        "Search by Crime Category",
        {"Crime Category": "Persons"}
    )

    show_query_performance(
        collection,
        "Search by Year and Crime Category",
        {"Year": 2020, "Crime Category": "Persons"}
    )


if __name__ == "__main__":
    main()
