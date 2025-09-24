import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import streamlit as st, pandas as pd
from src.loader import load_csv, detect_schema
from src.transforms import filter_date, aggregate_time, top_by_category, distribution
from src.charts import ts_line, bar_top, hist_dist
st.set_page_config(page_title='📊 Streamlit Dashboard', page_icon='📊', layout='wide')
st.title('📊 Streamlit Dashboard')
st.caption('Upload a CSV or use the bundled sample. Auto‑detects date/category/numeric columns and builds a dashboard.')
with st.sidebar:
    st.header('Data')
    use_sample=st.checkbox('Use sample dataset', value=True)
    file=None
    if not use_sample:
        file=st.file_uploader('Upload CSV', type=['csv'])
@st.cache_data(show_spinner=False)
def get_data(use_sample, file):
    if use_sample:
        df=load_csv('data/sample_metrics.csv')
    else:
        if file is None: return None, None, None, None, None
        df=load_csv(file)
    date_col, cat_cols, num_cols, df=detect_schema(df)
    return df, date_col, cat_cols, num_cols, df.columns.tolist()
df, date_col, cat_cols, num_cols, cols = get_data(use_sample, file)
if df is None:
    st.info('Please upload a CSV or use the sample dataset.'); st.stop()
st.sidebar.header('Filters')
metric = st.sidebar.selectbox('Metric (numeric)', options=num_cols or [], index=0 if num_cols else None)
freq = st.sidebar.selectbox('Resample frequency', options=['D','W','M'], index=2 if date_col else 0, disabled=(date_col is None))
date_range=None
if date_col:
    min_d, max_d = df[date_col].min(), df[date_col].max()
    date_range = st.sidebar.date_input('Date range', value=(min_d.date(), max_d.date()))
    if isinstance(date_range, tuple) and len(date_range)==2:
        df = filter_date(df, date_col, start=date_range[0], end=date_range[1])
st.markdown('### Overview')
c1,c2,c3=st.columns(3)
with c1: st.metric('Rows', len(df))
with c2: st.metric('Categories', sum([len(df[c].unique()) for c in (cat_cols or [])]))
with c3:
    if metric: st.metric(f'Sum of {metric}', float(df[metric].sum()))
tabs = st.tabs(['Time Series','By Category','Distribution','Data'])
with tabs[0]:
    if date_col and metric:
        ts=aggregate_time(df, date_col, metric, freq)
        fig=ts_line(ts, date_col, metric, title=f'{metric} over time ({freq})')
        if fig: st.plotly_chart(fig, use_container_width=True)
    else: st.info('Need a date column and numeric metric.')
with tabs[1]:
    if cat_cols and metric:
        cat=st.selectbox('Category', options=cat_cols)
        topk=st.slider('Top K', 5, 30, 10)
        tb=top_by_category(df, cat, metric, k=topk)
        fig=bar_top(tb, cat, metric, title=f'Top {topk} {cat} by {metric}')
        if fig: st.plotly_chart(fig, use_container_width=True)
    else: st.info('Need at least one categorical column and numeric metric.')
with tabs[2]:
    if metric:
        series=distribution(df, metric)
        fig=hist_dist(series, title=f'Distribution of {metric}')
        if fig: st.plotly_chart(fig, use_container_width=True)
    else: st.info('Select a numeric metric.')
with tabs[3]:
    st.dataframe(df.head(100))
    st.download_button('Download filtered data (CSV)', data=df.to_csv(index=False), file_name='filtered.csv')
st.sidebar.markdown('---')
st.sidebar.write('Tip: Name your date column like `date`/`ds` for best auto‑detection.')
