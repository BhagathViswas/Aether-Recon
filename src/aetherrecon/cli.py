#!/usr/bin/env python3
import argparse, os
from dotenv import load_dotenv
load_dotenv()
from .app import run_sync

def main():
    p = argparse.ArgumentParser(prog="aetherrecon")
    p.add_argument("--target", required=True, help="Domain or hint to discover")
    p.add_argument("--out", default="report.json", help="Output JSON path")
    p.add_argument("--csv", help="Also write CSV report")
    p.add_argument("--fast", action="store_true", help="Fast mode (less checks)")
    p.add_argument("--concurrency", type=int, default=int(os.getenv("MAX_CONCURRENCY","10")))
    args = p.parse_args()
    run_sync(target=args.target, out_json=args.out, out_csv=args.csv, fast=args.fast, concurrency=args.concurrency)

if __name__ == "__main__":
    main()
