import pandas as pd                                                # tool for reading tables
check = pd.read_json("data/raw/match_18245.json")                  # open the saved file
print(check.shape)                                                 # print (number of rows, number of columns)
print(check["type"].value_counts().head())                         # print the most common event types

 