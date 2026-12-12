import os                                                 # tool for creating folders
from statsbombpy import sb                                # import the library
os.makedirs("data/raw", exist_ok=True)                    # create the data/raw folder if it doesn't exist
events = sb.events(match_id=18245)                        # download every event in this game
events.to_json("data/raw/match_18245.json")               # save the events to a file
print("Saved", len(events), "events")                     # show how many events were saved

 