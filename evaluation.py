import pandas as pd
from matching_engine import MatchingEngine
from feature_builder import add_behavioral_features


def evaluate(df: pd.DataFrame):
    engine = MatchingEngine()

    # 🔹 Add behavioral features FIRST
    df = add_behavioral_features(df)

    before_avg = df["base_match_score"].mean()

    scored_df = engine.score_users(df)
    after_avg = scored_df["final_match_score"].mean()

    improvement = ((after_avg - before_avg) / before_avg) * 100

    return {
        "before_avg_score": round(before_avg, 4),
        "after_avg_score": round(after_avg, 4),
        "improvement_percent": round(improvement, 2)
    }


if __name__ == "__main__":
    df = pd.read_csv("data/mock_user_dataset.csv")

    # Dev 1 score placeholder
    df["base_match_score"] = 0.5

    metrics = evaluate(df)

    print("📊 Match Quality Evaluation")
    for k, v in metrics.items():
        print(f"{k}: {v}")
