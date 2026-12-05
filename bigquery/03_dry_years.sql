-- Les annees seches produisent-elles moins de cacao ?
-- On prend le quart le plus sec (pluie dans le 1er quartile) et on compare
-- la production moyenne avec celle des autres annees.
WITH ranked AS (
  SELECT
    year, rain, cocoa_tonnes,
    -- seuil = 25e centile de la pluie sur la periode
    PERCENTILE_CONT(rain, 0.25) OVER () AS dry_threshold
  FROM `your-project-id.cmr_cocoa.climate_cocoa`
)
SELECT
  IF(rain <= dry_threshold, 'annees seches', 'autres annees') AS groupe,
  COUNT(*)                        AS n_years,
  ROUND(AVG(cocoa_tonnes), 0)     AS avg_production_t
FROM ranked
GROUP BY groupe
ORDER BY groupe;
