import pandas as pd                                                  # tool for working with tables
from validate import check_events                                    # reuse the checker from Phase 3
def summarize_shots(df):                                             # take a table of events and return shots and xG per team
    check_events(df)                                                 # make sure the data is valid first
    shots = df[df["type"] == "Shot"]                                 # keep only the shot rows
    return shots.groupby("team").agg(                                # group by team and calculate totals
        shots=("type", "count"),                                     # count the shots for each team
        xg=("shot_statsbomb_xg", "sum"),                             # add up the xG for each team
    )
if __name__ == "__main__":                                           # run the lines below only when this file is run directly
    df = pd.read_json("data/raw/match_18245.json")                   # open the saved match file
    print(summarize_shots(df).round(2))                              # print the results