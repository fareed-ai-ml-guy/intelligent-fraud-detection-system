## Intelligent Financial Fraud Detection System

An end-to-end Machine Learning Engineering project built with the IEEE-CIS Fraud Detection dataset. The system uses LightGBM to estimate transaction fraud risk and classify transactions into three decisions: Approve, Review, or Block.

This project demonstrates an end-to-end ML engineering workflow, covering reusable preprocessing, model evaluation, explainability, API development, automated testing, Docker containerisation, CI/CD, cloud deployment, and application monitoring.

Project Status: Core implementation completed and API deployed.

This is an engineering portfolio demonstration, not a production-ready banking fraud control system.

⸻

Live Demo & Project Resources

Resource	Link
Live API	Open API
API Health Check	Check API Health
Interactive API Documentation	Explore Swagger UI
Prometheus Metrics	View Live Metrics
GitHub Repository	View Source Code
Automated Tests	View GitHub Actions
Model Release	View v1.0.0 Release
Trained Model	Download Model Artifact

⸻

Model Performance

The selected LightGBM model was evaluated using a chronological 70/15/15 data split.

Evaluation Metric	Held-out Result
PR-AUC (Average Precision)	0.5856
ROC-AUC	0.9138
Precision	34.13%
Recall	67.69%
Flagged Transaction Rate	6.90%

Precision and recall are reported at the selected review threshold. These results reflect an imbalanced fraud detection problem. Decision thresholds and cost assumptions require business validation before operational use.

⸻

System Architecture

flowchart TD
    A[IEEE-CIS Transaction and Identity Data] --> B[Reusable Data Preprocessing]
    B --> C[LightGBM Model]
    C --> D[SHAP Explanations]
    C --> E[Decision Engine]
    E --> F[Approve / Review / Block]
    F --> G[FastAPI Prediction Service]
    G --> H[Render Cloud Deployment]
    G --> I[Prometheus Metrics]
    J[GitHub Repository] --> K[GitHub Actions CI]
    K --> H

⸻

Engineering Workflow

1. Data Processing: Built reusable preprocessing for transaction and identity features.
2. Model Development: Compared candidate machine learning models and selected LightGBM.
3. Explainability: Integrated SHAP-based feature contribution explanations.
4. Decision Engine: Implemented configurable thresholds for approve, review, and block decisions.
5. API Development: Built a FastAPI service with health and prediction endpoints.
6. Containerisation: Created a Docker configuration for reproducible deployment.
7. Automated Testing: Implemented API tests and integrated them into GitHub Actions.
8. CI/CD: Configured Render deployment to follow successful CI checks.
9. Monitoring: Integrated Prometheus-compatible request, latency, and prediction metrics.

⸻

Technology Stack

Area	Technologies
Programming Language	Python
Data Processing	Pandas, NumPy
Machine Learning	Scikit-learn, LightGBM
Explainable AI	SHAP
API Development	FastAPI, Pydantic
Dashboard	Streamlit
Monitoring	Prometheus Client
Containerisation	Docker
CI/CD	GitHub Actions
Cloud Deployment	Render
Testing	Pytest

⸻

API Usage

The deployed API exposes the following endpoints:

Method	Endpoint	Purpose
GET	/health	Application and model health
POST	/predict	Fraud probability and decision
GET	/metrics	Prometheus-compatible metrics

Example Prediction Request

{
  "TransactionDT": 86400,
  "TransactionAmt": 250,
  "ProductCD": "W",
  "card1": 10000,
  "addr1": 315,
  "P_emaildomain": "gmail.com"
}

Example Response

{
  "fraud_probability": 0.15,
  "decision": "review",
  "top_reasons": []
}

The response above illustrates the response structure. Actual predictions and explanation values depend on the submitted transaction.

Try it: Open the interactive API documentation.

⸻

Monitoring & Observability

The application exposes a Prometheus-compatible /metrics endpoint.

Metric	Description
fraud_api_requests_total	Counts API requests by method, endpoint, and HTTP status
fraud_api_request_duration_seconds	Measures API request processing time
fraud_predictions_total	Counts predictions by decision category

The metrics endpoint has been tested against the live deployment, including successful prediction requests.

Monitoring limitation: Metrics are held in application memory and may reset when the service restarts. An external Prometheus scraper or Grafana historical monitoring service is not configured.

View live monitoring metrics.

⸻

Continuous Integration & Deployment

The project uses GitHub Actions and Render to automate testing and deployment.

The CI workflow includes:

* Repository checkout.
* Python environment setup.
* Dependency installation.
* Retrieval of the trained model artifact.
* Automated test execution using Pytest.

Render is configured to deploy after successful CI checks.

* View GitHub Actions workflows
* View the deployed API

⸻

Repository Structure

intelligent-fraud-detection-system/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app.py
├── features.py
├── dashboard.py
├── test_api.py
│
├── Dockerfile
├── .dockerignore
├── .gitignore
│
├── requirements.txt
├── model_manifest.json
├── examples.json
├── MODEL_ARTIFACT_REQUIRED.txt
└── README.md

The trained model is distributed through the GitHub Release rather than committed as a large binary in the source tree.

Download the trained model.

⸻

Run Locally

1. Clone the repository

git clone https://github.com/fareed-ai-ml-guy/intelligent-fraud-detection-system.git
cd intelligent-fraud-detection-system

2. Install dependencies

pip install -r requirements.txt

3. Download the trained model

mkdir -p artifacts
curl -fL "https://github.com/fareed-ai-ml-guy/intelligent-fraud-detection-system/releases/download/v1.0.0/model.joblib" -o artifacts/model.joblib

4. Run automated tests

pytest -q

5. Start the API

uvicorn app:app --reload

Open the interactive documentation:

http://127.0.0.1:8000/docs

6. Run the dashboard

streamlit run dashboard.py

⸻

Limitations & Responsible Use

* Sparse transaction requests may provide less informative predictions than complete transaction records.
* SHAP explanations describe model behaviour; they do not establish the cause of fraud.
* The API does not currently implement authentication, authorisation, or rate limiting.
* Decision thresholds require validation against operational costs and business requirements.
* Production adoption would require secure feature pipelines, data drift monitoring, additional security controls, and delayed-label evaluation.
* This project is an educational and engineering demonstration, not a replacement for financial institution fraud controls.

⸻

Author

Hassan Farid

Data Science | Machine Learning | Artificial Intelligence

* GitHub
* Kaggle
* LinkedIn
* Portfolio

⸻

Building intelligent solutions, one model at a time.
