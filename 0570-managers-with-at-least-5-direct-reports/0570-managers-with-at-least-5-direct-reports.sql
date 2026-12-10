# Write your MySQL query statement below
SELECT
    m.name
FROM Employee m
WHERE m.id IN (
    SELECT managerId
    FROM Employee
    GROUP BY managerId
    HAVING COUNT(*) >= 5
);