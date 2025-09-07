#!/usr/bin/env bash
set -euo pipefail
echo "Seeding some quick demo data..."
curl -s http://localhost:8000/ingest -H 'Content-Type: application/json' -d '{
  "site_id":"seed",
  "flow_lps":2.4,"ph":7.0,"turbidity_ntu":22,"tank_level_pct":55,"rainfall_mm":1.2
}' | jq . || true
