import numpy as np
import pandas as pd

def add_behavioral_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    TEMP implementation.
    Replace with real behavioral logs later.
    """
    np.random.seed(42)
    df = df.copy()

    if "swipe_right_rate" not in df:
        df["swipe_right_rate"] = np.random.uniform(0.1, 0.9, len(df))

    if "response_rate" not in df:
        df["response_rate"] = np.random.uniform(0.05, 0.95, len(df))

    if "chat_frequency" not in df:
        df["chat_frequency"] = np.random.uniform(0, 15, len(df))

    if "avg_reply_time" not in df:
        df["avg_reply_time"] = np.random.uniform(1, 180, len(df))

    if "last_active_days" not in df:
        df["last_active_days"] = np.random.randint(0, 30, len(df))

    return df
