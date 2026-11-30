-- Find the warmest cups.
SELECT flavor, temperature
FROM cups
WHERE temperature >= 60
ORDER BY temperature DESC;
