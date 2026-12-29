-- Monthly patient admissions

SELECT
    YEAR(Admission_Date) AS admission_year,
    MONTH(Admission_Date) AS admission_month,
    COUNT(*) AS total_admissions
FROM hospital_patients
GROUP BY
    YEAR(Admission_Date),
    MONTH(Admission_Date)
ORDER BY
    admission_year,
    admission_month;