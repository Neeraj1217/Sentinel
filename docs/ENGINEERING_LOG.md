# Engineering Log

## 2026-12-09

**Venv.** (used to isolate packages/dependencies)

**Python 3.14 + pandas problem.**
- Symptom: pip.exe blocked, then pandas import failed with "Application Control policy has blocked this file" on pandas._libs.tslibs.period
- Evidence: same error after a clean no-cache reinstall of pandas 3.1.2; numpy, scipy, sklearn, xgboost imported fine
- Workaround: python -m pip instead of pip.exe; pinned pandas<3 (2.3.3)
- Unknown: which policy is responsible (Smart App Control status not yet checked)

**Other lessons.** First pip failure was a network timeout, not Python 3.14.