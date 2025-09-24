import pandas as pd
DATE_CANDIDATES=['date','ds','timestamp','time']
def load_csv(p): return pd.read_csv(p)
def detect_schema(df: pd.DataFrame):
    date_col=None
    for c in df.columns:
        if c.lower() in DATE_CANDIDATES: date_col=c; break
    if date_col is None:
        for c in df.columns:
            try:
                pd.to_datetime(df[c]); date_col=c; break
            except Exception: pass
    if date_col is not None:
        df=df.copy(); df[date_col]=pd.to_datetime(df[date_col], errors='coerce'); df=df.dropna(subset=[date_col]).reset_index(drop=True)
    num_cols=[c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    cat_cols=[c for c in df.columns if c!=date_col and not pd.api.types.is_numeric_dtype(df[c])]
    return date_col, cat_cols, num_cols, df
