# advanced-database-project
Project of what i learnt in Advanced Database Security class


# Ohio Crime Statistics Dashboard

## 1. Introduction

For this project, I developed an interactive dashboard to explore crime statistics in Ohio. I wanted to understand how crime changes over time, which crime categories have the highest number of offenses, and how crime patterns differ from one year to another.

I used MongoDB to store and analyze the data and Streamlit to display the results. The dashboard allows users to explore crime statistics through charts, tables, and interactive filters.

## 2. Dataset

I used a crime statistics dataset published by the Ohio Office of Criminal Justice Services.

The dataset contains 6,700 records covering the years 2016 through 2025. Each record includes information such as:

- Year and month
- Crime category and subcategory
- NIBRS description
- Crime rate per 100,000 people
- Total number of offenses
- Population used to calculate the crime rate

The dataset provides information that can be used to compare crime statistics across different years and categories.

## 3. Technologies Used

| Technology | How I used it |
|---|---|
| Python | Main programming language for the project. |
| MongoDB Atlas | Stores and manages the crime statistics data. |
| PyMongo | Connects Python to MongoDB and runs database queries. |
| Streamlit | Builds the interactive dashboard. |
| MongoDB Aggregation | Calculates totals and summarizes crime statistics. |
| MongoDB Indexes | Improves the efficiency of database searches. |

## 4. Database Organization

I created a MongoDB database named `ohio_crime` and stored the dataset in a collection called `crime_records`.

The dashboard retrieves information from this collection and uses MongoDB aggregation pipelines to calculate offense totals by year, month, and crime category.

This allows MongoDB to perform the main data calculations instead of loading the entire dataset into Python.

## 5. Dashboard Features

The dashboard is organized into two main tabs: **Overview** and **Crime Types Search**.

### 5.1 Overview Tab

The Overview tab provides a summary and analysis of Ohio crime statistics. It includes the following features:

1. **Overview:** Displays the total number of offenses, crime categories, and years covered.
2. **Offenses by Crime Category:** Compares the total offenses across different crime categories.
3. **Offenses by Year:** Shows how the number of offenses changes over time.
4. **Offenses by Month:** Displays the distribution of offenses across months.
5. **Crime Statistics by Year:** Presents yearly offense totals in a table.
6. **Crime Category Statistics:** Shows the total offenses for each crime category.
7. **Year-over-Year Crime Comparison:** Compares each year's total offenses with the previous year.
8. **Year-over-Year Percentage Change:** Displays the percentage increase or decrease from one year to the next.

### 5.2 Crime Types Search Tab

The Crime Types Search tab allows users to search for and analyze specific crime types in the database. It includes the following features:

1. **Crime Category Filter:** Allows users to select a specific crime category or search across all categories.
2. **Crime Subcategory Search:** Allows users to enter a crime subcategory, such as Theft or Other.
3. **Year Filter:** Allows users to limit search results to a specific year.
4. **Month Filter:** Allows users to limit search results to a specific month.
5. **Search Results:** Displays matching crime types and their total offenses.
6. **Total Matching Offenses:** Calculates and displays the total offenses for the matching results.
7. **Crime Subcategory Chart:** Visualizes the total offenses for each matching crime subcategory.
8. **Crime Rate Summary:** Displays an offense-weighted average crime rate per 100,000 people for the matching results.

### 5.3 Dashboard Filters

The Overview tab includes sidebar filters that allow users to select a specific year, a crime category, or both. The charts and tables update based on the selected filters.

The Crime Types Search tab provides its own category, subcategory, year, and month filters. Users can combine these filters to find specific crime records and analyze the matching results.

Overall, these features make the dashboard more interactive and allow users to explore Ohio crime statistics through visualizations, comparisons, and database searches.

## 6. Database Indexing and Optimization

I also worked on improving the performance of database searches by creating MongoDB indexes.

Before creating the indexes, MongoDB examined all 6,700 documents when performing each of the three test searches. This meant that the database had to scan the entire collection.

I created two additional indexes:

- `idx_crime_category`: An index on the Crime Category field.
- `idx_year_category`: A compound index on the Year and Crime Category fields.

I then ran the same queries again and compared the execution statistics before and after indexing.

### Performance Comparison

| Search | Before Indexing | After Indexing |
|---|---:|---:|
| Search by Year | 6,700 documents | 657 documents |
| Search by Crime Category | 6,700 documents | 1,676 documents |
| Search by Year and Category | 6,700 documents | 163 documents |

The results showed that:

- Searching by year reduced the number of documents examined by approximately 90.2%.
- Searching by crime category reduced the number by approximately 75%.
- Searching by year and category reduced the number by approximately 97.6%.

These results showed me that choosing appropriate indexes can make database searches more efficient.

I also organized my aggregation pipelines to apply filtering with `$match` before grouping and sorting. This helps reduce the number of records processed by later stages when filters are selected.

## 7. Project Structure

The project files are organized into folders to make the code easier to manage.

```text
advanced-database-project/
│
├── app/
│   └── streamlit_app.py
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   ├── import_data.py
│   ├── queries.py
│   ├── performance.py
│   └── create_indexes.py
│
├── data/
│   └── ohio_crime_statistics.csv.csv
│
├── reports/
│   └── Project_Report.pdf
│
├── .gitignore
├── README.md
└── requirements.txt
```

The `app` folder contains the Streamlit dashboard. The `database` folder contains the code for connecting to MongoDB, importing data, running queries, measuring performance, and creating indexes. The `data` folder contains the original dataset.

## 8. How to Run the Project

### Step 1: Create a virtual environment

Open a terminal in the main project folder and run:

```cmd
python -m venv .venv
```

Activate it:

```cmd
.venv\Scripts\activate
```

### Step 2: Install the required packages

```cmd
pip install -r requirements.txt
```

### Step 3: Configure MongoDB credentials

Set your MongoDB Atlas username and password in the terminal:

```cmd
set "MONGODB_USERNAME=YOUR_MONGODB_USERNAME"
set "MONGODB_PASSWORD=YOUR_MONGODB_PASSWORD"
```

Replace the placeholders with your own credentials. Do not publish your actual password.

### Step 4: Start the dashboard

From the main project folder, run:

```cmd
set PYTHONPATH=%CD%
streamlit run app\streamlit_app.py
```

Streamlit will start the application and provide a local web address where the dashboard can be opened.

### Step 5: Test database performance

To measure query performance, run:

```cmd
python -m database.performance
```

To create the indexes used in the performance test, run:

```cmd
python -m database.create_indexes
```

These commands require a working MongoDB connection. The indexes are already created in the project database, so you do not need to recreate them every time you start the dashboard.

## 9. Results and Observations

After importing the dataset into MongoDB, I was able to analyze 6,700 records representing a total of 7,101,588 offenses across four crime categories.

The dashboard makes it easier to compare crime categories and examine changes over the ten years covered by the dataset.

The indexing experiment also demonstrated that MongoDB can examine fewer documents when appropriate indexes are available. The combined year and category search showed the largest reduction in documents examined in my tests.

These results describe the data available in the dataset and do not necessarily explain the reasons behind changes in crime statistics. The 2025 figures should also be checked against the source's reporting period before being compared with complete years.

## 10. Conclusion

Working on this project helped me understand how MongoDB can be used to store and analyze real-world data. I gained experience using MongoDB aggregation pipelines, connecting Python to MongoDB with PyMongo, and building an interactive dashboard with Streamlit.

I also learned why database indexing is important and how to use query execution statistics to compare performance before and after optimization.

Overall, this project gave me practical experience with database management, data analysis, query optimization, and data visualization.
