-- Climat mensuel -> climat annuel regional.
-- Etape 1 : par point et par annee (temp = moyenne, pluie = somme des mois).
-- Etape 2 : moyenne entre les 5 points -> une ligne par annee.
CREATE OR REPLACE TABLE `your-project-id.cmr_cocoa.annual_climate` AS
WITH by_point AS (
  SELECT
    point,
    year,
    AVG(t2m)             AS temp,          -- moyenne annuelle de la temperature
    SUM(precip_mm_month) AS rain           -- cumul annuel de pluie (mm)
  FROM `your-project-id.cmr_cocoa.climate_monthly`
  GROUP BY point, year
)
SELECT
  year,
  ROUND(AVG(temp), 2) AS temp,
  ROUND(AVG(rain), 0) AS rain
FROM by_point
GROUP BY year
ORDER BY year;
