import pandas as pd

from ta import add_all_ta_features
from ta.utils import dropna

import os



indicators = ['volume_adi', 'volume_obv',
       'volume_cmf', 'volume_fi', 'volume_em', 'volume_sma_em', 'volume_vpt',
       'volume_vwap', 'volume_mfi', 'volume_nvi', 'volatility_bbm',
       'volatility_bbh', 'volatility_bbl', 'volatility_bbw', 'volatility_bbp',
       'volatility_bbhi', 'volatility_bbli', 'volatility_kcc',
       'volatility_kch', 'volatility_kcl', 'volatility_kcw', 'volatility_kcp',
       'volatility_kchi', 'volatility_kcli', 'volatility_dcl',
       'volatility_dch', 'volatility_dcm', 'volatility_dcw', 'volatility_dcp',
       'volatility_atr', 'volatility_ui', 'trend_macd', 'trend_macd_signal',
       'trend_macd_diff', 'trend_sma_fast', 'trend_sma_slow', 'trend_ema_fast',
       'trend_ema_slow', 'trend_vortex_ind_pos', 'trend_vortex_ind_neg',
       'trend_vortex_ind_diff', 'trend_trix', 'trend_mass_index', 'trend_dpo',
       'trend_kst', 'trend_kst_sig', 'trend_kst_diff', 'trend_ichimoku_conv',
       'trend_ichimoku_base', 'trend_ichimoku_a', 'trend_ichimoku_b',
       'trend_stc', 'trend_adx', 'trend_adx_pos', 'trend_adx_neg', 'trend_cci',
       'trend_visual_ichimoku_a', 'trend_visual_ichimoku_b', 'trend_aroon_up',
       'trend_aroon_down', 'trend_aroon_ind', 'trend_psar_up',
       'trend_psar_down', 'trend_psar_up_indicator',
       'trend_psar_down_indicator', 'momentum_rsi', 'momentum_stoch_rsi',
       'momentum_stoch_rsi_k', 'momentum_stoch_rsi_d', 'momentum_tsi',
       'momentum_uo', 'momentum_stoch', 'momentum_stoch_signal', 'momentum_wr',
       'momentum_ao', 'momentum_roc', 'momentum_ppo', 'momentum_ppo_signal',
       'momentum_ppo_hist', 'momentum_pvo', 'momentum_pvo_signal',
       'momentum_pvo_hist', 'momentum_kama', 'others_dr', 'others_dlr',
       'others_cr']


def volume_filter_indicators(parameter):
    if parameter not in volume:
        return True
    else:
        return False

def volatiity_filter_indicators(parameter):
    if parameter not in volatility:
        return True
    else:
        return False
    
def trend_filter_indicators(parameter):
    if parameter not in trend:
        return True
    else:
        return False
        
def momentum_filter_indicators(parameter):
    if parameter not in momentum:
        return True
    else:
        return False

volume = [
  'volume_adi',
  'volume_obv',
  'volume_cmf',
  'volume_fi',
  'volume_em',
  'volume_sma_em',
  'volume_vpt',
  'volume_vwap',
  'volume_mfi',
  'volume_nvi'
]

volatility = [
  'volatility_bbm',
  'volatility_bbh',
  'volatility_bbl',
  'volatility_bbw',
  'volatility_bbp',
  'volatility_bbhi',
  'volatility_bbli',
  'volatility_kcc',
  'volatility_kch',
  'volatility_kcl',
  'volatility_kcw',
  'volatility_kcp',
  'volatility_kchi',
  'volatility_kcli',
  'volatility_dcl',
  'volatility_dch',
  'volatility_dcm',
  'volatility_dcw',
  'volatility_dcp',
  'volatility_atr'
]


