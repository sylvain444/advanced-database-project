
import streamlit as st

from database.queries import (
    get_offenses_by_category,
    get_offenses_by_year,
    get_offenses_by_month,
    get_year_over_year
)

# Page configuration
st.set_page_config(
    page_title="Ohio Crime Statistics",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("Ohio Crime Statistics Dashboard")

st.write(
    "Explore crime statistics in Ohio using "
    "data stored in MongoDB."
)

# Sidebar navigation and filters
st.sidebar.title("Navigation")
st.sidebar.write("Ohio Crime Statistics")
st.sidebar.subheader("Filters")

try:
    # Get available categories and years
    all_categories = get_offenses_by_category()
    all_years = get_offenses_by_year()

    # Crime category filter
    selected_category = st.sidebar.selectbox(
        "Select Crime Category",
        ["All Categories"] + sorted(
            [item["_id"] for item in all_categories]
        )
    )

    # Year filter
    selected_year = st.sidebar.selectbox(
        "Select Year",
        ["All Years"] + sorted(
            [item["_id"] for item in all_years]
        )
    )

    # Prepare filter values
    category_filter = (
        None if selected_category == "All Categories"
        else selected_category
    )

    year_filter = (
        None if selected_year == "All Years"
        else selected_year
    )

    # Retrieve filtered data
    category_data = get_offenses_by_category(
        category_filter,
        year_filter
    )

    year_data = get_offenses_by_year(
        year_filter,
        category_filter
    )

    month_data = get_offenses_by_month(
        year_filter,
        category_filter
    )

    # Summary statistics
    total_offenses = sum(
        item["total_offenses"] for item in category_data
    )

    total_categories = len(category_data)
    total_years = len(year_data)

    st.subheader("Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Offenses", f"{total_offenses:,}")
    col2.metric("Crime Categories", total_categories)
    col3.metric("Years Covered", total_years)

    # Chart 1: Offenses by category
    st.subheader("1. Offenses by Crime Category")

    category_chart = [
        {
            "Category": str(item["_id"]),
            "Offenses": item["total_offenses"]
        }
        for item in category_data
    ]

    st.bar_chart(
        category_chart,
        x="Category",
        y="Offenses"
    )

    # Chart 2: Offenses by year
    st.subheader("2. Offenses by Year")

    year_chart = [
        {
            "Year": str(item["_id"]),
            "Offenses": item["total_offenses"]
        }
        for item in year_data
    ]

    st.line_chart(
        year_chart,
        x="Year",
        y="Offenses"
    )

    # Chart 3: Offenses by month
    st.subheader("3. Offenses by Month")

    month_chart = [
        {
            "Month": str(item["_id"]),
            "Offenses": item["total_offenses"]
        }
        for item in month_data
    ]

    st.bar_chart(
        month_chart,
        x="Month",
        y="Offenses"
    )

    # Table 1: Yearly statistics
    st.subheader("4. Crime Statistics by Year")
    st.table(year_chart)

    # Table 2: Crime category statistics
    st.subheader("5. Crime Category Statistics")

    category_table = [
        {
            "Crime Category": str(item["_id"]),
            "Total Offenses": f'{item["total_offenses"]:,}'
        }
        for item in category_data
    ]

    st.table(category_table)

    # Year-over-year comparison
    st.subheader("6. Year-over-Year Crime Comparison")

    comparison_data = get_year_over_year(category_filter)

    comparison_table = []

    for i, item in enumerate(comparison_data):
        current_total = item["total_offenses"]

        if i == 0:
            change = None
            change_percentage = None
        else:
            previous_total = comparison_data[i - 1]["total_offenses"]
            change = current_total - previous_total

            if previous_total != 0:
                change_percentage = (
                    change / previous_total
                ) * 100
            else:
                change_percentage = None

        comparison_table.append({
            "Year": item["_id"],
            "Total Offenses": f"{current_total:,}",
            "Change from Previous Year": (
                "N/A" if change is None else f"{change:+,}"
            ),
            "Percentage Change": (
                "N/A" if change_percentage is None
                else f"{change_percentage:+.2f}%"
            )
        })

    st.table(comparison_table)

    # Year-over-year chart
    if len(comparison_data) > 1:
        comparison_chart = [
            {
                "Year": str(item["Year"]),
                "Percentage Change": (
                    None if item["Percentage Change"] == "N/A"
                    else float(
                        item["Percentage Change"].replace("%", "").replace("+", "")
                    )
                )
            }
            for item in comparison_table
        ]

        st.subheader("7. Year-over-Year Percentage Change")

        st.bar_chart(
            comparison_chart,
            x="Year",
            y="Percentage Change"
        )

except Exception as error:
    st.error(f"Could not load dashboard data: {error}")