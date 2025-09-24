import pandas as pd
def filter_date(df, date_col, start=None, end=None):
    if date_col is None: return df
    m=pd.Series([True]*len(df))
    if start is not None: m &= df[date_col]>=pd.to_datetime(start)
    if end is not None: m &= df[date_col]<=pd.to_datetime(end)
    return df.loc[m]
def aggregate_time(df, date_col, metric, freq='D'):
    if date_col is None: return None
    g=df.set_index(date_col).resample(freq)[metric].sum().reset_index()
    return g
def top_by_category(df, cat, metric, k=10):
    g=df.groupby(cat)[metric].sum().sort_values(ascending=False).head(k).reset_index(); return g
def distribution(df, metric): return df[metric].dropna()
