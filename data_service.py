import pandas as pd
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')

def _path(filename):
    return os.path.normpath(os.path.join(DATA_DIR, filename))

def _parse_date(df):
    """Chuẩn hóa cột Date → date string YYYY-MM-DD, bỏ giờ phút nếu có."""
    df = df.rename(columns={'Date': 'date'})
    df['date'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d')
    return df.sort_values('date')


def get_ma_data() -> list[dict]:
    """
    File: Market_Breadth__aboveMA_VNINDEX_Data.csv
    Cols: Date, VNINDEX, MA10, MA20, MA50, MA100, MA200
    """
    df = pd.read_csv(_path('Market_Breadth__aboveMA_VNINDEX_Data.csv'))
    df = _parse_date(df)
    return df[['date', 'MA10', 'MA20', 'MA50', 'MA100', 'MA200']]\
             .rename(columns={'MA10':'ma10','MA20':'ma20','MA50':'ma50',
                               'MA100':'ma100','MA200':'ma200'})\
             .to_dict(orient='records')


def get_advance_decline() -> list[dict]:
    """
    File: VNINDEX_A-D_line_Data.csv
    Cols: Date, VNINDEX, AD_Line
    """
    df = pd.read_csv(_path('VNINDEX_A-D_line_Data.csv'))
    df = _parse_date(df)
    return df[['date', 'AD_Line']]\
             .rename(columns={'AD_Line': 'ad_line'})\
             .to_dict(orient='records')


def get_new_high_low() -> list[dict]:
    """
    File: NH_NL_Subtraction_VNINDEX_Data.csv
    Cols: Date, VNINDEX, NH, NL, Net_High_Low, Indicator_MA21
    """
    df = pd.read_csv(_path('NH_NL_Subtraction_VNINDEX_Data.csv'))
    df = _parse_date(df)
    return df[['date', 'NH', 'NL', 'Net_High_Low']]\
             .rename(columns={'NH':'new_high','NL':'new_low',
                               'Net_High_Low':'net_high_low'})\
             .to_dict(orient='records')


def get_up_down_daily() -> list[dict]:
    """
    File: market_breadth_vn100_returndaily_ADratio.csv
    Cols: Date, Number_of_stocks_up_2pct, Number_of_stocks_down_2pct,
          AD_ratio_5day, AD_ratio_10day
    """
    df = pd.read_csv(_path('market_breadth_vn100_returndaily_ADratio.csv'))
    df = _parse_date(df)
    return df[['date', 'Number_of_stocks_up_2pct', 'Number_of_stocks_down_2pct']]\
             .rename(columns={'Number_of_stocks_up_2pct':   'up_2pct',
                               'Number_of_stocks_down_2pct': 'down_2pct'})\
             .to_dict(orient='records')


def get_up_down_quarterly() -> list[dict]:
    """
    File: market_breadth_vn100_quarterlyreturn.csv
    Cols: Date, Number_of_stocks_up_10pct_quarterly,
          Number_of_stocks_down_10pct_quarterly, Total_stocks
    """
    df = pd.read_csv(_path('market_breadth_vn100_quarterlyreturn.csv'))
    df = _parse_date(df)
    return df[['date', 'Number_of_stocks_up_10pct_quarterly',
                        'Number_of_stocks_down_10pct_quarterly']]\
             .rename(columns={
                 'Number_of_stocks_up_10pct_quarterly':   'up_10pct',
                 'Number_of_stocks_down_10pct_quarterly': 'down_10pct',
             })\
             .to_dict(orient='records')


def get_ad_ratio() -> list[dict]:
    """
    File: market_breadth_vn100_returndaily_ADratio.csv
    Cols: AD_ratio_5day, AD_ratio_10day
    """
    df = pd.read_csv(_path('market_breadth_vn100_returndaily_ADratio.csv'))
    df = _parse_date(df)
    df['AD_ratio_5day']  = pd.to_numeric(df['AD_ratio_5day'],  errors='coerce')
    df['AD_ratio_10day'] = pd.to_numeric(df['AD_ratio_10day'], errors='coerce')
    return df[['date', 'AD_ratio_5day', 'AD_ratio_10day']]\
             .rename(columns={'AD_ratio_5day':  'ad_ratio_5d',
                               'AD_ratio_10day': 'ad_ratio_10d'})\
             .dropna(subset=['ad_ratio_5d', 'ad_ratio_10d'])\
             .to_dict(orient='records')
