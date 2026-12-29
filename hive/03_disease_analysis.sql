-- Disease-wise patient analysis

SELECT
    Disease,
    COUNT(*) AS total_patients
FROM hospital_patients
GROUP BY Disease
ORDER BY total_patients DESC;