"""End-to-end pipeline: load -> profile -> clean -> detect anomalies -> store."""
import os
import json
from src.data_loader import load_data
from src.profiler import profile, print_profile
from src.cleaner import clean
from src.anomaly import detect_anomalies
from src.database import DataStore


def run_pipeline(path: str, out_dir: str = "output", table: str = "clean_data"):
    os.makedirs(out_dir, exist_ok=True)

    raw = load_data(path)
    print("== BEFORE CLEANING ==")
    before = profile(raw)
    print_profile(before)

    cleaned = clean(raw)
    result = detect_anomalies(cleaned)

    print("\n== AFTER CLEANING ==")
    after = profile(result.drop(columns=["is_anomaly", "anomaly_score"]))
    print_profile(after)
    print(f"Anomalies detected: {int(result['is_anomaly'].sum())}")

    result.to_csv(os.path.join(out_dir, "cleaned_data.csv"), index=False)
    result[result["is_anomaly"]].to_csv(os.path.join(out_dir, "anomalies.csv"), index=False)
    with open(os.path.join(out_dir, "report.json"), "w") as f:
        json.dump({"before": before, "after": after,
                   "anomalies": int(result["is_anomaly"].sum())}, f, indent=2, default=str)

    DataStore(os.path.join(out_dir, "data.db")).save(result, table)
    print(f"\nSaved to '{out_dir}/': cleaned_data.csv, anomalies.csv, report.json, data.db")
    return result
