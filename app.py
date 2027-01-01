from pathlib import Path
from typing import Optional

import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from features import score

bundle = joblib.load(Path(__file__).parent / "artifacts" / "model.joblib")
app = FastAPI(title="Fraud Detection API", version="1.0.0")


class Transaction(BaseModel):
    """Core fields are validated; other dataset columns (card2, C1, V1, id_01 ...) are accepted as extras."""
    model_config = ConfigDict(extra="allow")
    TransactionDT: int = Field(..., ge=0)
    TransactionAmt: float = Field(..., gt=0)
    ProductCD: str
    card1: int
    addr1: Optional[float] = None
    P_emaildomain: Optional[str] = None


@app.get("/health")
def health():
    return {"status": "ok", "model": bundle["metadata"]["model"], "thresholds": bundle["thresholds"]}


@app.post("/predict")
def predict(tx: Transaction):
    unknown = set(tx.model_extra or {}) - set(bundle["preprocessor"].raw_cols)
    if unknown:
        raise HTTPException(422, f"Unknown fields: {sorted(unknown)[:10]}")
    return score(bundle, tx.model_dump())