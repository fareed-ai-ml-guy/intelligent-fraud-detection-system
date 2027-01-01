# Intelligent Financial Fraud Detection System

An ML engineering portfolio project using the IEEE-CIS Fraud Detection dataset. It scores card-not-present transactions and assigns an **approve**, **review**, or **block** decision. This is a portfolio demonstration, not a production-ready banking control.

## Existing notebook results

The attached Kaggle notebook reports the following held-out results for LightGBM on the latest 15% of transactions in a chronological 70/15/15 split:

| Metric | Result |
|---|---:|
| PR-AUC (average precision) | 0.5856 |
| ROC-AUC | 0.9138 |
| Precision at review threshold | 34.13% |
| Recall at review threshold | 67.69% |
| Flagged transaction rate | 6.90% |

The notebook's illustrative cost model assumes missed fraud loses the transaction amount and each false alert costs USD 10. These are assumptions, not verified business costs.

## Project layout

- `features.py`: fitted feature preprocessing, SHAP contributions and decision logic.
- `app.py`: FastAPI `/health` and `/predict` endpoints.
- `dashboard.py`: Streamlit single-transaction and CSV scoring dashboard.
- `tests/test_api.py`: six API tests from the notebook.
- `artifacts/examples.json`: synthetic demo requests.
- `artifacts/model.joblib`: the fitted 38.7 MiB LightGBM bundle from the completed Kaggle notebook.

## Model artifact

The fitted model bundle is included at `artifacts/model.joblib`. It contains the fitted `FraudPreprocessor`, LightGBM classifier, decision thresholds and notebook evaluation metadata. The artifact SHA-256 is recorded in `artifacts/model_manifest.json`.

The bundle was serialized with scikit-learn 1.6.1, so `requirements.txt` pins that version to avoid cross-version unpickling warnings. Only load this trusted artifact; joblib/pickle files can execute code when loaded.

## Run locally

```bash
python -m venv .venv
# activate the environment, then:
pip install -r requirements.txt
pytest -q
uvicorn app:app --reload
```

API docs: `http://127.0.0.1:8000/docs`

In a second terminal:

```bash
streamlit run dashboard.py
```

## Docker

```bash
docker build -t intelligent-fraud-detection .
docker run --rm -p 8000:8000 intelligent-fraud-detection
```

## Important limitations

- The score depends on the fitted training-time frequency and aggregation statistics; production needs an explicit online/offline feature strategy.
- Sparse/minimal requests are accepted by the demo but are less informative than complete transaction records.
- SHAP contributions explain model behaviour, not the cause of fraud.
- The API has no authentication, authorisation, rate limiting or payment-provider integration.
- The review/block thresholds depend on an illustrative cost assumption and need business validation.
- Monitor data quality, score drift, fraud prevalence and delayed-label performance before considering operational use.

## CI/CD Pipeline

This project uses GitHub Actions for continuous integration and Render for cloud deployment.

- Automated dependency installation
- Model artifact retrieval
- Automated API tests
- Deployment after successful CI checks

**Deployment Status:** Live
**API Health:** https://intelligent-fraud-detection-system-llo5.onrender.com/health
**API Documentation:** https://intelligent-fraud-detection-system-llo5.onrender.com/docs
