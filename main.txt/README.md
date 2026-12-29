# Hospital Patient Analytics Using Big Data Technologies

A Big Data Analytics project that processes and analyzes hospital patient records using **Python, Hadoop HDFS, Apache Spark, Apache Hive, and Power BI**. The project demonstrates a data pipeline from raw data preparation to distributed processing, SQL-based analysis, and interactive dashboard reporting.

---

## 1. Project Overview

Hospitals generate large amounts of patient-related data, including admission details, diseases, departments, treatment costs, and discharge information.

The objective of this project is to organize and analyze hospital patient data to identify useful patterns and generate insights that can support hospital management and operational decision-making.

The project uses a Big Data workflow to clean, store, process, query, and visualize patient records.

## 2. Problem Statement

Hospital data is often stored in separate files and systems, making it difficult to analyze patient admissions, department performance, treatment costs, and patient status efficiently.

This project addresses the problem by implementing a Big Data pipeline that:

- Cleans and prepares hospital patient records.
- Stores processed data in Hadoop Distributed File System (HDFS).
- Performs distributed data processing using Apache PySpark.
- Executes analytical queries using Apache Hive.
- Presents meaningful insights through an interactive Power BI dashboard.

## 3. Project Objectives

- Analyze hospital patient admission records.
- Identify the number of patients across departments and cities.
- Analyze diseases and admission types.
- Calculate department-wise treatment revenue.
- Study monthly and yearly admission trends.
- Analyze patient status and length of stay.
- Create an interactive dashboard for reporting and decision-making.

## 4. Dataset Information

| Dataset property | Description |
|---|---|
| Dataset name | Hospital Patient Analytics |
| Total records | 10,000 |
| Total attributes | 20 |
| Data period | 2025–2026 |
| Departments | 8 |
| File format | CSV |
| Processed file | `hospital_patients_cleaned.csv` |

### Dataset attributes

| Attribute | Description |
|---|---|
| Patient_ID | Unique patient identifier |
| Patient_Name | Patient name |
| Age | Patient age |
| Gender | Patient gender |
| Blood_Group | Patient blood group |
| City | Patient's city |
| Admission_Date | Date of hospital admission |
| Discharge_Date | Date of discharge |
| Department | Hospital department |
| Disease | Diagnosed disease |
| Doctor_Name | Treating doctor's name |
| Admission_Type | Emergency or regular admission |
| Room_Type | Type of room allocated |
| Treatment_Cost | Cost of treatment |
| Bed_ID | Assigned bed identifier |
| Patient_Status | Admitted or discharged |
| Length_of_Stay | Number of days in hospital |
| Admission_Month | Month of admission |
| Admission_Year | Year of admission |
| Age_Group | Categorized patient age group |

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data preparation and cleaning |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Hadoop HDFS | Distributed data storage |
| Apache PySpark | Distributed data processing |
| Apache Hive | SQL-based data analysis |
| HiveServer2 | JDBC connection for Hive |
| Beeline | Execute Hive SQL commands |
| Power BI | Dashboard and visualization |
| DAX | KPI calculations |

## 6. Project Architecture and Workflow

```text
          Raw Hospital Dataset
                   |
                   v
          Python + Pandas
          Data Cleaning
                   |
                   v
        Cleaned CSV Dataset
                   |
                   v
             Hadoop HDFS
          Distributed Storage
                   |
                   v
            Apache PySpark
       Data Processing & Analysis
                   |
                   v
              Apache Hive
          SQL-Based Analytics
                   |
                   v
            Power BI Desktop
          Dashboard & Reporting
                   |
                   v
             Final Insights
```

## 7. Project Folder Structure

```text
hospital_patient_analysis/
│
├── dataset/
│   └── hospital_patients_cleaned.csv
│
├── hadoop/
│
├── hive/
│   ├── 01_patient_analysis.sql
│   ├── 02_department_analysis.sql
│   ├── 03_disease_analysis.sql
│   ├── 04_monthly_admissions.sql
│   └── 05_revenue_analysis.sql
│
├── notebooks/
│
├── powerbi/
│   └── hospital_dashboard.pbix
│
├── pyspark/
│
├── src/
│
└── README.md
```

