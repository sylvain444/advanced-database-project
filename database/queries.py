
from database.connection import get_database


# 1. Offenses by crime category
def get_offenses_by_category(selected_category=None, selected_year=None):
    db = get_database()

    match = {}

    if selected_category is not None:
        match["Crime Category"] = selected_category

    if selected_year is not None:
        match["Year"] = selected_year

    pipeline = []

    if match:
        pipeline.append({"$match": match})

    pipeline.extend([
        {
            "$group": {
                "_id": "$Crime Category",
                "total_offenses": {
                    "$sum": "$Total Offenses"
                }
            }
        },
        {"$sort": {"total_offenses": -1}}
    ])

    return list(db.crime_records.aggregate(pipeline))


# 2. Offenses by year
def get_offenses_by_year(selected_year=None, selected_category=None):
    db = get_database()

    match = {}

    if selected_year is not None:
        match["Year"] = selected_year

    if selected_category is not None:
        match["Crime Category"] = selected_category

    pipeline = []

    if match:
        pipeline.append({"$match": match})

    pipeline.extend([
        {
            "$group": {
                "_id": "$Year",
                "total_offenses": {
                    "$sum": "$Total Offenses"
                }
            }
        },
        {"$sort": {"_id": 1}}
    ])

    return list(db.crime_records.aggregate(pipeline))


# 3. Offenses by month
def get_offenses_by_month(selected_year=None, selected_category=None):
    db = get_database()

    match = {}

    if selected_year is not None:
        match["Year"] = selected_year

    if selected_category is not None:
        match["Crime Category"] = selected_category

    pipeline = []

    if match:
        pipeline.append({"$match": match})

    pipeline.extend([
        {
            "$group": {
                "_id": "$Month",
                "total_offenses": {
                    "$sum": "$Total Offenses"
                }
            }
        },
        {"$sort": {"total_offenses": -1}}
    ])

    return list(db.crime_records.aggregate(pipeline))


# 4. Year-over-year crime comparison
def get_year_over_year(selected_category=None):
    db = get_database()

    match = {}

    if selected_category is not None:
        match["Crime Category"] = selected_category

    pipeline = []

    if match:
        pipeline.append({"$match": match})

    pipeline.extend([
        {
            "$group": {
                "_id": "$Year",
                "total_offenses": {
                    "$sum": "$Total Offenses"
                }
            }
        },
        {"$sort": {"_id": 1}}
    ])

    return list(db.crime_records.aggregate(pipeline))


# 5. Search crime types and subcategories
def search_crime_types(
    selected_category=None,
    search_text=None,
    selected_year=None,
    selected_month=None
):
    db = get_database()

    match = {}

    if selected_category and selected_category != "All Categories":
        match["Crime Category"] = selected_category

    if selected_year is not None:
        match["Year"] = selected_year

    if selected_month and selected_month != "All Months":
        match["Month"] = selected_month

    if search_text and search_text.strip():
        match["Crime Sub Category"] = {
            "$regex": search_text.strip(),
            "$options": "i"
        }

    pipeline = []

    if match:
        pipeline.append({"$match": match})

    pipeline.extend([
        {
            "$group": {
                "_id": {
                    "category": "$Crime Category",
                    "subcategory": "$Crime Sub Category"
                },
                "total_offenses": {
                    "$sum": "$Total Offenses"
                },
                "average_crime_rate": {
                    "$avg": "$Crime Rate/100,000"
                }
            }
        },
        {
            "$project": {
                "_id": 0,
                "Crime Category": "$_id.category",
                "Crime Sub Category": "$_id.subcategory",
                "Total Offenses": "$total_offenses",
                "Average Crime Rate": {
                    "$round": ["$average_crime_rate", 2]
                }
            }
        },
        {"$sort": {"Total Offenses": -1}}
    ])

    return list(db.crime_records.aggregate(pipeline))
