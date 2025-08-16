# CSB Opportunities (2025–2026)

This repository hosts a curated list of **Computer Science & Business (CSB)** opportunities for Lehigh students,
including Lehigh360 programs, CSB-specific resources, and external organizations (CodePath, ColorStack, MLT, etc.).

## 📦 What's Inside
- `data/CSB_Opportunities_Full.csv` — Canva-ready CSV (columns: APPLICATION OPEN, DESCRIPTION, PROGRAM, DATE, LINK).
- `data/CSB_Opportunities_Master.csv` — Same data + **SEASON** column.
- `data/fall.csv`, `data/winter.csv`, `data/spring.csv`, `data/summer.csv` — Season-specific slices.
- `docs/opportunities.md` — Markdown tables by season.
- `index.html` — Static viewer for GitHub Pages (filter by season).
- GitHub Actions workflow to validate CSV structure on every PR.

## 🚀 Quick Start
1. **Create a new GitHub repo** and upload these files (or use the commands below).
2. (Optional) Enable **GitHub Pages** → Branch: `main` → Root: `/` to serve `index.html`.
3. Open the site to browse opportunities with filters.

## ⬆️ Publish via CLI
```bash
git init
git add .
git commit -m "Initial commit: CSB opportunities 2025–2026"
git branch -M main
# Replace with your repo
git remote add origin https://github.com/<your-username>/csb-opportunities.git
git push -u origin main
```

## 🧪 Validate Data (runs via GitHub Actions too)
```bash
python3 scripts/validate_csv.py
```

## 📝 Contributing
See [`CONTRIBUTING.md`](CONTRIBUTING.md) and open an issue using the templates in `.github/ISSUE_TEMPLATE/`.

## 📄 License
Released under the [MIT License](LICENSE).
