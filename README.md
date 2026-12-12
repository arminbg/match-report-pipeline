# Champions League 2018 Final: Shot and xG Pipeline

## Question

How did the two teams' shots and chance quality compare?

## Data

StatsBomb open data (free). Match ID 18245: Real Madrid vs Liverpool, the 2018 Champions League final.

## What the project does

1. Downloads every event in the match (`download.py`).
2. Checks that the data has the columns needed (`validate.py`, tested in `test_validate.py`).
3. Counts the shots and adds up the xG for each team (`metrics.py`, tested in `test_metrics.py`).
4. Saves the results as a Parquet file (`save_results.py`).
5. Uploads the results to Azure Blob Storage (`upload.py`).
6. Draws the chart (`chart.py`).

## Results

| Team        | Shots | Total xG |
| ----------- | ----- | -------- |
| Liverpool   | 14    | 1.43     |
| Real Madrid | 14    | 1.68     |

Both teams took 14 shots, but Real Madrid's shots added up to a higher xG, so their chances were slightly better on average.

## How to run

1. Install the libraries:
   `python -m pip install statsbombpy pandas pyarrow azure-storage-blob matplotlib pytest`
2. Run the files in this order: `download.py`, `validate.py`, `metrics.py`, `save_results.py`, `upload.py`, `chart.py`.
3. For the upload, set an environment variable called `AZURE_STORAGE_CONNECTION_STRING` with your storage account's connection string. Never put it in the code.
4. Run the tests with `python -m pytest`.
