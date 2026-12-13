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

**Staging area.** `git add` puts the current version of a file into the staging area, which holds what will go into the next commit. `git commit` then saves exactly that as a snapshot in local history. `git push` is a separate step that uploads commits to GitHub. The two-step add/commit lets me choose which changes belong together in a commit, instead of committing everything at once.




Dec 9: setup

Python 3.14.5, a venv in C:\dev\SENTINEL, and VS Code with the Python extension
Windows Application Control (Smart App Control is On) blocked pip.exe and the pandas 3.1.2 binary. The workarounds were python -m pip and pinning pandas<3 (2.3.3)
Git setup, five commits, pushed to GitHub, and an empty remote repo so histories don't clash
IEEE-CIS downloaded and checked by byte counts. data/ is ignored, which git check-ignore proved
Staging area: add stages, commit saves locally, push uploads





Dec 10: CLI, Git, rebuild

wc -l gave 590,541 lines (590,540 rows plus the header). My prediction of 976,215 was off because two sample rows were longer than average (the real average is about 1,157 bytes per row)
The header has 394 columns, card1 to card6 sit at positions 6 to 11, and 339 columns contain "V"
Pipe: it sends one command's output into the next command's input
A fast-forward just moves a branch label. A real merge happens when both branches have diverged, and a conflict happens when both changed the same lines
Conflict markers: HEAD (your side) sits above =======, and the other branch sits below
Vim: Esc, then :wq
git reset --hard is safe only for unpushed commits
The venv rebuild from requirements.txt passed the import check (with a warm pip cache)


## 2026-12-11 
-Dec 11 log:

-What I built: a CSV parser (validate in exercises/csv_parser.py) that reads a file, converts types, and records bad rows instead of dropping them.
-Design decisions: a rejected row is kept with row_number, field, value, reason and raw. Why: a fraudulent transaction with a garbled amount must not vanish silently.
-for ... else: else on a loop runs only if the loop was never exited by break
-Testing: 3 tests with python -m pytest. What a test checks, why the expected values are hard-coded, and what the deliberate 4 == 5 failure showed.
-Errors read: the KeyError: 'amount' was a bug in my test, not the parser. What I learned about reading errors bottom-up.
-Git/GitHub: branch, commits, push, first PR, merge, git pull. What Fast-forward meant on the pull.
-Known limitations: a missing column raises KeyError, and validate is a modest name.
-Hours: Not Measured.



## 2026-12-13 
 The test results and values are:
 
    size is:  1000000
    Loop:  0.23980559967458248 NumPy:  0.007198800332844257

    size is:  5000000
    Loop:  1.3659475008025765 NumPy:  0.0447070999071002

    size is:  2500000
    Loop:  0.6337068006396294 NumPy:  0.01766509935259819

    size is:  500000
    Loop:  0.12146980036050081 NumPy:  0.002802399918437004


the work environment:
    intel 12450H, 16gb ram, windows 11 64-bit 


process: an experiment/program was performed to measure the time taken to add all values using two different methods:
    method 1: a manual loop. the manual loop had to iterate each element and add value. causing an increased time amount as predicted
    method 2: a numpy method 'data.sum()'  it took lesser time amount due to the reason being numpy runs over a compiled code over contiguous memory

claim:
    Summing 0.5M to 5M floats took about 31 to 43 times longer using the manual loop compared to the numpy's data.sum() on my machine, single size per run. 
