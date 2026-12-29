-- Department-wise treatment revenue

SELECT
    Department,
    SUM(Treatment_Cost) AS total_revenue,
    AVG(Treatment_Cost) AS average_cost
FROM hospital_patients
GROUP BY Department
ORDER BY total_revenue DESC;