*The folder structure above is a suggested documentation layout. Keep only the folders and filenames that actually exist in your GitHub repository.*

## 8. Implementation and Commands

### Step 1: Python — Data Preparation

Python and Pandas are used to read, inspect, clean, and prepare the hospital dataset.

Example commands for inspecting the dataset:

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../dataset/hospital_patients_cleaned.csv")

# Display first five records
print(df.head())

# Check dataset dimensions
print(df.shape)

# Check column names and data types
print(df.info())

# Check missing values
print(df.isnull().sum())

# Generate statistical summary
print(df.describe())
```

Save the processed dataset:

```python
df.to_csv(
    "../dataset/hospital_patients_cleaned.csv",
    index=False
)
```

### Step 2: Hadoop — HDFS Storage

Hadoop HDFS is used to store the cleaned CSV file.

**Start Hadoop services:**

```bash
start-dfs.sh
start-yarn.sh
```

**Create the HDFS input directory:**

```bash
hdfs dfs -mkdir -p /hospital/input
```

**Upload the cleaned dataset:**

```bash
hdfs dfs -put dataset/hospital_patients_cleaned.csv /hospital/input/
```

**Verify the uploaded file:**

```bash
hdfs dfs -ls /hospital/input
```

**View the CSV header:**

```bash
hdfs dfs -cat /hospital/input/hospital_patients_cleaned.csv | head -1
```

**Count the file lines:**

```bash
hdfs dfs -cat /hospital/input/hospital_patients_cleaned.csv | wc -l
```

### Step 3: Apache PySpark — Data Processing

PySpark is used for distributed data processing and analytical operations.

Example PySpark commands:

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    count, sum, avg, col
)

spark = SparkSession.builder \
    .appName("HospitalPatientAnalytics") \
    .getOrCreate()

# Read cleaned data from HDFS
df = spark.read.csv(
    "hdfs://localhost:9000/hospital/input/hospital_patients_cleaned.csv",
    header=True,
    inferSchema=True
)

# Display records
df.show(5)

# Display schema
df.printSchema()

# Total patient records
df.select(count("*").alias("total_patients")).show()

# Department-wise patient count
df.groupBy("Department") \
    .agg(count("*").alias("total_patients")) \
    .show()

# Department-wise treatment revenue
df.groupBy("Department") \
    .agg(sum("Treatment_Cost").alias("total_revenue")) \
    .show()

# Average treatment cost
df.select(avg("Treatment_Cost").alias("average_cost")).show()

spark.stop()
```

*This is a representative PySpark example using the project schema. Match the code and execution command to the actual scripts in your repository.*

### Step 4: Apache Hive — SQL Analytics

Apache Hive is used to query the hospital dataset using HiveQL.

**Start Hive Metastore:**

```bash
hive --service metastore
```

**Start HiveServer2:**

```bash
hiveserver2
```

**Connect through Beeline:**

```bash
beeline -u jdbc:hive2://localhost:10000/default
```

The JDBC connection may initially connect to the `default` database. The project data and analysis are stored in the dedicated database **`hospital_analytics`**.

#### 4.1 Create the project database

```sql
CREATE DATABASE IF NOT EXISTS hospital_analytics;

USE hospital_analytics;
```

#### 4.2 Create the hospital patient table

```sql
CREATE TABLE IF NOT EXISTS hospital_patients (
    Patient_ID INT,
    Patient_Name STRING,
    Age INT,
    Gender STRING,
    Blood_Group STRING,
    City STRING,
    Admission_Date DATE,
    Discharge_Date DATE,
    Department STRING,
    Disease STRING,
    Doctor_Name STRING,
    Admission_Type STRING,
    Room_Type STRING,
    Treatment_Cost DOUBLE,
    Bed_ID STRING,
    Patient_Status STRING,
    Length_of_Stay INT,
    Admission_Month STRING,
    Admission_Year INT,
    Age_Group STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
TBLPROPERTIES (
    'skip.header.line.count'='1'
);
```

