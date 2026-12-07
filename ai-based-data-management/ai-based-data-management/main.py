"""CLI entry point.  Usage: python main.py data/sample_data.csv"""
import argparse
from src.pipeline import run_pipeline

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="AI-Based Data Management")
    ap.add_argument("file", nargs="?", default="data/sample_data.csv",
                    help="CSV / Excel / JSON file")
    ap.add_argument("--out", default="output", help="output folder")
    args = ap.parse_args()
    run_pipeline(args.file, args.out)
