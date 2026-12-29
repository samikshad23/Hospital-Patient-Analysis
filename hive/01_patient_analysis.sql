-- Total number of patients
SELECT COUNT(*) AS total_patients
FROM hospital_patients;

-- Total discharged patients
SELECT COUNT(*) AS discharged_patients
FROM hospital_patients
WHERE Patient_Status = 'Discharged';

-- Patients currently admitted
SELECT COUNT(*) AS admitted_patients
FROM hospital_patients
WHERE Patient_Status = 'Admitted';