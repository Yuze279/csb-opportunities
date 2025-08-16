# Contributing

Thanks for helping improve this list!

## Add or update an opportunity
1. Edit `data/CSB_Opportunities_Master.csv` (preferred) and ensure columns:
   - SEASON, APPLICATION OPEN, DESCRIPTION, PROGRAM, DATE, LINK
2. Run `python3 scripts/split_by_season.py` to regenerate per-season CSVs and `CSB_Opportunities_Full.csv`.
3. Run `python3 scripts/validate_csv.py` to check structure.
4. Submit a PR. The GitHub Action will validate the CSV automatically.

## Style Guidelines
- Keep **descriptions concise** (≤120 chars).
- Use **absolute dates** when possible (e.g., `Jan 31, 2026`).
- Use `https://` links.
- Prefer Lehigh360 links for Lehigh programs and official links for external orgs.
