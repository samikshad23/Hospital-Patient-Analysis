
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    count,
    avg,
    desc
)

# Step 1: Create Spark Session
spark = SparkSession.builder \
    .appName("HospitalPatientAnalysis") \
    .master("local[*]") \
    .getOrCreate()

print("Spark Session Created Successfully!")

# Step 2: Load data from HDFS
df = spark.read.csv(
    "hdfs://localhost:9000/hospital/input/hospital_patients_cleaned.csv",
    header=True,
    inferSchema=True
)

# Step 3: Display data
print("First 5 Records:")
df.show(5)

# Step 4: Check schema
print("Dataset Schema:")
df.printSchema()

# Analysis 1: Total Patients
print("Total Patients:", df.count())

# Analysis 2: Department-wise Patient Count
department_analysis = df.groupBy(
    "Department"
).agg(
    count("Patient_ID").alias("Total_Patients")
)

print("Department-wise Analysis:")
department_analysis.show()

# Analysis 3: Disease-wise Patient Count
disease_analysis = df.groupBy(
    "Disease"
).agg(
    count("Patient_ID").alias("Total_Patients")
).orderBy(desc("Total_Patients"))

print("Disease-wise Analysis:")
disease_analysis.show()

# Analysis 4: Monthly Patient Admissions
monthly_analysis = df.groupBy(
    "Admission_Year",
    "Admission_Month"
).agg(
    count("Patient_ID").alias("Total_Admissions")
).orderBy(
    "Admission_Year",
    "Admission_Month"
)

print("Monthly Admissions:")
monthly_analysis.show()

# Analysis 5: Average Treatment Cost
print("Average Treatment Cost:")

df.select(
    avg("Treatment_Cost").alias("Average_Treatment_Cost")
).show()

# Analysis 6: Average Length of Stay
print("Average Length of Stay:")

df.select(
    avg("Length_of_Stay").alias("Average_Stay_Days")
).show()

# Analysis 7: Currently Admitted Patients
admitted_count = df.filter(
    col("Patient_Status") == "Admitted"
).count()

print("Currently Admitted Patients:", admitted_count)

# Step 5: Save analysis results
department_analysis.write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/department_analysis")

disease_analysis.write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/disease_analysis")

monthly_analysis.write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/monthly_analysis")

print("All Analysis Results Saved Successfully!")

# Step 6: Stop Spark
spark.stop()
