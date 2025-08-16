import sys
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
required_cols = ["APPLICATION OPEN", "DESCRIPTION", "PROGRAM", "DATE", "LINK"]

def check(path: Path):
    df = pd.read_csv(path)
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        print(f"[FAIL] {path} missing columns: {missing}")
        return False
    # simple checks
    if len(df) < 20:
        print(f"[WARN] {path} has only {len(df)} rows (expected ~40).")
    if (df["LINK"].isna() | ~df["LINK"].str.startswith("http")).any():
        bad = df[~df["LINK"].astype(str).str.startswith("http")]
        print(f"[WARN] {path} contains non-http links in rows: {list(bad.index)}")
    print(f"[OK] {path} looks good with {len(df)} rows.")
    return True

def main():
    ok = True
    ok &= check(ROOT / "data" / "CSB_Opportunities_Full.csv")
    df_master = pd.read_csv(ROOT / "data" / "CSB_Opportunities_Master.csv")
    if "SEASON" not in df_master.columns:
        print("[FAIL] Master file missing SEASON column.")
        ok = False
    for season in ["fall", "winter", "spring", "summer"]:
        ok &= check(ROOT / "data" / f"{season}.csv")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
