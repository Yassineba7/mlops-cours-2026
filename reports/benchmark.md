# Benchmark de latence — german-credit, modèle v11

1000 appels par backend, après 10 appels de chauffe · x86_64 · Python 3.12.16

| Backend | P50 (ms) | P95 (ms) | P99 (ms) |
|---|---|---|---|
| sklearn_pipeline | 4.484 | 5.357 | 6.740 |
| onnx_python | 0.096 | 0.179 | 0.216 |
| onnx_batch_100 | 0.361 | 0.528 | 0.655 |

Accélération ONNX vs scikit-learn (P50, 1 ligne) : x46.9
