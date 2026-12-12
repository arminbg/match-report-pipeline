from statsbombpy import sb                                       # import the library
matches = sb.matches(competition_id=16, season_id=1)            # get all games in Champions League 2017/2018
print(matches[["match_id", "home_team", "away_team"]].head(10)) # print the first 10 games

 