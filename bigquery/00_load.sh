#!/usr/bin/env bash
# Charge les deux sources dans BigQuery.
# Le climat est d'abord telecharge avec python/01_fetch_data.py (BigQuery
# ne peut pas appeler l'API NASA directement) ; ensuite on charge les CSV.
set -euo pipefail
PROJECT="your-project-id"
DATASET="cmr_cocoa"

bq --location=US mk -d --description "Climat et cacao Cameroun" "${PROJECT}:${DATASET}" || true

# Climat mensuel (5 points, 2005-2023)
bq load --source_format=CSV --skip_leading_rows=1 --autodetect \
  "${PROJECT}:${DATASET}.climate_monthly" data/nasa_power_monthly.csv

# Production annuelle de cacao
bq load --source_format=CSV --skip_leading_rows=1 --autodetect \
  "${PROJECT}:${DATASET}.cocoa_production" data/cocoa_cameroon.csv

echo "Charge : climate_monthly + cocoa_production"
