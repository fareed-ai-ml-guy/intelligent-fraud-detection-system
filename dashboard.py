import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from features import score

ART = Path(__file__).parent


@st.cache_resource
def load():
    return joblib.load(ART / "artifacts" / "model.joblib"), json.loads((ART / "examples.json").read_text())


bundle, examples = load()
meta = bundle["metadata"]
st.title("Fraud detection dashboard")
st.caption("Portfolio demo. Examples are made up; with few fields filled in, scores are only illustrative.")

m = meta["test_metrics"]
a, b, c = st.columns(3)
a.metric("PR-AUC (test)", f"{m['PR_AUC']:.3f}")
b.metric("Recall", f"{m['recall']:.1%}")
c.metric("Precision", f"{m['precision']:.1%}")

single, batch = st.tabs(["Check a transaction", "Score a CSV"])
with single:
    choice = st.selectbox("Start from", ["Example A: mobile, credit card", "Example B: small debit payment"])
    record = dict(examples[0 if choice.startswith("Example A") else 1])
    record["TransactionAmt"] = st.number_input("Amount (USD)", min_value=0.01, value=float(record["TransactionAmt"]))
    if st.button("Score"):
        result = score(bundle, record, top_k=8)
        st.metric("Fraud probability", f"{result['fraud_probability']:.1%}")
        st.subheader(f"Decision: {result['decision'].upper()}")
        reasons = pd.DataFrame(result["top_reasons"])
        st.bar_chart(reasons.set_index("feature")["contribution"])
        st.dataframe(reasons)
with batch:
    file = st.file_uploader("CSV with the dataset's transaction columns", type="csv")
    if file:
        data = pd.read_csv(file)
        need = {"TransactionDT", "TransactionAmt", "ProductCD", "card1"}
        if need - set(data.columns):
            st.error(f"Missing columns: {sorted(need - set(data.columns))}")
        else:
            X = bundle["preprocessor"].transform(data)
            data.insert(0, "fraud_probability", bundle["model"].predict_proba(X)[:, 1])
            out = data.sort_values("fraud_probability", ascending=False)
            st.dataframe(out.head(100))
            st.download_button("Download scores", out.to_csv(index=False), "scores.csv")
