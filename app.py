
from pathlib import Path
from time import perf_counter
from typing import Optional

import joblib
from fastapi import FastAPI, HTTPException, Request, Response
from prometheus_client import (
    Counter,
    Histogram,
    generate_latest,
    CONTENT_TYPE_LATEST,
)
from pydantic import BaseModel, ConfigDict, Field

from features import score


# Load trained model
bundle = joblib.load(
    Path(__file__).parent / "artifacts" / "model.joblib"
)

app = FastAPI(
    title="Fraud Detection API",
    version="1.1.0",
    description="ML-powered financial fraud detection API with monitoring.",
)


# -----------------------------
# PROMETHEUS METRICS
# -----------------------------

REQUEST_COUNT = Counter(
    "fraud_api_requests_total",
    "Total number of API requests",
    ["method", "endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "fraud_api_request_duration_seconds",
    "API request processing time in seconds",
    ["method", "endpoint"],
)

PREDICTION_COUNT = Counter(
    "fraud_predictions_total",
    "Total number of fraud predictions",
    ["decision"],
)


# -----------------------------
# REQUEST MONITORING
# -----------------------------

@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    start_time = perf_counter()
    status_code = "500"

    try:
        response = await call_next(request)
        status_code = str(response.status_code)
        return response

    finally:
        duration = perf_counter() - start_time

        route = request.scope.get("route")
        endpoint = getattr(route, "path", request.url.path)

        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=endpoint,
            status=status_code,
        ).inc()

        REQUEST_LATENCY.labels(
            method=request.method,
            endpoint=endpoint,
        ).observe(duration)


# -----------------------------
# INPUT VALIDATION
# -----------------------------

class Transaction(BaseModel):
    """Validate core fields and accept supported extra dataset columns."""

    model_config = ConfigDict(extra="allow")

    TransactionDT: int = Field(..., ge=0)
    TransactionAmt: float = Field(..., gt=0)
    ProductCD: str
    card1: int
    addr1: Optional[float] = None
    P_emaildomain: Optional[str] = None


# -----------------------------
# HEALTH CHECK
# -----------------------------

@app.get("/health")
def health():
    return {
        "status": "ok",
        "model": bundle["metadata"]["model"],
        "thresholds": bundle["thresholds"],
    }


# -----------------------------
# FRAUD PREDICTION
# -----------------------------

@app.post("/predict")
def predict(tx: Transaction):
    unknown = (
        set(tx.model_extra or {})
        - set(bundle["preprocessor"].raw_cols)
    )

    if unknown:
        raise HTTPException(
            status_code=422,
            detail=f"Unknown fields: {sorted(unknown)[:10]}",
        )

    result = score(bundle, tx.model_dump())

    PREDICTION_COUNT.labels(
        decision=result["decision"]
    ).inc()

    return result


# -----------------------------
# PROMETHEUS METRICS ENDPOINT
# -----------------------------

@app.get("/metrics", include_in_schema=False)
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )
