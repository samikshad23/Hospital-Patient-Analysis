-- Department-wise patient count

SELECT
    Department,
    COUNT(*) AS total_patients
FROM hospital_patients
GROUP BY Department
ORDER BY total_patients DESC;
