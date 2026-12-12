import pandas as pd                                                                      # tool for building small tables
import pytest                                                                            # testing tool
from validate import check_events                                                        # import the checker from validate.py

def test_good_data_passes():                                                             # test: correct data should pass
    df = pd.DataFrame({"type": ["Pass"], "team": ["A"], "player": ["P1"], "minute": [1]})  # small table with all columns
    assert check_events(df) is True                                                      # the checker should return True
def test_missing_column_fails():                                                         # test: a missing column should fail
    df = pd.DataFrame({"type": ["Pass"], "team": ["A"], "minute": [1]})                  # table with no "player" column
    with pytest.raises(ValueError):                                                      # we expect an error
        check_events(df)                                                                 # run the checker
def test_empty_table_fails():                                                            # test: an empty table should fail
    df = pd.DataFrame(columns=["type", "team", "player", "minute"])                     # right columns, no rows
    with pytest.raises(ValueError):                                                      # we expect an error
        check_events(df)                                                                 # run the checker