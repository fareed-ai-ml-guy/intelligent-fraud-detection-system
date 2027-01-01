Intelligent Financial Fraud Detection System

An end-to-end Machine Learning Engineering project built using the IEEE-CIS Fraud Detection dataset. The system uses LightGBM to estimate transaction fraud risk and assigns one of three operational decisions: Approve, Review, or Block.

This project demonstrates the development, testing, containerisation, deployment and monitoring of a machine learning API.

Project status: Core engineering implementation completed. API deployed and accessible online. This is a portfolio demonstration, not a production-ready banking control.

Live Application

Resource	Link
API Health Check	Check API Status
Interactive API Documentation	Explore Swagger UI
Prometheus Metrics	View Monitoring Metrics
GitHub Actions	CI/CD Workflows

Model Performance

The LightGBM model was evaluated using a chronological 70/15/15 data split.

Metric	Held-out Result
PR-AUC (Average Precision)	0.5856
ROC-AUC	0.9138
Precision	34.13%
Recall	67.69%
Flagged Transaction Rate	6.90%

The evaluation reflects an imbalanced fraud detection problem. The decision thresholds and illustrative cost assumptions require further business validation before operational use.

System Architecture

1. Data Processing: Reusable preprocessing pipeline for transaction and identity features.
2. Model Training: LightGBM classifier trained on the IEEE-CIS dataset.
3. Explainability: SHAP-based feature contribution explanations.
4. Decision Engine: Assigns approve, review or block decisions using configurable thresholds.
5. API Serving: FastAPI exposes health and prediction endpoints.
6. Containerisation: Docker packages the application and retrieves the trained model artifact.
7. CI/CD: GitHub Actions runs automated tests; Render deploys after successful CI checks.
8. Monitoring: Prometheus metrics expose request counts, latency and prediction decision counts.

Technology Stack

* Python
* Pandas and NumPy
* Scikit-learn
* LightGBM
* SHAP
* FastAPI
* Streamlit
* Pydantic
* Prometheus Client
* Docker
* GitHub Actions
* Render

API Usage

The prediction endpoint accepts transaction information and returns a fraud probability, decision and explanatory feature contributions.

Endpoint: POST /predict

Example request:

{
  "TransactionDT": 86400,
  "TransactionAmt": 250,
  "ProductCD": "W",
  "card1": 10000,
  "addr1": 315,
  "P_emaildomain": "gmail.com"
}

Example response structure:

{
  "fraud_probability": 0.15,
  "decision": "review",
  "top_reasons": []
}

The values above illustrate the response structure; actual predictions depend on the submitted transaction.

Monitoring

The application exposes a Prometheus-compatible /metrics endpoint.

Tracked metrics include:

* fraud_api_requests_total — request counts by method, endpoint and HTTP status.
* fraud_api_request_duration_seconds — request latency histogram.
* fraud_predictions_total — prediction counts by decision.

Metrics are currently held in application memory and may reset when the service restarts. External historical monitoring has not been configured.

Continuous Integration and Deployment

GitHub Actions and Render provide the deployment workflow.

* Automated dependency installation.
* Retrieval of the trained model artifact.
* Automated API testing.
* Deployment after CI checks pass.

Project Components

* app.py — FastAPI application and monitoring endpoints.
* features.py — preprocessing, model scoring and decision logic.
* dashboard.py — Streamlit dashboard source.
* test_api.py — API test suite.
* Dockerfile — container build configuration.
* requirements.txt — Python dependencies.
* model_manifest.json — model artifact metadata.
* examples.json — synthetic example requests.

The trained model is distributed through the GitHub Release rather than committed as a large binary in the source tree.

Running Locally

pip install -r requirements.txt
pytest -q
uvicorn app:app --reload

Open http://127.0.0.1:8000/docs to explore the API.

To run the dashboard separately:

streamlit run dashboard.py

Limitations and Responsible Use

* Minimal transaction inputs may provide less informative predictions than complete records.
* SHAP explanations describe model behaviour; they do not establish the cause of fraud.
* The API currently has no authentication, authorisation or rate limiting.
* Decision thresholds require validation against real operational costs and business requirements.
* Production adoption would require feature consistency, data drift monitoring, security controls and delayed-label evaluation.
* This system is an educational and engineering demonstration, not a replacement for financial institution fraud controls.

Author

Hassan Farid

Data Science | Machine Learning | Artificial Intelligence

GitHub · Kaggle · LinkedIn

⸻

Building intelligent solutions, one model at a time.
