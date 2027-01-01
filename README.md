Intelligent Financial Fraud Detection System

An end-to-end Machine Learning Engineering project built using the IEEE-CIS Fraud Detection dataset. The system uses LightGBM to estimate transaction fraud risk and assigns one of three decisions: Approve, Review, or Block.

The project demonstrates a complete ML engineering workflow, from model development and explainability to API development, automated testing, Docker containerisation, CI/CD, cloud deployment and monitoring.

Status: Core implementation completed. API deployed and accessible online. This is an engineering portfolio demonstration, not a production-ready banking control.

Live Demo

Resource	Link
API Health Check	Open Health Endpoint
Interactive API Documentation	Explore API with Swagger
Prometheus Metrics	View Live Metrics
GitHub Actions	View CI/CD Workflows
Model Release	Download Model Artifact

Model Performance

The selected LightGBM model was evaluated using a chronological 70/15/15 data split. The following results were obtained on the held-out test period.

Evaluation Metric	Result
PR-AUC (Average Precision)	0.5856
ROC-AUC	0.9138
Precision	34.13%
Recall	67.69%
Flagged Transaction Rate	6.90%

Precision and recall are reported at the selected review threshold. These results reflect an imbalanced fraud detection problem. Decision thresholds and illustrative cost assumptions require business validation before operational use.

System Architecture

flowchart TD
    A[IEEE-CIS Transaction and Identity Data] --> B[Data Preprocessing]
    B --> C[LightGBM Model]
    C --> D[SHAP Explanations]
    C --> E[Decision Engine]
    E --> F[Approve / Review / Block]
    F --> G[FastAPI Prediction Service]
    G --> H[Render Deployment]
    G --> I[Prometheus Metrics]
    J[GitHub Repository] --> K[GitHub Actions CI]
    K --> H

Engineering Workflow

1. Data Processing: Reusable preprocessing pipeline for transaction and identity features.
2. Model Development: Comparison of candidate models and selection of LightGBM.
3. Explainability: SHAP-based feature contribution explanations.
4. Decision Engine: Configurable thresholds for approve, review and block decisions.
5. API Development: FastAPI endpoints for health checks and transaction predictions.
6. Containerisation: Docker configuration for reproducible application deployment.
7. Automated Testing: API tests executed through GitHub Actions.
8. CI/CD: Render deployment configured to follow successful CI checks.
9. Monitoring: Prometheus-compatible metrics for request volume, latency and prediction decisions.

Technology Stack

* Language: Python
* Data Processing: Pandas, NumPy
* Machine Learning: Scikit-learn, LightGBM
* Explainable AI: SHAP
* API: FastAPI, Pydantic
* Dashboard: Streamlit
* Monitoring: Prometheus Client
* Containerisation: Docker
* CI/CD: GitHub Actions
* Cloud Deployment: Render

API Usage

The prediction service exposes:

* GET /health — application and model health information.
* POST /predict — transaction fraud scoring and decision.
* GET /metrics — Prometheus-compatible application metrics.

Example request:

{
  "TransactionDT": 86400,
  "TransactionAmt": 250,
  "ProductCD": "W",
  "card1": 10000,
  "addr1": 315,
  "P_emaildomain": "gmail.com"
}

Example response structure (illustrative):

{
  "fraud_probability": 0.15,
  "decision": "review",
  "top_reasons": []
}

Actual predictions and explanation values depend on the submitted transaction.

Try the live service through the interactive API documentation.

Monitoring

The API exposes a Prometheus-compatible /metrics endpoint.

Tracked metrics include:

Metric	Purpose
fraud_api_requests_total	Counts requests by method, endpoint and HTTP status
fraud_api_request_duration_seconds	Tracks request processing latency
fraud_predictions_total	Counts predictions by decision

The metrics endpoint has been tested against the live deployment, including successful prediction requests.

Monitoring limitation: Metrics are currently held in application memory and can reset when the service restarts. An external Prometheus or Grafana historical monitoring service has not been configured.

Continuous Integration and Deployment

The project uses GitHub Actions and Render.

The automated workflow includes:

* Dependency installation.
* Trained model artifact retrieval.
* Automated API test execution.
* Deployment after successful CI checks.

View GitHub Actions

Repository Structure

File	Description
app.py	FastAPI application, prediction and monitoring endpoints
features.py	Preprocessing, scoring and decision logic
dashboard.py	Streamlit dashboard application
test_api.py	Automated API tests
Dockerfile	Container build instructions
requirements.txt	Python dependencies
model_manifest.json	Model artifact metadata
examples.json	Synthetic example requests
.github/workflows/ci.yml	GitHub Actions CI workflow

The trained model is distributed through the GitHub Release, rather than committed as a large binary in the source tree.

Run Locally

Clone the repository:

git clone https://github.com/fareed-ai-ml-guy/intelligent-fraud-detection-system.git
cd intelligent-fraud-detection-system

Install dependencies:

pip install -r requirements.txt

Download the trained model artifact:

mkdir -p artifacts
curl -fL "https://github.com/fareed-ai-ml-guy/intelligent-fraud-detection-system/releases/download/v1.0.0/model.joblib" -o artifacts/model.joblib

Run the automated tests:

pytest -q

Start the API:

uvicorn app:app --reload

Open http://127.0.0.1:8000/docs to explore the API.

To run the dashboard separately:

streamlit run dashboard.py

Limitations and Responsible Use

* Sparse transaction requests may provide less informative predictions than complete records.
* SHAP explanations describe model behaviour; they do not establish the cause of fraud.
* The API does not currently implement authentication, authorisation or rate limiting.
* Decision thresholds require validation against real operational costs and business requirements.
* Production adoption would require secure feature pipelines, data drift monitoring, security controls and delayed-label evaluation.
* This project is an educational and engineering demonstration, not a replacement for financial institution fraud controls.

Author

Hassan Farid

Data Science | Machine Learning | Artificial Intelligence

* GitHub
* Kaggle
* LinkedIn
* Portfolio

⸻

Building intelligent solutions, one model at a time.
