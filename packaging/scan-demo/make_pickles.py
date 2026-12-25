"""Cree un pickle sain et un pickle piege pour la demo ModelScan.
Ne JAMAIS charger malicious.pkl : il execute une commande."""

import os
import pickle
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent


class Evil:
    def __reduce__(self):
        return (os.system, ("echo MALICIOUS_DEMO_EXECUTED",))


def main():
    weights = {"weights": np.ones(4).tolist()}
    (OUT / "model.pkl").write_bytes(pickle.dumps(weights))
    (OUT / "malicious.pkl").write_bytes(pickle.dumps(Evil()))
    print("written:", sorted(p.name for p in OUT.glob("*.pkl")))


if __name__ == "__main__":
    main()