#### 4.3 Load data from HDFS

```sql
LOAD DATA INPATH
'/hospital/input/hospital_patients_cleaned.csv'
INTO TABLE hospital_patients;
```

#### 4.4 Verify the database and table

```sql
SHOW DATABASES;

USE hospital_analytics;

SHOW TABLES;

DESCRIBE hospital_patients;
```

#### 4.5 Display sample records

```sql
SELECT *
FROM hospital_patients
LIMIT 10;
```

#### 4.6 Total number of patients

```sql
SELECT
    COUNT(*) AS total_patients
FROM hospital_patients;
```

#### 4.7 Check patient ID data quality

```sql
SELECT
    COUNT(*) AS total_records,
    COUNT(Patient_ID) AS valid_patient_ids,
    COUNT(*) - COUNT(Patient_ID) AS null_patient_ids
FROM hospital_patients;
```

#### 4.8 Department-wise patient analysis

```sql
SELECT
    Department,
    COUNT(*) AS total_patients
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY Department
ORDER BY total_patients DESC;
```

#### 4.9 Disease-wise patient analysis

```sql
SELECT
    Disease,
    COUNT(*) AS total_patients
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY Disease
ORDER BY total_patients DESC;
```

#### 4.10 Monthly admission analysis

```sql
SELECT
    Admission_Year,
    Admission_Month,
    COUNT(*) AS total_admissions
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY Admission_Year, Admission_Month
ORDER BY Admission_Year, Admission_Month;
```

#### 4.11 Department-wise treatment revenue

```sql
SELECT
    Department,
    SUM(Treatment_Cost) AS total_revenue,
    AVG(Treatment_Cost) AS average_treatment_cost
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY Department
ORDER BY total_revenue DESC;
```

#### 4.12 Patient status analysis

```sql
SELECT
    Patient_Status,
    COUNT(*) AS total_patients
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY Patient_Status;
```

#### 4.13 Admission type analysis

```sql
SELECT
    Admission_Type,
    COUNT(*) AS total_patients
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY Admission_Type;
```

#### 4.14 City-wise patient analysis

```sql
SELECT
    City,
    COUNT(*) AS total_patients
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY City
ORDER BY total_patients DESC;
```

#### 4.15 Age-group analysis

```sql
SELECT
    Age_Group,
    COUNT(*) AS total_patients
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY Age_Group
ORDER BY total_patients DESC;
```

#### 4.16 Average length of stay

```sql
SELECT
    AVG(Length_of_Stay) AS average_length_of_stay
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
  AND Length_of_Stay IS NOT NULL;
```

#### 4.17 Export disease analysis to HDFS

```sql
INSERT OVERWRITE DIRECTORY
'/user/dell/hospital_exports/disease_analysis'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
SELECT
    Disease,
    COUNT(*) AS total_patients
FROM hospital_patients
WHERE Patient_ID IS NOT NULL
GROUP BY Disease
ORDER BY total_patients DESC;
```

Verify the exported result in the Linux terminal:

```bash
hdfs dfs -ls /user/dell/hospital_exports/disease_analysis

hdfs dfs -cat /user/dell/hospital_exports/disease_analysis/000000_0
```

**Important:** The export query creates a headerless result by default. If a header row appears in an exported file, verify whether it came from the source data or an earlier export process before using it in a dashboard.

### Running Hive SQL files from the terminal

Save your queries in `.sql` files inside the `hive/` folder.

For example:

```bash
beeline -u jdbc:hive2://localhost:10000/default \
-f hive/01_patient_analysis.sql
```

For every SQL file, include the database selection at the beginning:

```sql
USE hospital_analytics;
```

This ensures that the queries run against the project database rather than relying on the default database.

