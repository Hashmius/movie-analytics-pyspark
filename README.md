# 🎬 Movie Analytics using PySpark

A beginner-friendly Data Engineering project that demonstrates a simple ETL (Extract, Transform, Load) pipeline using **Pandas** and **PySpark**. The project cleans a real-world movie dataset, generates a larger dataset with one million rows, and performs distributed data analysis using Apache Spark.

---

# Project Overview

This project was created to practice the core concepts of Data Engineering and PySpark. It starts with a raw movie dataset, cleans the data using Pandas, creates a larger dataset for Spark processing, and performs analytical queries using PySpark.

The project demonstrates a complete workflow from data preparation to large-scale analysis in a simple and easy-to-understand way.

---

# Technologies Used

- Python 3
- Pandas
- PySpark
- Apache Spark
- OpenJDK 17
- VS Code
- Git & GitHub

---

# Project Structure

```text
movie-analytics-pyspark/
│
├── data/
│   ├── movies.csv
│   ├── movies_cleaned.csv
│   └── movies_large.csv
│
├── output/
│   ├── genre_stats/
│   ├── top_movies/
│   └── yearly_stats/
│
├── screenshots/
│   ├── project_structure.png
│   ├── data_cleaning.png
│   ├── large_dataset.png
│   ├── spark_analysis.png
│   └── performance_test.png
│
├── scripts/
│   ├── clean_data.py
│   ├── create_large_dataset.py
│   ├── spark_analysis.py
│   └── performance_test.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ETL Workflow

### 1. Extract

- Load the original `movies.csv` dataset.

### 2. Transform

- Remove duplicate records.
- Handle missing values.
- Clean text columns.
- Save the cleaned dataset.

### 3. Load

- Generate a dataset containing approximately 1,000,000 rows.
- Read the dataset using Apache Spark.
- Perform analytical queries.
- Save analysis results as CSV files.

---

# Features

- Data cleaning using Pandas
- Automatic CSV delimiter detection
- Missing value handling
- Duplicate removal
- Creation of a 1 million row dataset
- Data processing using PySpark
- Spark DataFrame caching
- Movie genre analysis
- Year-wise movie analysis
- Average movie score calculation
- Average runtime by genre
- Performance testing using execution time measurement

---

# Sample Analysis

The project performs the following analyses:

- Total number of movie records
- Average movie rating
- Top rated movies
- Movies grouped by genre
- Movies grouped by release year
- Average runtime for each genre

---

# Performance Test

The project also includes a simple performance test that measures:

- Dataset loading time
- Analysis execution time
- Total execution time

---

# How to Run

## Clone the repository

```bash
git clone https://github.com/Hashmius/movie-analytics-pyspark

cd movie-analytics-pyspark
```

---

## Create a virtual environment

```bash
python -m venv venv
```

Activate it.

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run the ETL Pipeline

### Clean the dataset

```bash
python scripts/clean_data.py
```

### Generate a large dataset

```bash
python scripts/create_large_dataset.py
```

### Run Spark analysis

```bash
python scripts/spark_analysis.py
```

### Measure Spark performance

```bash
python scripts/performance_test.py
```

---

# Screenshots

## Project Structure

Add:

```
screenshots/project_structure.png
```

---

## Data Cleaning

Add:

```
screenshots/data_cleaning.png
```

---

## Large Dataset Creation

Add:

```
screenshots/large_dataset.png
```

---

## Spark Analysis

Add:

```
screenshots/spark_analysis.png
```

---

## Performance Test

Add:

```
screenshots/performance_test.png
```

---

# Learning Outcomes

Through this project I practiced:

- Data cleaning using Pandas
- Building a simple ETL pipeline
- Processing large datasets using PySpark
- Using Spark DataFrames
- Performing aggregation operations
- Measuring execution time
- Organizing a Python project
- Version control using Git and GitHub

---

# Future Improvements

- Add data visualization using Matplotlib
- Store processed data in PostgreSQL
- Read data from cloud storage
- Create an automated ETL pipeline using Apache Airflow
- Deploy the project using Docker

---

# Author

**Usman Hashmi**

Aspiring Data Engineer with an interest in ETL development, PySpark, SQL, and data processing.
