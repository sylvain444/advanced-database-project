
import streamlit as st
import pandas as pd

from database.queries import (
    get_offenses_by_category,
    get_offenses_by_year,
    get_offenses_by_month,
    get_year_over_year,
    search_crime_types
)


st.set_page_config(
    page_title="Ohio Crime Statistics",
    page_icon="📊",
    layout="wide"
)


st.title("📊 Ohio Crime Statistics Dashboard")

st.write(
    "Explore, analyze, and search Ohio crime statistics "
    "using data stored in MongoDB Atlas."
)

st.caption(
    "Dataset coverage: 2016–2025 | "
    "Database: MongoDB Atlas"
)



st.sidebar.title("Ohio Crime Statistics")
st.sidebar.write("Dashboard Navigation")
st.sidebar.divider()
st.sidebar.subheader("Overview Filters")


try:

    # Get available categories and years
    all_categories = get_offenses_by_category()
    all_years = get_offenses_by_year()

    categories = sorted([
        item["_id"]
        for item in all_categories
        if item["_id"] is not None
    ])

    years = sorted([
        item["_id"]
        for item in all_years
        if item["_id"] is not None
    ])

    # Sidebar category filter
    selected_category = st.sidebar.selectbox(
        "Select Crime Category",
        ["All Categories"] + categories
    )

    # Sidebar year filter
    selected_year = st.sidebar.selectbox(
        "Select Year",
        ["All Years"] + years
    )

    # Convert selections into query values
    category_filter = (
        None
        if selected_category == "All Categories"
        else selected_category
    )

    year_filter = (
        None
        if selected_year == "All Years"
        else selected_year
    )

    # Retrieve filtered dashboard data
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

    comparison_data = get_year_over_year(
        category_filter
    )


    tab1, tab2 = st.tabs([
        "📊 Overview",
        "🔎 Crime Types Search"
    ])


    with tab1:

        st.header("Crime Statistics Overview")

        st.write(
            "A summary of Ohio crime statistics based on "
            "your selected category and year."
        )

        # Summary metrics
        total_offenses = sum(
            item["total_offenses"]
            for item in category_data
        )

        total_categories = len(category_data)
        total_years = len(year_data)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Offenses",
            f"{total_offenses:,}"
        )

        col2.metric(
            "Crime Categories",
            total_categories
        )

        col3.metric(
            "Years Covered",
            total_years
        )

        st.divider()


        st.subheader("1. Offenses by Crime Category")

        category_chart = [
            {
                "Category": str(item["_id"]),
                "Offenses": item["total_offenses"]
            }
            for item in category_data
        ]

        if category_chart:

            st.bar_chart(
                category_chart,
                x="Category",
                y="Offenses"
            )

        else:
            st.info("No category data available.")


        st.subheader("2. Offenses by Year")

        year_chart = [
            {
                "Year": str(item["_id"]),
                "Offenses": item["total_offenses"]
            }
            for item in year_data
        ]

        if year_chart:

            st.line_chart(
                year_chart,
                x="Year",
                y="Offenses"
            )

        else:
            st.info("No yearly data available.")


        st.subheader("3. Offenses by Month")

        month_chart = [
            {
                "Month": str(item["_id"]),
                "Offenses": item["total_offenses"]
            }
            for item in month_data
        ]

        if month_chart:

            st.bar_chart(
                month_chart,
                x="Month",
                y="Offenses"
            )

        else:
            st.info("No monthly data available.")


        st.divider()


        st.subheader("4. Crime Statistics by Year")

        if year_chart:
            st.dataframe(
                pd.DataFrame(year_chart),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No yearly statistics available.")


        st.subheader("5. Crime Category Statistics")

        category_table = [
            {
                "Crime Category": str(item["_id"]),
                "Total Offenses": item["total_offenses"]
            }
            for item in category_data
        ]

        if category_table:

            st.dataframe(
                pd.DataFrame(category_table),
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No category statistics available.")


        st.divider()


        st.subheader("6. Year-over-Year Crime Comparison")

        comparison_table = []

        for i, item in enumerate(comparison_data):

            current_total = item["total_offenses"]

            if i == 0:

                change = None
                change_percentage = None

            else:

                previous_total = (
                    comparison_data[i - 1]["total_offenses"]
                )

                change = current_total - previous_total

                if previous_total != 0:

                    change_percentage = (
                        change / previous_total
                    ) * 100

                else:
                    change_percentage = None

            comparison_table.append({
                "Year": item["_id"],
                "Total Offenses": current_total,

                "Change from Previous Year": (
                    "N/A"
                    if change is None
                    else f"{change:+,}"
                ),

                "Percentage Change": (
                    "N/A"
                    if change_percentage is None
                    else f"{change_percentage:+.2f}%"
                )
            })

        if comparison_table:

            st.dataframe(
                pd.DataFrame(comparison_table),
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No comparison data available.")


        if len(comparison_table) > 1:

            comparison_chart = [
                {
                    "Year": str(item["Year"]),
                    "Percentage Change": (
                        None
                        if item["Percentage Change"] == "N/A"
                        else float(
                            item["Percentage Change"]
                            .replace("%", "")
                            .replace("+", "")
                        )
                    )
                }
                for item in comparison_table
            ]

            st.subheader(
                "7. Year-over-Year Percentage Change"
            )

            st.bar_chart(
                comparison_chart,
                x="Year",
                y="Percentage Change"
            )


    with tab2:

        st.header("Crime Types Search")

        st.write(
            "Search and analyze specific crime types "
            "using the Ohio crime database."
        )

        st.info(
            "Choose your filters below to find crime records "
            "by category, subcategory, year, and month."
        )

        # Search filters
        col1, col2 = st.columns(2)

        with col1:

            search_category = st.selectbox(
                "Crime Category",
                ["All Categories"] + categories,
                key="search_category"
            )

            search_text = st.text_input(
                "Crime Subcategory",
                placeholder="Example: Theft, Other, Assault",
                key="search_text"
            )

        with col2:

            search_year = st.selectbox(
                "Year",
                ["All Years"] + years,
                key="search_year"
            )

            months = [
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
                "July",
                "August",
                "September",
                "October",
                "November",
                "December"
            ]

            search_month = st.selectbox(
                "Month",
                ["All Months"] + months,
                key="search_month"
            )


        st.divider()


        # Search button
        if st.button(
            "🔎 Search Crime Types",
            type="primary",
            use_container_width=True
        ):

            with st.spinner("Searching crime records in MongoDB..."):

                results = search_crime_types(
                    selected_category=(
                        None
                        if search_category == "All Categories"
                        else search_category
                    ),

                    search_text=search_text,

                    selected_year=(
                        None
                        if search_year == "All Years"
                        else search_year
                    ),

                    selected_month=(
                        None
                        if search_month == "All Months"
                        else search_month
                    )
                )

            # Display results
            if results:

                st.success(
                    f"Found {len(results):,} matching crime types."
                )

                results_df = pd.DataFrame(results)

                # Total matching offenses
                matching_offenses = results_df[
                    "Total Offenses"
                ].sum()

                # Average crime rate across returned groups,
                # weighted by the number of offenses
                weighted_rate = (
                    (
                        results_df["Average Crime Rate"]
                        * results_df["Total Offenses"]
                    ).sum() / matching_offenses
                    if matching_offenses > 0
                    else 0
                )

                metric1, metric2 = st.columns(2)

                metric1.metric(
                    "Total Matching Offenses",
                    f"{matching_offenses:,.0f}"
                )

                metric2.metric(
                    "Matching Crime Types",
                    len(results_df)
                )


                # Results table
                st.subheader("Search Results")

                st.dataframe(
                    results_df,
                    use_container_width=True,
                    hide_index=True
                )


                # Crime type chart
                st.subheader(
                    "Offenses by Crime Subcategory"
                )

                chart_df = results_df[
                    [
                        "Crime Sub Category",
                        "Total Offenses"
                    ]
                ].copy()

                st.bar_chart(
                    chart_df,
                    x="Crime Sub Category",
                    y="Total Offenses"
                )


                # Average crime rate
                st.subheader("Crime Rate Summary")

                st.metric(
                    "Offense-weighted Average Crime Rate per 100,000",
                    f"{weighted_rate:.2f}"
                )

            else:

                st.warning(
                    "No matching crime types were found. "
                    "Please try different search filters."
                )

        else:

            st.caption(
                "Search results will appear here after you click "
                "'Search Crime Types'."
            )


    st.sidebar.divider()

    st.sidebar.caption(
        "Ohio Crime Statistics Dashboard"
    )

    st.sidebar.caption(
        "Powered by Python, Streamlit, and MongoDB Atlas."
    )


except Exception as error:

    st.error(
        f"Could not load dashboard data: {error}"
    )
