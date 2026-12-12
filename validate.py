import pandas as pd                                              # tool for reading tables

REQUIRED = ["type", "team", "player", "minute"]                  # columns this project needs
def check_events(df):                                            # function that checks a table of events
    missing = [c for c in REQUIRED if c not in df.columns]       # find any required column that is missing
    if missing:                                                  # if any are missing
        raise ValueError(f"Missing columns: {missing}")          # stop and name the missing columns
    if df.empty:                                                 # if the table has no rows
        raise ValueError("The table is empty")                   # stop with an error
    return True                                                  # everything is fine
if __name__ == "__main__":                                       # run the lines below only when this file is run directly
    df = pd.read_json("data/raw/match_18245.json")               # open the saved match file
    check_events(df)                                             # run the checker on it
    print("Check passed:", len(df), "rows")                      # print a success message