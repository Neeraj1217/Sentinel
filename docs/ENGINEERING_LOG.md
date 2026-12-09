# Engineering Log

## 2026-12-09

**Venv.** (used to isolate packages/dependencies)

**Python 3.14 + pandas problem.**
- Symptom: pip.exe blocked, then pandas import failed with "Application Control policy has blocked this file" on pandas._libs.tslibs.period
- Evidence: same error after a clean no-cache reinstall of pandas 3.1.2; numpy, scipy, sklearn, xgboost imported fine
- Workaround: python -m pip instead of pip.exe; pinned pandas<3 (2.3.3)
- Unknown: which policy is responsible (Smart App Control status not yet checked)

**Other lessons.** First pip failure was a network timeout, not Python 3.14.

the Kaggle join page looked stale until the data page refreshed, the data was verified by byte counts matching Kaggle's sizes, and your 2-3 observations about the data.

Unknown resolved (probably): Smart App Control is On (Windows 11 Home), which blocks unsigned or unknown-reputation binaries per file.
Consequence: any new package with compiled files could be blocked on first import. Test imports right after every new install, and if one fails, try another version or build before assuming your code is wrong.