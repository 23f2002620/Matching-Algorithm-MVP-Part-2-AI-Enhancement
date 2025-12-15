import joblib
import numpy as np
import pandas as pd

MODEL_PATH = "models/match_success_model.pkl"


class MatchingEngine:
    def __init__(self):
        artifact = joblib.load(MODEL_PATH)
        self.model = artifact["model"]
        self.features = artifact["features"]

    @staticmethod
    def recency_boost(days):
        if days <= 1:
            return 1.3
        elif days <= 7:
            return 1.15
        elif days <= 14:
            return 1.05
        return 1.0

    def score_users(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Input df must already contain:
        - behavioral features
        - base_match_score (from Dev 1)
        """

        df = df.copy()

        # Predict success probability
        df["success_probability"] = self.model.predict_proba(
            df[self.features]
        )[:, 1]

        # Recency
        df["recency_multiplier"] = df["last_active_days"].apply(
            self.recency_boost
        )

        # Final score
        df["final_match_score"] = (

            0.6 * df["base_match_score"]
            + 0.3 * df["success_probability"]
            + 0.1 * df["recency_multiplier"]
        )


        return df.sort_values(
            by="final_match_score",
            ascending=False
        )
