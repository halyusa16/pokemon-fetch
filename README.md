# pokemon-fetch

## Project Overview

This project demonstrates an ETL pipeline for Pokemon data, to help me understand better of ETL API fetching flow 🤓. The pipeline fetches Pokemon information from the PokeAPI, transforms nested JSON structures into a flat, analysis-ready format, and stores both raw and processed data locally with timestamps for tracking.

😼 made this project after getting the hype from my older brother and sister, they're actively collecting Pokemon cards!

## Project Structure

```
pokemon_pipeline/
├── data/
│   ├── raw/                       # Raw JSON files from API
│   │   └── pokemon_{id}.json
│   └── processed/                 # Transformed CSV data
│       └── pokemon_processed.csv
└── main.py                        # Pipeline script with all ETL functions
```

### Tools Used

- **Language**: Python
- **Data Storage**: JSON (raw), CSV (processed)
- **Python Libraries**:
  - `requests`: For interacting with the PokeAPI.
  - `json`: For handling raw API responses.
  - `csv`: For storing processed data.
  - `datetime`: For providing timestamp.

## Data Pipeline Architecture

### Extract (fetch_pokemon)

- The extraction layer connects to the PokeAPI (`https://pokeapi.co/api/v2/pokemon/{id}`) to retrieve Pokemon data.
- Returns raw JSON containing detailed Pokemon information including stats, types, abilities, and sprite images.
- Implements timeout handling to prevent hanging requests.

### Transform (process_pokemon)

- The transformation layer converts nested JSON into a flat, tabular structure.
- **Flattens nested objects**: Extracts stats (HP, attack, defense, etc.) from nested arrays into individual columns.
- **Normalizes arrays**: Converts types and abilities arrays into comma-separated strings for CSV compatibility.
- **Enriches data**: Adds UTC timestamp to each record for tracking when data was collected.
- The output is a dictionary with a consistent schema containing 15 fields ready for analysis.

### Load (store_raw & store_processed)

- The loading layer divided into two loading storage:
  - **Raw storage**: Load original JSON responses in `data/raw/` for data lineage and reprocessing capability.
  - **Processed storage**: Appends transformed data to `pokemon_processed.csv` for analysis and reporting.
- Automatically creates directories if they don't exist.
- CSV file supports incremental loading, and headers are written only on the first run, the next runs will append new rows.

## Pipeline Orchestration

The `run_pipeline()` function serves as the pipeline runner, coordinating the ETL stages:

1. **fetch_pokemon()**: Retrieves raw data from PokeAPI
2. **store_raw()**: Persists original JSON for data lineage
3. **process_pokemon()**: Transforms and flattens nested structures
4. **store_processed()**: Appends processed data to CSV

Each Pokemon is processed sequentially with success logging to track pipeline execution.

Example processed data:

| timestamp | id | name | height | weight | hp | attack | defense | types | abilities | sprite_url |
|-----------|----|----|--------|--------|-------|--------|---------|--------|-----------|------------|
| 2025-12-10T08:00:00 | 1 | bulbasaur | 7 | 69 | 45 | 49 | 49 | grass,poison | overgrow,chlorophyll | https://... |
| 2025-12-10T08:00:00 | 4 | charmander | 6 | 85 | 39 | 52 | 43 | fire | blaze,solar-power | https://... |
| 2025-12-10T08:00:00 | 7 | squirtle | 5 | 90 | 44 | 48 | 65 | water | torrent,rain-dish | https://... |

