


import os                                                              # tool for creating folders
import pandas as pd                                                    # tool for working with tables
from metrics import summarize_shots                                    # reuse the calculation from Phase 4
df = pd.read_json("data/raw/match_18245.json")                         # open the saved match file
summary = summarize_shots(df).round(2).reset_index()                   # calculate the results and turn the team names into a normal column
os.makedirs("data/processed", exist_ok=True)                           # create the processed folder if it doesn't exist
summary.to_parquet("data/processed/shot_summary_18245.parquet")        # save the results as a Parquet file
print("Saved results:")                                                # print a message
print(pd.read_parquet("data/processed/shot_summary_18245.parquet"))    # read the file back to confirm it saved correctly