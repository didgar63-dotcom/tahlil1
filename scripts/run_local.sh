#!/usr/bin/env bash
set -e
echo "Starting Didgar local pipeline..."
docker compose up -d --build
sleep 6
docker compose exec app python -c "import app.db as d; d.init_tables(); print('db ready')"
docker compose exec worker bash -lc "python worker/ingest.py && python worker/preprocess.py && python worker/sentiment.py && python worker/signals.py"
echo "Done. Visit http://localhost:8080/v1/health"
