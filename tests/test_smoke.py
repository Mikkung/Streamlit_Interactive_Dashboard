import pandas as pd
from src.loader import detect_schema
def test_detect_schema():
    df=pd.DataFrame({'date':['2025-01-01','2025-01-02'],'country':['TH','TH'],'value':[1,2]})
    date_col, cat_cols, num_cols, df2 = detect_schema(df)
    assert date_col is not None and 'value' in num_cols