trend = [ 
  'trend_macd',
  'trend_macd_signal',
  'trend_macd_diff',
  'trend_sma_fast',
  'trend_sma_slow',
  'trend_ema_fast',
  'trend_ema_slow',
  'trend_vortex_ind_pos',
  'trend_vortex_ind_neg',
  'trend_vortex_ind_diff',
  'trend_trix',
  'trend_mass_index',
  'trend_dpo',
  'trend_kst',
  'trend_kst_sig',
  'trend_kst_diff',
  'trend_ichimoku_conv',
  'trend_ichimoku_base',
  'trend_ichimoku_a',
  'trend_ichimoku_b',
  'trend_stc',
  'trend_adx',
  'trend_adx_pos',
  'trend_adx_neg',
  'trend_cci',
  'trend_visual_ichimoku_a',
  'trend_visual_ichimoku_b',
  'trend_aroon_up',
  'trend_aroon_down',
  'trend_aroon_ind',
  'trend_psar_up',
  'trend_psar_down',
  'trend_psar_up_indicator',
  'trend_psar_down_indicator'
]


momentum = [ 'momentum_rsi',
  'momentum_stoch_rsi',
  'momentum_stoch_rsi_k',
  'momentum_stoch_rsi_d',
  'momentum_tsi',
  'momentum_uo',
  'momentum_stoch',
  'momentum_stoch_signal',
  'momentum_wr',
  'momentum_ao',
  'momentum_roc',
  'momentum_ppo',
  'momentum_ppo_signal',
  'momentum_ppo_hist',
  'momentum_pvo',
  'momentum_pvo_signal',
  'momentum_pvo_hist',
  'momentum_kama'
]



# symbol = 'BTCUSDT'
# path = f'../../Finance/TBot/historical-data/data/{symbol}.csv'


def load_and_preprocess_data(focus_mode, symbol, root):
    df = pd.read_csv(f'{root}/{symbol}.csv')

    # Convert the timestamp columns to datetime
    # df['open_time'] = pd.to_datetime(df['open_time'], unit='ms')
    # df['close_time'] = pd.to_datetime(df['close_time'], unit='ms')

    # Set the 'open_time' column as the index
    df.set_index('open_time', inplace=True)

    # Convert the data types
    # df = df.astype({
    #     'open': float,
    #     'high': float,
    #     'low': float,
    #     'close': float,
    #     'volume': float
    # })


    # Handle missing values (if any)
    df = df.fillna(method='ffill')



    # df = dropna(df)
    # print(df.tail())

    df = add_all_ta_features(
        df, open="open", high="high", low="low", close="close", volume="volume", fillna=True)

    filter_params = []

    match focus_mode:
        case 'volume':
            filter_params = filter(volume_filter_indicators, indicators)
            pass
        case 'volatility':
            filter_params = filter(volatiity_filter_indicators, indicators)
            pass
        case 'trend':
            filter_params = filter(trend_filter_indicators, indicators)
            pass
        case 'momentum':
            filter_params = filter(momentum_filter_indicators, indicators)
            pass
        case 'all':
            pass


    for param in filter_params:
        df = df.drop(param, axis=1)


    # Feature engineering (optional)
    # df['returns'] = df['close'].pct_change()
    # df['moving_avg_50'] = df['close'].rolling(window=50).mean()
    # df['rsi'] = ta.rsi(df['close'], window=14)


    # Split the data into training and testing sets
    train_size = int(len(df) * 0.8)

        
    # df = df.drop('read_open_time', axis=1)
    # df = df.drop('read_close_time', axis=1)

    X_train = df.iloc[:train_size]
    X_test = df.iloc[train_size:]

    X = X_train
    Y = X['close']
 
    X = X.drop('close', axis=1)

    # Define the target variable (price)
    # y_train = X_train['close']
    # y_test = X_test['close']

    # Remove the target variable from the feature set
    # X_train = X_train.drop('close', axis=1)
    # X_test = X_test.drop('close', axis=1)


    # print(df.columns)
    # print(X_train.tail(), X_test.tail())

    return X, Y, X_test

# print(load_and_preprocess_data('momentum', 'BTCUSDT'))