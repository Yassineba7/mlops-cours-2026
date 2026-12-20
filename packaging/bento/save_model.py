"""Sauvegarde le modele champion dans le store BentoML."""
import os

import bentoml
import mlflow.sklearn

MODEL_URI = "models:/scoring-model@champion"


def main():
    mlflow.set_tracking_uri(
        os.environ.get("MLFLOW_TRACKING_URI", "http://localhost:5000"))
    sk_model = mlflow.sklearn.load_model(MODEL_URI)
    saved = bentoml.sklearn.save_model(
        "scoring_model",
        sk_model,
        labels={"mlflow_alias": "champion", "mlflow_model": "scoring-model"},
    )
    print(f"Saved: {saved.tag}")


if __name__ == "__main__":
    main()