## 9. Power BI — Dashboard Development

Power BI is used to create an interactive dashboard from the analyzed hospital data.

### Dashboard KPIs

The dashboard includes key performance indicators such as:

- Total Patients
- Total Treatment Revenue
- Average Length of Stay
- Admitted Patients
- Discharged Patients

### Example DAX Measures

Replace `HospitalTable` with the actual table name imported into Power BI.

**Total Patients**

```dax
Total Patients =
DISTINCTCOUNT(HospitalTable[Patient_ID])
```

**Total Treatment Revenue**

```dax
Total Treatment Revenue =
SUM(HospitalTable[Treatment_Cost])
```

**Average Length of Stay**

```dax
Average Length of Stay =
AVERAGE(HospitalTable[Length_of_Stay])
```

**Admitted Patients**

```dax
Admitted Patients =
CALCULATE(
    COUNTROWS(HospitalTable),
    HospitalTable[Patient_Status] = "Admitted"
)
```

**Discharged Patients**

```dax
Discharged Patients =
CALCULATE(
    COUNTROWS(HospitalTable),
    HospitalTable[Patient_Status] = "Discharged"
)
```

### Dashboard Visualizations

The dashboard is designed to show:

1. Monthly patient admissions — admission trends over time.
2. Department-wise revenue — treatment revenue generated by each department.
3. Patient status distribution — admitted and discharged patients.
4. Admission type distribution — emergency and regular admissions.
5. City-wise patient distribution — patient counts across cities.
6. Age-group analysis — patient distribution by age category.

## 10. Key Project Findings

The following are the figures reported during the project analysis. They should be treated as dataset-derived results and checked against the final dashboard before publication.

| Metric | Reported result |
|---|---:|
| Total patient records | 10,000 |
| Admitted patients | 2,071 |
| Discharged patients | 7,929 |
| Total treatment revenue | ₹52.20 Crores |
| Average treatment cost | ₹52,204 |
| Average length of stay | 8.1 days |
| Emergency admissions | 5,079 |
| Regular admissions | 4,921 |
| Elderly patients | 2,775 |
| Children | 2,038 |

### Department revenue highlights

| Department | Reported revenue |
|---|---:|
| Orthopedics | ₹6.74 Crores |
| Gynecology | ₹6.66 Crores |
| Pediatrics | ₹6.65 Crores |

Additional observations:

- August 2026 showed the highest monthly admission spike in the analysis.
- Emergency admissions represented approximately 50.8% of the records.
- Orthopedics had the highest reported department revenue.

## 11. Challenges Faced

- Handling missing and inconsistent values in patient records.
- Preparing the CSV file for distributed storage.
- Uploading and verifying data in HDFS.
- Configuring Hadoop, Hive Metastore, and HiveServer2.
- Creating the Hive database and table with the correct schema.
- Executing Hive queries and exporting analytical results.
- Connecting analytical outputs to Power BI for visualization.

## 12. Future Enhancements

- Implement real-time patient data processing using Apache Kafka.
- Develop machine learning models for patient readmission prediction.
- Build predictive models for hospital resource planning.
- Introduce automated bed availability monitoring.
- Create automated reports for hospital administrators.

## 13. Conclusion

The Hospital Patient Analytics project demonstrates how Big Data technologies can be used to process and analyze hospital patient records.

Python and Pandas prepare the data, Hadoop HDFS stores it, Apache PySpark supports distributed processing, Hive performs SQL-based analysis, and Power BI presents the results through an interactive dashboard.

The project provides insights into patient admissions, department revenue, disease distribution, patient status, and hospital trends.

## 14. Author

**Samiksha Deshmukh**

Big Data Analytics Project

Technologies: Python | Hadoop | PySpark | Hive | Power BI

---

*Note: This README documents the project workflow and example analytical queries. Ensure that the final repository contains the corresponding scripts, SQL files, dashboard, and dataset. Do not upload identifiable or confidential patient information. If the dataset is synthetic, clearly identify it as simulated data.*