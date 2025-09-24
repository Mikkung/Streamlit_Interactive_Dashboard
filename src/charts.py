import plotly.express as px
def ts_line(df_ts, date_col, metric, title='Time Series'):
    if df_ts is None or df_ts.empty: return None
    fig=px.line(df_ts, x=date_col, y=metric, markers=True, title=title); fig.update_layout(legend=dict(orientation='h', y=-0.2)); return fig
def bar_top(df_top, cat, metric, title='Top Categories'):
    if df_top is None or df_top.empty: return None
    fig=px.bar(df_top, x=metric, y=cat, orientation='h', title=title); fig.update_yaxes(autorange='reversed'); return fig
def hist_dist(series, title='Distribution'):
    if series is None or series.empty: return None
    import plotly.express as px; return px.histogram(series, nbins=30, title=title)
