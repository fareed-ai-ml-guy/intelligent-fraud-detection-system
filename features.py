import numpy as np
import pandas as pd

ID_COLS = ["TransactionID", "isFraud", "TransactionDT"]
FREQ = ["card1", "card2", "card3", "card5", "addr1", "P_emaildomain", "R_emaildomain", "DeviceInfo", "uid"]
AGG = ["card1", "uid"]


class FraudPreprocessor:
    def fit(self, df):
        self.raw_cols = [c for c in df.columns if c != "isFraud"]
        self.str_cols = [c for c in self.raw_cols if not pd.api.types.is_numeric_dtype(df[c])]
        self.drop_v = self._redundant_v(df)
        x = self._row_features(df)
        self.freq = {c: x[c].value_counts().to_dict() for c in FREQ}
        self.agg = {c: x.groupby(c)["TransactionAmt"].agg(["mean", "std"]) for c in AGG}
        self.codes = {c: {v: i for i, v in enumerate(sorted(x[c].dropna().astype(str).unique()))}
                      for c in x.columns if not pd.api.types.is_numeric_dtype(x[c])}
        self.features = list(self._encode(x).columns)
        return self

    def _redundant_v(self, df):
        """Among V columns sharing a missingness pattern, drop near-duplicates (|r| > 0.95)."""
        v = [c for c in df.columns if c.startswith("V")]
        groups = {}
        for c, n in df[v].isna().sum().items():
            groups.setdefault(n, []).append(c)
        drop = []
        for cols in groups.values():
            if len(cols) < 2:
                continue
            sample = df[cols].sample(min(len(df), 50000), random_state=0)
            corr = sample.corr().abs()
            upper = corr.where(np.triu(np.ones(corr.shape, dtype=bool), k=1))
            drop += [c for c in cols if (upper[c] > 0.95).any()]
        return drop

    def _row_features(self, df):
        df = df.reindex(columns=self.raw_cols)          # tolerate missing fields in API requests
        for c in self.raw_cols:
            if c in self.str_cols:
                df[c] = df[c].astype(object).where(df[c].notna(), np.nan)
            else:
                df[c] = pd.to_numeric(df[c], errors="coerce").astype("float64" if c in ID_COLS else "float32")
        x = df.drop(columns=self.drop_v)
        day = np.floor(x.TransactionDT / 86400)
        new = {
            "hour": np.floor(x.TransactionDT / 3600) % 24,
            "weekday": day % 7,
            "log_amt": np.log1p(x.TransactionAmt),
            "cents": (x.TransactionAmt % 1).round(3),
            "n_missing": df.isna().sum(axis=1),
            "email_match": (x.P_emaildomain.notna() & (x.P_emaildomain == x.R_emaildomain)).astype("int8"),
            "email_suffix": x.P_emaildomain.str.split(".").str[-1] if x.P_emaildomain.notna().any() else np.nan,
        }
        for c in ["D1", "D2", "D4", "D10", "D15"]:
            new[c + "_start"] = day - x[c]               # turns a growing time delta into a stable anchor
        new["uid"] = (x.card1.astype(str) + "_" + x.addr1.astype(str) + "_" + new["D1_start"].astype(str))
        for c, src, pat in [("device_brand", "DeviceInfo", r"^([A-Za-z]+)"),
                            ("browser", "id_31", r"^([A-Za-z ]+)"), ("os", "id_30", r"^([A-Za-z]+)")]:
            new[c] = x[src].str.extract(pat, expand=False).str.strip() if x[src].notna().any() else np.nan
        return pd.concat([x, pd.DataFrame(new, index=x.index)], axis=1)

    def _encode(self, x):
        new = {}
        for c in FREQ:
            new[c + "_count"] = x[c].map(self.freq[c]).fillna(0)
        for c in AGG:
            mean = x[c].map(self.agg[c]["mean"]); std = x[c].map(self.agg[c]["std"])
            new[c + "_amt_ratio"] = x.TransactionAmt / mean
            new[c + "_amt_z"] = (x.TransactionAmt - mean) / std.replace(0, np.nan)
        coded = {c: (x[c].astype(str).map(m).where(x[c].notna()).fillna(-1)) for c, m in self.codes.items()}
        base = x.drop(columns=ID_COLS + list(self.codes) + ["uid"], errors="ignore")
        out = pd.concat([base, pd.DataFrame(coded, index=x.index), pd.DataFrame(new, index=x.index)], axis=1)
        return out.astype("float32")

    def transform(self, df):
        out = self._encode(self._row_features(df))
        return out[self.features] if hasattr(self, "features") else out


def contributions(model, X):
    """Per-feature SHAP values in log-odds (last column, the base value, removed)."""
    if hasattr(model, "booster_"):
        return model.predict(X, pred_contrib=True)[:, :-1]
    import xgboost as xgb
    rng = (0, model.best_iteration + 1)
    return model.get_booster().predict(xgb.DMatrix(X), pred_contribs=True, iteration_range=rng)[:, :-1]


def decide(p, thresholds):
    if p >= thresholds["block"]:
        return "block"
    return "review" if p >= thresholds["review"] else "approve"


def score(bundle, record, top_k=5):
    X = bundle["preprocessor"].transform(pd.DataFrame([record]))
    p = float(bundle["model"].predict_proba(X)[0, 1])
    c = contributions(bundle["model"], X)[0]
    top = np.argsort(-np.abs(c))[:top_k]
    reasons = [{"feature": X.columns[i],
                "value": None if pd.isna(X.iat[0, i]) else round(float(X.iat[0, i]), 4),
                "effect": "raises risk" if c[i] > 0 else "lowers risk",
                "contribution": round(float(c[i]), 4)} for i in top]
    return {"fraud_probability": p, "decision": decide(p, bundle["thresholds"]), "top_reasons": reasons}