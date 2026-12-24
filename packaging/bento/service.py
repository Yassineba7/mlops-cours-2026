"""Service BentoML : prediction du scoring (sklearn depuis le store)."""

import bentoml
import pandas as pd

THRESHOLD = 0.318  # decision_threshold du run MLflow (champion v11)


@bentoml.service(name="scoring_service", resources={"cpu": "1"})
class Scoring:
    def __init__(self):
        self.model = bentoml.sklearn.load_model("scoring_model:latest")

    @bentoml.api
    def predict(self, instances: list[dict]) -> dict:
        df = pd.DataFrame(instances)
        proba = self.model.predict_proba(df)[:, 1]
        return {
            "threshold": THRESHOLD,
            "probabilities": [float(p) for p in proba],
            "predictions": [int(p >= THRESHOLD) for p in proba],
        }
