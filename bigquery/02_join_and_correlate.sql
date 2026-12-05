-- Jointure climat x production, et mesure du lien avec CORR().
-- Une correlation proche de 0 = pas de lien ; proche de 1 (ou -1) = lien fort.

-- La table jointe (une ligne par annee, 2005-2023)
CREATE OR REPLACE TABLE `your-project-id.cmr_cocoa.climate_cocoa` AS
SELECT
  c.year,
  c.temp,
  c.rain,
  p.cocoa_tonnes
FROM `your-project-id.cmr_cocoa.annual_climate` c
JOIN `your-project-id.cmr_cocoa.cocoa_production` p USING (year)
ORDER BY year;

-- Les correlations (meme annee)
SELECT
  ROUND(CORR(rain, cocoa_tonnes), 3) AS corr_rain_production,
  ROUND(CORR(temp, cocoa_tonnes), 3) AS corr_temp_production,
  COUNT(*)                           AS n_years
FROM `your-project-id.cmr_cocoa.climate_cocoa`;

-- Correlation decalee : le climat de l'annee t vs la recolte de t+1.
SELECT
  ROUND(CORR(c.rain, p.cocoa_tonnes), 3) AS corr_rain_t_prod_tplus1,
  ROUND(CORR(c.temp, p.cocoa_tonnes), 3) AS corr_temp_t_prod_tplus1
FROM `your-project-id.cmr_cocoa.annual_climate` c
JOIN `your-project-id.cmr_cocoa.cocoa_production` p
  ON p.year = c.year + 1;
