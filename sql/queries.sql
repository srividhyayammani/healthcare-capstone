-- Healthcare analytics queries (SQLite)
-- Run setup_database.py first to create healthcare.db and the visits table.

-- Monthly visit volume
SELECT strftime('%Y-%m', visit_date) AS month, COUNT(*) AS visits
FROM visits
GROUP BY month
ORDER BY month;

-- Top 10 diagnoses
SELECT diag_desc, COUNT(*) AS visit_count
FROM visits
GROUP BY diag_desc
ORDER BY visit_count DESC
LIMIT 10;

-- Average and total cost by department
SELECT dept, AVG(cost) AS average_cost, SUM(cost) AS total_cost
FROM visits
GROUP BY dept
ORDER BY total_cost DESC;

-- Overall 30-day readmission rate
SELECT AVG(readmitted_30d * 1.0) AS readmission_rate
FROM visits;

-- Readmission rate by age group
WITH age_groups AS (
    SELECT *,
        CASE
            WHEN age < 18 THEN '0-17'
            WHEN age BETWEEN 18 AND 34 THEN '18-34'
            WHEN age BETWEEN 35 AND 50 THEN '35-50'
            WHEN age BETWEEN 51 AND 65 THEN '51-65'
            ELSE '66+'
        END AS age_group
    FROM visits
)
SELECT age_group, AVG(readmitted_30d * 1.0) AS readmission_rate
FROM age_groups
GROUP BY age_group
ORDER BY age_group;

-- Top patients by total recorded cost (use only de-identified data)
SELECT patient_id, COUNT(*) AS visits, SUM(cost) AS total_cost
FROM visits
GROUP BY patient_id
ORDER BY total_cost DESC
LIMIT 20;
