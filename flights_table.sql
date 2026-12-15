-- Checking FLIGHT_PRICES table to see if data was uploaded succesfully
USE WAREHOUSE FLIGHTS_WH;
USE DATABASE FLIGHTS_DB;
USE SCHEMA FLIGHTS;
SELECT *
FROM FLIGHT_PRICES;

-- See cheapest flight for each departure-arrival combination
CREATE OR REPLACE VIEW cheapest_flight AS
SELECT CONCAT(DEPARTURE, '-',ARRIVAL) AS path, MIN(PRICE) AS Price
FROM FLIGHT_PRICES
GROUP BY path

SELECT * 
FROM cheapest_flight