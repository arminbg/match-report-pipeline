import pandas as pd                                                  # tool for building small tables
from metrics import summarize_shots                                  # import the function to test
def test_counts_shots_and_xg():                                      # test a small example where we know the answer
    df = pd.DataFrame({                                              # build a small table of events
        "type": ["Shot", "Shot", "Pass"],                            # two shots and one pass
        "team": ["A", "A", "B"],                                     # both shots belong to team A
        "player": ["P1", "P2", "P3"],                                # player column the checker requires
        "minute": [1, 2, 3],                                         # minute column the checker requires
        "shot_statsbomb_xg": [0.2, 0.3, None],                       # xG values; the pass has none
    })
    result = summarize_shots(df)                                     # run the function on the small table
    assert result.loc["A", "shots"] == 2                             # team A should have 2 shots
    assert abs(result.loc["A", "xg"] - 0.5) < 1e-9                   # team A's xG should add up to 0.5
    assert "B" not in result.index                                   # team B had no shots, so it should not appear