import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data_dir = ROOT / "data"

master = pd.read_csv(data_dir / "CSB_Opportunities_Master.csv")
# Save season-specific files
for season in ["FALL", "WINTER", "SPRING", "SUMMER"]:
    sub = master[master["SEASON"] == season]
    sub.to_csv(data_dir / f"{season.lower()}.csv", index=False)

# Rebuild Canva-ready 'Full' without SEASON
full = master.drop(columns=["SEASON"])
full.to_csv(data_dir / "CSB_Opportunities_Full.csv", index=False)
print("Regenerated per-season CSVs and Canva-ready Full file.")
